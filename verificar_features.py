import pandas as pd

features = pd.read_parquet("data/amostra/features.parquet")

print("Quantidade de registros:", len(features))
print("\nColunas:")
print(features.columns.tolist())

print("\nPrimeiros registros:")
print(features.head())

print("\nTipos de dados:")
print(features.dtypes)
