from src.bronze.ingestao import carregar_dados
from src.silver.tratamento import tratar_dados, salvar_silver

# Bronze
eventos, produtos, avaliacoes = carregar_dados()

# Silver
eventos, produtos, avaliacoes = tratar_dados(
    eventos, produtos, avaliacoes
)

# Salvar arquivos Parquet
salvar_silver(eventos, produtos, avaliacoes)
