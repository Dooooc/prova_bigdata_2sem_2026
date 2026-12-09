
def tratar_dados(eventos, produtos, avaliacoes):
    """
    Limpa e valida os dados para a camada Silver.
    """

    # Criar cópias para preservar os dados originais
    eventos = eventos.copy()
    produtos = produtos.copy()
    avaliacoes = avaliacoes.copy()

    # Remover duplicidades
    eventos = eventos.drop_duplicates(subset=["event_id"])
    produtos = produtos.drop_duplicates(subset=["product_id"])
    avaliacoes = avaliacoes.drop_duplicates(subset=["review_id"])

    # Remover registros com campos obrigatórios ausentes
    eventos = eventos.dropna(
        subset=["event_id", "user_id", "product_id", "event_type", "price", "ts"]
    )

    produtos = produtos.dropna(
        subset=["product_id", "category", "brand", "price", "title"]
    )

    avaliacoes = avaliacoes.dropna(
        subset=["review_id", "product_id", "rating", "text"]
    )

    # Manter apenas preços positivos
    eventos = eventos[eventos["price"] > 0]
    produtos = produtos[produtos["price"] > 0]

    # Manter apenas referências a produtos existentes
    eventos = eventos[eventos["product_id"].isin(produtos["product_id"])]
    avaliacoes = avaliacoes[
        avaliacoes["product_id"].isin(produtos["product_id"])
    ]

    # Manter avaliações entre 1 e 5
    avaliacoes = avaliacoes[
        avaliacoes["rating"].between(1, 5)
    ]

    return eventos, produtos, avaliacoes

def salvar_silver(eventos, produtos, avaliacoes, caminho="data/silver"):
    """
    Salva os dados tratados em arquivos Parquet.
    """
    from pathlib import Path

    pasta = Path(caminho)
    pasta.mkdir(parents=True, exist_ok=True)

    eventos.to_parquet(pasta / "eventos.parquet", index=False)
    produtos.to_parquet(pasta / "produtos.parquet", index=False)
    avaliacoes.to_parquet(pasta / "avaliacoes.parquet", index=False)

    print("Dados Silver salvos com sucesso!")