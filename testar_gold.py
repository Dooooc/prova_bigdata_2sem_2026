from src.gold.metricas import carregar_silver, gerar_metricas

# Carregar dados diretamente da Silver
eventos, produtos, avaliacoes = carregar_silver()

# Gerar métricas Gold
quantidade, faturamento, ranking = gerar_metricas(
    eventos, produtos
)

print("\nGOLD CONSUMINDO DADOS DA SILVER")
print("Eventos carregados:", len(eventos))
print("Produtos carregados:", len(produtos))
print("Avaliacoes carregadas:", len(avaliacoes))

print("\nRESULTADO DA GOLD")
print("Quantidade de compras:", quantidade)
print(f"Faturamento total: R$ {faturamento:.2f}")

print("\nFATURAMENTO POR PRODUTO")
print(ranking.to_string(index=False))
