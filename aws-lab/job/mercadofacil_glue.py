
import argparse
import sys
from functools import reduce

from pyspark.sql import SparkSession, functions as F
from pyspark.sql.window import Window
from pyspark.sql.types import (
    DoubleType,
    IntegerType,
    LongType,
    StringType,
    StructField,
    StructType,
)


EVENT_TYPES_VALIDOS = ["view", "add_to_cart", "purchase"]


# ============================================================
# 1. SPARK E AWS GLUE
# ============================================================

def criar_spark():
    return (
        SparkSession.builder
        .appName("MercadoFacil-ETL")
        .getOrCreate()
    )


def criar_contexto_glue(spark):
    """
    Cria o contexto e o Job quando executado no AWS Glue.
    No Docker/local, retorna None.
    """
    try:
        from awsglue.context import GlueContext
        from awsglue.job import Job
        from awsglue.utils import getResolvedOptions

        argumentos = getResolvedOptions(
            sys.argv,
            [
                "JOB_NAME",
                "RAW_PATH",
                "SILVER_PATH",
                "GOLD_PATH",
                "QUARANTINE_PATH",
            ],
        )

        glue_context = GlueContext(spark.sparkContext)
        job = Job(glue_context)
        job.init(argumentos["JOB_NAME"], argumentos)

        caminhos = {
            "raw": argumentos["RAW_PATH"],
            "silver": argumentos["SILVER_PATH"],
            "gold": argumentos["GOLD_PATH"],
            "quarentena": argumentos["QUARANTINE_PATH"],
        }

        return job, caminhos

    except ImportError:
        return None, None


# ============================================================
# 2. LEITURA DOS DADOS - BRONZE
# ============================================================

def ler_arquivos(spark, entrada):
    schema_eventos = StructType([
        StructField("event_id", StringType(), True),
        StructField("user_id", LongType(), True),
        StructField("product_id", LongType(), True),
        StructField("event_type", StringType(), True),
        StructField("price", DoubleType(), True),
        StructField("ts", LongType(), True),
    ])

    schema_produtos = StructType([
        StructField("product_id", LongType(), True),
        StructField("category", StringType(), True),
        StructField("brand", StringType(), True),
        StructField("price", DoubleType(), True),
        StructField("title", StringType(), True),
    ])

    schema_avaliacoes = StructType([
        StructField("review_id", StringType(), True),
        StructField("product_id", LongType(), True),
        StructField("rating", IntegerType(), True),
        StructField("text", StringType(), True),
    ])

    eventos = (
        spark.read
        .schema(schema_eventos)
        .json(f"{entrada}/events.jsonl")
    )

    produtos = (
        spark.read
        .option("multiLine", "true")
        .schema(schema_produtos)
        .json(f"{entrada}/products.json")
    )

    avaliacoes = (
        spark.read
        .schema(schema_avaliacoes)
        .json(f"{entrada}/reviews.jsonl")
    )

    return eventos, produtos, avaliacoes


# ============================================================
# 3. QUARENTENA
# ============================================================

def preparar_quarentena(df, origem):
    colunas_tecnicas = {"_motivo", "_numero_linha"}

    colunas_originais = [
        F.col(c)
        for c in df.columns
        if c not in colunas_tecnicas
    ]

    return df.select(
        F.lit(origem).alias("origem"),
        F.to_json(
            F.struct(*colunas_originais)
        ).alias("registro"),
        F.col("_motivo").alias("motivo_rejeicao"),
    )


# ============================================================
# 4. VALIDAÇÃO E DEDUPLICAÇÃO - SILVER
# ============================================================

def validar_dataframe(df, origem, chave, obrigatorios, regras):
    """
    Valida campos obrigatórios, regras de negócio e duplicatas.
    Mantém uma ocorrência e rejeita as demais.
    """

    janela = Window.partitionBy(chave).orderBy(
        F.monotonically_increasing_id()
    )

    df = df.withColumn(
        "_numero_linha",
        F.row_number().over(janela)
    )

    motivos = []

    # Campos obrigatórios
    for coluna in obrigatorios:
        if coluna in df.columns:
            if dict(df.dtypes)[coluna] == "string":
                condicao = (
                    F.col(coluna).isNotNull()
                    & (F.trim(F.col(coluna)) != "")
                )
            else:
                condicao = F.col(coluna).isNotNull()

            motivos.append(
                F.when(
                    ~condicao,
                    F.lit(f"campo_obrigatorio_{coluna}")
                )
            )

    # Regras específicas
    for condicao, motivo in regras:
        motivos.append(
            F.when(~condicao, F.lit(motivo))
        )

    # Duplicatas
    motivos.append(
        F.when(
            F.col("_numero_linha") > 1,
            F.lit(f"duplicidade_{chave}")
        )
    )

    df = df.withColumn(
        "_motivo",
        F.concat_ws("|", *motivos)
    )

    rejeitados = df.filter(F.col("_motivo") != "")
    validos = df.filter(F.col("_motivo") == "")

    rejeitados = preparar_quarentena(rejeitados, origem)

    validos = validos.drop("_numero_linha", "_motivo")

    return validos, rejeitados


