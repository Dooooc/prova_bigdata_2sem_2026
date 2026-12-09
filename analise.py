
import pandas as pd

# Carregar os dados
events = pd.read_json("data/amostra/events.jsonl", lines=True)
products = pd.read_json("data/amostra/products.json")
reviews = pd.read_json("data/amostra/reviews.jsonl", lines=True)

datasets = {
    "EVENTOS": events,
    "PRODUTOS": products,
    "AVALIACOES": reviews
}

for nome, df in datasets.items():
    print(f"\n{'=' * 40}")
    print(nome)
    print(f"{'=' * 40}")

    print("Quantidade de registros:", len(df))
    print("Colunas:", list(df.columns))
    print("Valores ausentes:")
    print(df.isnull().sum())
    print("Linhas duplicadas:", df.duplicated().sum())

print("\nDISTRIBUICAO DOS EVENTOS")
print(events["event_type"].value_counts())

print("\nDISTRIBUICAO DAS CATEGORIAS")
print(products["category"].value_counts())

print("\nDISTRIBUICAO DAS AVALIACOES")
print(reviews["rating"].value_counts().sort_index())


print("\nVERIFICACAO DE INTEGRIDADE")

# Produtos referenciados nos eventos que não existem no cadastro
eventos_sem_produto = events[~events["product_id"].isin(products["product_id"])]

# Produtos referenciados nas avaliações que não existem no cadastro
avaliacoes_sem_produto = reviews[~reviews["product_id"].isin(products["product_id"])]

print("Eventos com produto inexistente:", len(eventos_sem_produto))
print("Avaliações com produto inexistente:", len(avaliacoes_sem_produto))

# Verificar preços inválidos
print("Preços inválidos nos eventos:", (events["price"] <= 0).sum())
print("Preços inválidos nos produtos:", (products["price"] <= 0).sum())

# Verificar notas fora do intervalo esperado
print("Avaliações fora do intervalo de 1 a 5:",
      ((reviews["rating"] < 1) | (reviews["rating"] > 5)).sum())

# Verificar tipos de eventos
print("\nTipos de eventos encontrados:")
print(events["event_type"].unique())


print("\nMETRICAS DE VENDAS")

# Considerar somente eventos de compra
vendas = events[events["event_type"] == "purchase"].copy()

# Quantidade de compras
quantidade_vendas = len(vendas)

# Faturamento total
faturamento_total = vendas["price"].sum()

print("Quantidade de compras:", quantidade_vendas)
print(f"Faturamento total: R$ {faturamento_total:.2f}")

# Faturamento por produto
faturamento_produtos = (
    vendas.groupby("product_id")["price"]
    .agg(["count", "sum"])
    .reset_index()
)

faturamento_produtos = faturamento_produtos.merge(
    products[["product_id", "title"]],
    on="product_id",
    how="left"
)

faturamento_produtos = faturamento_produtos.sort_values(
    by="sum",
    ascending=False
)

print("\nFATURAMENTO POR PRODUTO")
print(faturamento_produtos)
