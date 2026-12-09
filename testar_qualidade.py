from src.bronze.ingestao import carregar_dados
from src.silver.tratamento import tratar_dados

eventos, produtos, avaliacoes = carregar_dados()

# Inserir registros inválidos para testar a Silver
eventos = eventos.copy()
produtos = produtos.copy()
avaliacoes = avaliacoes.copy()

# Evento duplicado
eventos = __import__("pandas").concat(
    [eventos, eventos.iloc[[0]]],
    ignore_index=True
)

# Produto com preço inválido
produto_invalido = produtos.iloc[[0]].copy()
produto_invalido.loc[:, "product_id"] = 9999
produto_invalido.loc[:, "price"] = -10
produtos = __import__("pandas").concat(
    [produtos, produto_invalido],
    ignore_index=True
)

# Avaliação com nota inválida
avaliacao_invalida = avaliacoes.iloc[[0]].copy()
avaliacao_invalida.loc[:, "review_id"] = "rev-invalida"
avaliacao_invalida.loc[:, "rating"] = 8
avaliacoes = __import__("pandas").concat(
    [avaliacoes, avaliacao_invalida],
    ignore_index=True
)

# Aplicar tratamento
eventos_silver, produtos_silver, avaliacoes_silver = tratar_dados(
    eventos, produtos, avaliacoes
)

print("\nTESTE DE QUALIDADE")
print("Eventos antes:", len(eventos))
print("Eventos depois:", len(eventos_silver))
print("Produtos antes:", len(produtos))
print("Produtos depois:", len(produtos_silver))
print("Avaliacoes antes:", len(avaliacoes))
print("Avaliacoes depois:", len(avaliacoes_silver))
