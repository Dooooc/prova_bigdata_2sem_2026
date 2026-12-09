import argparse
import csv
import json
from pathlib import Path


PALAVRAS_POSITIVAS = {
    "excelente", "adorei", "recomendo", "otima", "rapida",
    "satisfeito", "perfeito", "funcionou", "bem", "gostei",
    "muito", "bastante", "super", "qualidade"
}

PALAVRAS_NEGATIVAS = {
    "pessimo", "quebrou", "nao", "ruim", "defeito",
    "horrivel", "decepcionado", "fraco", "perda"
}


def analisar_sentimento(texto):
    palavras = texto.lower().split()

    tokens = len(palavras)

    positivas = sum(
        palavra in PALAVRAS_POSITIVAS
        for palavra in palavras
    )

    negativas = sum(
        palavra in PALAVRAS_NEGATIVAS
        for palavra in palavras
    )

    if positivas > negativas:
        sentimento = "pos"
    elif negativas > positivas:
        sentimento = "neg"
    else:
        sentimento = "neu"

    return tokens, sentimento


def executar(caminho_entrada, caminho_saida):
    entrada = Path(caminho_entrada)

    if entrada.is_dir():
        entrada = entrada / "reviews.jsonl"

    if not entrada.is_file():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {entrada}"
        )

    resultados = []

    with entrada.open("r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            try:
                avaliacao = json.loads(linha)

                review_id = avaliacao["review_id"]
                texto = avaliacao["text"]

                tokens, sentimento = analisar_sentimento(texto)

                resultados.append((
                    review_id,
                    tokens,
                    sentimento
                ))

            except (json.JSONDecodeError, KeyError) as erro:
                raise ValueError(
                    f"Avaliação inválida na linha {numero_linha}"
                ) from erro

    resultados.sort(key=lambda item: item[0])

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
            "review_id",
            "tokens",
            "sentiment"
        ])

        escritor.writerows(resultados)


def main():
    parser = argparse.ArgumentParser(
        description="Classificação de sentimentos por léxico"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()