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
                "revenue": float(linha["revenue"]),
                "rank": int(linha["rank"])
            })

    # Calcula a receita total.
    receita_total = sum(
        categoria["revenue"] for categoria in categorias
    )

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

        escritor.writerow([
            "category",
            "revenue",
            "rank",
            "pct_share"
        ])

        # Mantém a ordem do ranking.
        categorias.sort(key=lambda item: item["rank"])

        for categoria in categorias:
            if receita_total > 0:
                percentual = (
                    categoria["revenue"] / receita_total
                ) * 100
            else:
                percentual = 0.0

            escritor.writerow([
                categoria["category"],
                f"{categoria['revenue']:.2f}",
                categoria["rank"],
                f"{percentual:.2f}"
            ])


def main():
    parser = argparse.ArgumentParser(
        description="Geração dos dados para o dashboard"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()