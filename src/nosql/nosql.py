import argparse
import json
from collections import Counter
from pathlib import Path


CAMPOS = ["product_id", "category", "brand", "price", "title"]


def parse_catalogo(dados):
    """Normaliza os produtos e preserva a ordem dos campos."""
    produtos = []

    for produto in dados:
        normalizado = {
            "product_id": int(produto["product_id"]),
            "category": produto["category"],
            "brand": produto["brand"],
            "price": float(produto["price"]),
            "title": produto["title"],
        }

        produtos.append(normalizado)

    return produtos


def imprimir_catalogo(produtos):
    """Serializa o catálogo em JSON."""
    return json.dumps(
        produtos,
        ensure_ascii=False,
        indent=2
    )


def testar_serializacao(produtos):
    """Verifica se a serialização e desserialização preservam os dados."""
    primeira_leitura = parse_catalogo(produtos)
    texto_json = imprimir_catalogo(primeira_leitura)
    segunda_leitura = parse_catalogo(json.loads(texto_json))

    assert segunda_leitura == primeira_leitura

    return True


def consultar_categorias(produtos):
    """Conta quantos produtos existem em cada categoria."""
    contagem = Counter(
        produto["category"] for produto in produtos
    )

    return dict(sorted(contagem.items()))


def executar(caminho_entrada, caminho_saida):
    entrada = Path(caminho_entrada)

    if entrada.is_dir():
        entrada = entrada / "products.json"

    if not entrada.is_file():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {entrada}"
        )

    with entrada.open("r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    produtos = parse_catalogo(dados)

    testar_serializacao(produtos)

    resultado = consultar_categorias(produtos)

    saida = Path(caminho_saida)
    saida.parent.mkdir(parents=True, exist_ok=True)

    with saida.open("w", encoding="utf-8", newline="\n") as arquivo:
        json.dump(
            resultado,
            arquivo,
            ensure_ascii=False,
            indent=2
        )
        arquivo.write("\n")


def main():
    parser = argparse.ArgumentParser(
        description="Consulta de catálogo utilizando modelo NoSQL"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()