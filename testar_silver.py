from src.bronze.ingestao import carregar_dados
from src.silver.tratamento import tratar_dados

# Bronze: carregar dados originais
eventos, produtos, avaliacoes = carregar_dados()

# Silver: tratar e validar os dados
eventos_silver, produtos_silver, avaliacoes_silver = tratar_dados(
    eventos, produtos, avaliacoes
)

print("\nRESULTADO DA CAMADA SILVER")
print("Eventos:", len(eventos_silver))
print("Produtos:", len(produtos_silver))
print("Avaliacoes:", len(avaliacoes_silver))

print("\nVALIDACAO")
print("Eventos com valores ausentes:", eventos_silver.isnull().sum().sum())
print("Produtos com valores ausentes:", produtos_silver.isnull().sum().sum())
print("Avaliacoes com valores ausentes:", avaliacoes_silver.isnull().sum().sum())
