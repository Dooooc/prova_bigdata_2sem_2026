import argparse
import csv
from pathlib import Path

from pyspark.sql import SparkSession


def executar(caminho_entrada, caminho_saida):
    pasta = Path(caminho_entrada)

    eventos_path = pasta / "eventos.parquet"
    produtos_path = pasta / "produtos.parquet"

    if not eventos_path.is_file():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {eventos_path}"
        )

    if not produtos_path.is_file():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {produtos_path}"
        )

    spark = (
        SparkSession.builder
        .appName("ReceitaPorCategoria")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        eventos = spark.read.parquet(str(eventos_path))
        produtos = spark.read.parquet(str(produtos_path))

        eventos.createOrReplaceTempView("eventos")
        produtos.createOrReplaceTempView("produtos")

        resultado = spark.sql("""
            SELECT
                p.category AS category,
                SUM(e.price) AS revenue
            FROM eventos e
            INNER JOIN produtos p
                ON e.product_id = p.product_id
            WHERE e.event_type = 'purchase'
            GROUP BY p.category
            ORDER BY p.category ASC
        """)

        dados = resultado.collect()

        saida = Path(caminho_saida)
        saida.parent.mkdir(parents=True, exist_ok=True)

        with saida.open(
            "w",
            encoding="utf-8",
            newline=""
        ) as arquivo:
            escritor = csv.writer(
                arquivo,
                lineterminator="\n"
            )

            escritor.writerow(["category", "revenue"])

            for linha in dados:
                escritor.writerow([
                    linha["category"],
                    f"{linha['revenue']:.2f}"
                ])

    finally:
        spark.stop()


def main():
    parser = argparse.ArgumentParser(
        description="Receita por categoria utilizando Spark SQL"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()