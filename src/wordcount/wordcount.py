
import argparse
import csv
from pathlib import Path

from mrjob.job import MRJob
from mrjob.step import MRStep


class ContagemPalavras(MRJob):

    def mapper(self, _, linha):
        """Map: emite cada palavra com ocorrência igual a 1."""
        for palavra in linha.split():
            yield palavra, 1

    def reducer(self, palavra, ocorrencias):
        """Reduce: soma as ocorrências de cada palavra."""
        yield palavra, sum(ocorrencias)

    def steps(self):
        """Define as etapas Map e Reduce do processamento."""
        return [
            MRStep(
                mapper=self.mapper,
                reducer=self.reducer
            )
        ]


def executar(caminho_entrada: Path, caminho_saida: Path) -> None:
    """Executa o MapReduce e grava o resultado em CSV."""

    if not caminho_entrada.is_file():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {caminho_entrada}"
        )

    job = ContagemPalavras(args=[str(caminho_entrada)])

    resultados = []

    # O framework realiza o agrupamento (Shuffle) entre Map e Reduce.
    with job.make_runner() as runner:
        runner.run()

        for linha in runner.cat_output():
         for palavra, quantidade in job.parse_output([linha]):
          resultados.append((palavra, int(quantidade)))

    # Ordenação: quantidade decrescente e palavra crescente.
    resultados.sort(key=lambda item: (-item[1], item[0]))

    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with caminho_saida.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as arquivo:
        escritor = csv.writer(arquivo, lineterminator="\n")
        escritor.writerow(["word", "count"])
        escritor.writerows(resultados)


def main():
    parser = argparse.ArgumentParser(
        description="WordCount utilizando MapReduce"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()
