import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


def executar(caminho_entrada, caminho_saida):
    entrada = Path(caminho_entrada)

    if entrada.is_dir():
        entrada = entrada / "features.parquet"

    if not entrada.is_file():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {entrada}"
        )

    dados = pd.read_parquet(entrada)

    # Features definidas pela especificação da prova.
    X = dados[["price", "price_ratio", "user_bucket"]]

    # Variável que o modelo deve prever.
    y = dados["converteu"]

    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=42,
        shuffle=True
    )

    modelo = DecisionTreeClassifier(random_state=42)

    modelo.fit(X_treino, y_treino)

    previsoes = modelo.predict(X_teste)

    acuracia = accuracy_score(y_teste, previsoes)

    resultado = {
        "accuracy": round(float(acuracia), 4)
    }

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
        description="Classificação utilizando Decision Tree"
    )

    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)

    argumentos = parser.parse_args()

    executar(argumentos.input, argumentos.output)


if __name__ == "__main__":
    main()