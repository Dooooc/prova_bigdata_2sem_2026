import argparse
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path


# Localiza a raiz do projeto, independentemente da pasta atual.
ROOT = Path(__file__).resolve().parents[2]

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.bronze.ingestao import carregar_dados
from src.silver.tratamento import tratar_dados, salvar_silver


def executar_estagio(script, entrada, saida):
    """Executa um estágio Python do projeto."""

    comando = [
        sys.executable,
        str(ROOT / script),
        "--input",
        str(entrada),
        "--output",
        str(saida)
    ]

    subprocess.run(
        comando,
        cwd=ROOT,
        check=True
    )


def ler_csv(caminho):
    """Lê um arquivo CSV e retorna suas linhas."""

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def executar(caminho_entrada, caminho_saida):
    entrada = Path(caminho_entrada).resolve()

    if not entrada.is_dir():
        raise FileNotFoundError(
            f"Diretório de entrada não encontrado: {entrada}"
        )

    arquivos_obrigatorios = [
        "titles.txt",
        "events.jsonl",
        "products.json",
        "features.parquet",
        "reviews.jsonl"
    ]

    for nome in arquivos_obrigatorios:
        if not (entrada / nome).is_file():
            raise FileNotFoundError(
                f"Arquivo obrigatório não encontrado: {nome}"
            )

    saida = Path(caminho_saida).resolve()
    saida.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as temporario:
        pasta = Path(temporario)

        # 1. Bronze e Silver
        eventos, produtos, avaliacoes = carregar_dados(entrada)

        eventos, produtos, avaliacoes = tratar_dados(
            eventos, produtos, avaliacoes
        )

        pasta_silver = pasta / "silver"

        salvar_silver(
            eventos,
            produtos,
            avaliacoes,
            caminho=pasta_silver
        )

        # 2. WordCount
        executar_estagio(
            "src/wordcount/wordcount.py",
            entrada / "titles.txt",
            pasta / "wordcount.csv"
        )

        # 3. Stream
        executar_estagio(
            "src/stream/stream.py",
            entrada / "events.jsonl",
            pasta / "event_counts.csv"
        )

        # 4. NoSQL
        executar_estagio(
            "src/nosql/nosql.py",
            entrada / "products.json",
            pasta / "catalog_query.json"
        )

        # 5. RDD
        executar_estagio(
            "src/rdd/rdd.py",
            entrada / "events.jsonl",
            pasta / "revenue_by_user.csv"
        )

        # 6. SQL
        executar_estagio(
            "src/sql/sql.py",
            pasta_silver,
            pasta / "revenue_by_category.csv"
        )

        # 7. Machine Learning
        executar_estagio(
            "src/ml/ml.py",
            entrada / "features.parquet",
            pasta / "ml_metrics.json"
        )

        # 8. NLP
        executar_estagio(
            "src/nlp/nlp.py",
            entrada / "reviews.jsonl",
            pasta / "sentiment.csv"
        )

        # 9. Data Warehouse
        executar_estagio(
            "src/dw/dw.py",
            pasta / "revenue_by_category.csv",
            pasta / "top_categories.csv"
        )

        # 10. Visualização
        executar_estagio(
            "src/viz/viz.py",
            pasta / "top_categories.csv",
            pasta / "dashboard_dataset.csv"
        )

        # Reúne os resultados dos estágios.
        with open(
            pasta / "event_counts.csv",
            encoding="utf-8",
            newline=""
        ) as arquivo:
            event_counts = {
                linha["event_type"]: int(linha["count"])
                for linha in csv.DictReader(arquivo)
            }

        with open(
            pasta / "catalog_query.json",
            encoding="utf-8"
        ) as arquivo:
            produtos_por_categoria = json.load(arquivo)

        usuarios_com_receita = len(
            ler_csv(pasta / "revenue_by_user.csv")
        )

        categorias = ler_csv(pasta / "top_categories.csv")

        categorias_ranqueadas = [
            linha["category"] for linha in categorias
        ]

        top_category = (
            categorias[0]["category"] if categorias else None
        )

        with open(
            pasta / "ml_metrics.json",
            encoding="utf-8"
        ) as arquivo:
            ml_accuracy = json.load(arquivo)["accuracy"]

        sentiment_counts = {
            "neg": 0,
            "neu": 0,
            "pos": 0
        }

        for linha in ler_csv(pasta / "sentiment.csv"):
            sentiment_counts[linha["sentiment"]] += 1

        resumo = {
            "event_counts": event_counts,
            "products_por_categoria": produtos_por_categoria,
            "usuarios_com_receita": usuarios_com_receita,
            "categorias_ranqueadas": categorias_ranqueadas,
            "top_category": top_category,
            "ml_accuracy": ml_accuracy,
            "sentiment_counts": sentiment_counts
        }

        with saida.open("w", encoding="utf-8") as arquivo:
            json.dump(
                resumo,
                arquivo,
                ensure_ascii=False,
                indent=2
            )

            arquivo.write("\n")

    print("Pipeline executado com sucesso!")
    print(f"Resumo salvo em: {saida}")


def main():
    parser = argparse.ArgumentParser(
        description="Execução integrada do pipeline de Big Data"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()