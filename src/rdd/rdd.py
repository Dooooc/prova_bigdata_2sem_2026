import argparse
import csv
import json
from pathlib import Path

from pyspark.sql import SparkSession


def executar(caminho_entrada, caminho_saida):
    entrada = Path(caminho_entrada)

    if entrada.is_dir():
        entrada = entrada / "events.jsonl"

    if not entrada.is_file():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {entrada}"
        )

    spark = (
        SparkSession.builder
        .appName("ReceitaPorUsuario")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        rdd = spark.sparkContext.textFile(str(entrada))

        eventos = rdd.map(lambda linha: json.loads(linha))

        compras = eventos.filter(
            lambda evento: evento["event_type"] == "purchase"
        )

        receitas = compras.map(
            lambda evento: (
                int(evento["user_id"]),
                float(evento["price"])
            )
        )

        receita_por_usuario = receitas.reduceByKey(
            lambda valor1, valor2: valor1 + valor2
        )

        resultados = sorted(
            receita_por_usuario.collect(),
            key=lambda item: item[0]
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

            escritor.writerow(["user_id", "revenue"])

            for usuario, receita in resultados:
                escritor.writerow([
                    usuario,
                    f"{receita:.2f}"
                ])

    finally:
        spark.stop()


def main():
    parser = argparse.ArgumentParser(
        description="Receita por usuário utilizando Spark RDD"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()