# ============================================================
# 5. INTEGRIDADE REFERENCIAL
# ============================================================

def validar_referencia_produto(df, produtos, origem):
    """
    Rejeita eventos e avaliações cujo product_id
    não existe na Silver de produtos.
    """

    ids_validos = produtos.select("product_id").distinct()

    rejeitados = (
        df.join(ids_validos, on="product_id", how="left_anti")
        .withColumn(
            "_motivo",
            F.lit("produto_inexistente")
        )
    )

    validos = df.join(
        ids_validos,
        on="product_id",
        how="inner"
    )

    rejeitados = preparar_quarentena(rejeitados, origem)

    return validos, rejeitados


# ============================================================
# 6. PROCESSAMENTO SILVER
# ============================================================

def processar_silver(eventos, produtos, avaliacoes):

    # Produtos
    produtos_validos, quarentena_produtos = validar_dataframe(
        produtos,
        origem="products",
        chave="product_id",
        obrigatorios=[
            "product_id",
            "category",
            "brand",
            "price",
            "title",
        ],
        regras=[
            (
                F.col("price") > 0,
                "preco_produto_invalido",
            ),
        ],
    )

    # Eventos
    eventos_validos, quarentena_eventos = validar_dataframe(
        eventos,
        origem="events",
        chave="event_id",
        obrigatorios=[
            "event_id",
            "user_id",
            "product_id",
            "event_type",
            "price",
            "ts",
        ],
        regras=[
            (
                F.col("event_type").isin(EVENT_TYPES_VALIDOS),
                "event_type_fora_do_dominio",
            ),
            (
                F.col("price") > 0,
                "preco_evento_invalido",
            ),
        ],
    )

    # Avaliações
    avaliacoes_validas, quarentena_avaliacoes = validar_dataframe(
        avaliacoes,
        origem="reviews",
        chave="review_id",
        obrigatorios=[
            "review_id",
            "product_id",
            "rating",
            "text",
        ],
        regras=[
            (
                F.col("rating").between(1, 5),
                "avaliacao_fora_do_intervalo",
            ),
        ],
    )

    # Integridade referencial
    eventos_validos, quarentena_eventos_ref = validar_referencia_produto(
        eventos_validos,
        produtos_validos,
        "events",
    )

    avaliacoes_validas, quarentena_avaliacoes_ref = validar_referencia_produto(
        avaliacoes_validas,
        produtos_validos,
        "reviews",
    )

    quarentenas = [
        quarentena_produtos,
        quarentena_eventos,
        quarentena_avaliacoes,
        quarentena_eventos_ref,
        quarentena_avaliacoes_ref,
    ]

    quarentena = reduce(
        lambda a, b: a.unionByName(b),
        quarentenas,
    )

    return (
        eventos_validos,
        produtos_validos,
        avaliacoes_validas,
        quarentena,
    )


# ============================================================
# 7. GOLD - TABELAS DE NEGÓCIO
# ============================================================

def processar_gold(eventos, produtos):

    compras = eventos.filter(
        F.col("event_type") == "purchase"
    )

    # Gold 1: receita por categoria
    receita_por_categoria = (
        compras.alias("e")
        .join(
            produtos.alias("p"),
            F.col("e.product_id") == F.col("p.product_id"),
            "inner",
        )
        .groupBy(F.col("p.category").alias("category"))
        .agg(
            F.sum(F.col("e.price")).alias("revenue")
        )
        .orderBy("category")
    )

    # Gold 2: faturamento por produto
    faturamento_por_produto = (
        compras.groupBy("product_id")
        .agg(
            F.count("event_id").alias("quantidade_vendas"),
            F.sum("price").alias("faturamento"),
        )
        .join(
            produtos.select("product_id", "title"),
            on="product_id",
            how="inner",
        )
        .orderBy(F.desc("faturamento"))
    )

    return receita_por_categoria, faturamento_por_produto


