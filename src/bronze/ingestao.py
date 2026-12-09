
from pathlib import Path
import pandas as pd


def carregar_dados(caminho_dados="data/amostra"):
    """
    Carrega os dados brutos da amostra.
    """

    pasta = Path(caminho_dados)

    eventos = pd.read_json(
        pasta / "events.jsonl",
        lines=True
    )

    produtos = pd.read_json(
        pasta / "products.json"
    )

    avaliacoes = pd.read_json(
        pasta / "reviews.jsonl",
        lines=True
    )

    return eventos, produtos, avaliacoes


if __name__ == "__main__":
    eventos, produtos, avaliacoes = carregar_dados()

    print("INGESTAO BRONZE CONCLUIDA")
    print("Eventos:", len(eventos))
    print("Produtos:", len(produtos))
    print("Avaliacoes:", len(avaliacoes))
