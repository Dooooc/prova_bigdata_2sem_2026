import argparse
import csv
from pathlib import Path


def executar(caminho_entrada, caminho_saida):
    entrada = Path(caminho_entrada)

    if not entrada.is_file():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {entrada}"
        )

    categorias = []

    with entrada.open("r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            categorias.append({
                "category": linha["category"],
                "revenue": float(linha["revenue"])
            })

    # Receita decrescente e categoria crescente em caso de empate.
    categorias.sort(
        key=lambda item: (-item["revenue"], item["category"])
    )

    # Seleciona as cinco primeiras categorias.
    top_categorias = categorias[:5]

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

        escritor.writerow(["category", "revenue", "rank"])

        for posicao, categoria in enumerate(top_categorias, start=1):
            escritor.writerow([
                categoria["category"],
                f"{categoria['revenue']:.2f}",
                posicao
            ])


def main():
    parser = argparse.ArgumentParser(
        description="Ranking das categorias por receita"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()