# ============================================================
# 8. GRAVAÇÃO PARQUET
# ============================================================

def salvar_parquet(df, destino):
    (
        df.write
        .mode("overwrite")
        .parquet(destino)
    )


def salvar_resultados(
    eventos,
    produtos,
    avaliacoes,
    quarentena,
    receita_por_categoria,
    faturamento_por_produto,
    saidas,
):

    # Silver
    salvar_parquet(eventos, f"{saidas['silver']}/events")
    salvar_parquet(produtos, f"{saidas['silver']}/products")
    salvar_parquet(avaliacoes, f"{saidas['silver']}/reviews")

    # Quarentena
    salvar_parquet(quarentena, saidas["quarentena"])

    # Gold
    salvar_parquet(
        receita_por_categoria,
        f"{saidas['gold']}/receita_por_categoria",
    )

    salvar_parquet(
        faturamento_por_produto,
        f"{saidas['gold']}/faturamento_por_produto",
    )


# ============================================================
# 9. EXECUÇÃO DO PIPELINE
# ============================================================

def executar(spark, entrada, saidas):

    print("\n=== MERCADOFACIL ETL ===")

    eventos, produtos, avaliacoes = ler_arquivos(
        spark,
        entrada,
    )

    print("\n--- BRONZE ---")
    print("Eventos:", eventos.count())
    print("Produtos:", produtos.count())
    print("Avaliações:", avaliacoes.count())

    print("\n--- SILVER ---")

    (
        eventos_silver,
        produtos_silver,
        avaliacoes_silver,
        quarentena,
    ) = processar_silver(
        eventos,
        produtos,
        avaliacoes,
    )

    print("Eventos válidos:", eventos_silver.count())
    print("Produtos válidos:", produtos_silver.count())
    print("Avaliações válidas:", avaliacoes_silver.count())
    print("Registros rejeitados:", quarentena.count())

    print("\n--- GOLD ---")

    receita, faturamento = processar_gold(
        eventos_silver,
        produtos_silver,
    )

    print("Receita por categoria:")
    receita.show(truncate=False)

    print("Faturamento por produto:")
    faturamento.show(10, truncate=False)

    print("\n--- GRAVAÇÃO ---")

    salvar_resultados(
        eventos_silver,
        produtos_silver,
        avaliacoes_silver,
        quarentena,
        receita,
        faturamento,
        saidas,
    )

    print("Silver, Gold e quarentena gravadas com sucesso.")


# ============================================================
# 10. ARGUMENTOS E MAIN
# ============================================================

def main():

    parser = argparse.ArgumentParser(
        description="Pipeline ETL do MercadoFacil"
    )

    parser.add_argument("--input")
    parser.add_argument("--output")

    parser.add_argument("--RAW_PATH")
    parser.add_argument("--SILVER_PATH")
    parser.add_argument("--GOLD_PATH")
    parser.add_argument("--QUARANTINE_PATH")

    args, _ = parser.parse_known_args()

    spark = criar_spark()

    job = None

    try:
        # Detecta execução no AWS Glue
        job, caminhos_glue = criar_contexto_glue(spark)

        if caminhos_glue:
            entrada = caminhos_glue["raw"]

            saidas = {
                "silver": caminhos_glue["silver"],
                "gold": caminhos_glue["gold"],
                "quarentena": caminhos_glue["quarentena"],
            }

        else:
            # Execução local no Docker
            entrada = args.RAW_PATH or args.input

            if not entrada:
                parser.error(
                    "Informe --input ou --RAW_PATH."
                )

            if args.output:
                saidas = {
                    "silver": f"{args.output}/silver",
                    "gold": f"{args.output}/gold",
                    "quarentena": f"{args.output}/quarentena",
                }

            else:
                if not all([
                    args.SILVER_PATH,
                    args.GOLD_PATH,
                    args.QUARANTINE_PATH,
                ]):
                    parser.error(
                        "Informe --output ou os caminhos "
                        "SILVER_PATH, GOLD_PATH e QUARANTINE_PATH."
                    )

                saidas = {
                    "silver": args.SILVER_PATH,
                    "gold": args.GOLD_PATH,
                    "quarentena": args.QUARANTINE_PATH,
                }

        executar(spark, entrada, saidas)

        if job is not None:
            job.commit()

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
