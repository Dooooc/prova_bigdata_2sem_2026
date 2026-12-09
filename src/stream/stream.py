import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def consumir_eventos(caminho_entrada):
    caminho = Path(caminho_entrada)

    if caminho.is_dir():
        caminho = caminho / "events.jsonl"

    if not caminho.is_file():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {caminho}"
        )

    contagens = Counter()

    with caminho.open("r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            try:
                evento = json.loads(linha)
                tipo = evento["event_type"]
                contagens[tipo] += 1
            except (json.JSONDecodeError, KeyError) as erro:
                raise ValueError(
                    f"Evento inválido na linha {numero_linha}"
                ) from erro

    return contagens


def salvar_resultado(contagens, caminho_saida):
    caminho = Path(caminho_saida)
    caminho.parent.mkdir(parents=True, exist_ok=True)

    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo, lineterminator="\n")
        escritor.writerow(["event_type", "count"])

        for tipo, quantidade in sorted(contagens.items()):
            escritor.writerow([tipo, quantidade])


def main():
    parser = argparse.ArgumentParser(
        description="Contagem de eventos por tipo usando fluxo"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    contagens = consumir_eventos(argumentos.input)
    salvar_resultado(contagens, argumentos.output)


if __name__ == "__main__":
    main()