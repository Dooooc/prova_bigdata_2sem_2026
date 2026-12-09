
def gerar_metricas(eventos, produtos):
    """
    Gera indicadores de negócio a partir dos dados Silver.
    """

    # Considerar somente compras
    vendas = eventos[eventos["event_type"] == "purchase"].copy()

    # Quantidade de compras
    quantidade_vendas = len(vendas)

    # Faturamento total
    faturamento_total = vendas["price"].sum()

    # Faturamento por produto
    faturamento_produtos = (
        vendas.groupby("product_id")
        .agg(
            quantidade_vendas=("event_id", "count"),
            faturamento=("price", "sum")
        )
        .reset_index()
    )

    # Adicionar nome do produto
    faturamento_produtos = faturamento_produtos.merge(
        produtos[["product_id", "title"]],
        on="product_id",
        how="left"
    )

    # Ordenar pelo maior faturamento
    faturamento_produtos = faturamento_produtos.sort_values(
        by="faturamento",
        ascending=False
    )

    return quantidade_vendas, faturamento_total, faturamento_produtos

def carregar_silver(caminho="data/silver"):
    """
    Carrega os dados tratados da camada Silver.
    """
    from pathlib import Path
    import pandas as pd

    pasta = Path(caminho)

    eventos = pd.read_parquet(pasta / "eventos.parquet")
    produtos = pd.read_parquet(pasta / "produtos.parquet")
    avaliacoes = pd.read_parquet(pasta / "avaliacoes.parquet")

    return eventos, produtos, avaliacoes

def salvar_gold(faturamento_produtos, caminho="data/gold"):
    """
    Salva as métricas Gold em formato Parquet.
    """
    from pathlib import Path

    pasta = Path(caminho)
    pasta.mkdir(parents=True, exist_ok=True)

    faturamento_produtos.to_parquet(
        pasta / "faturamento_por_produto.parquet",
        index=False
    )

    print("Dados Gold salvos com sucesso!")