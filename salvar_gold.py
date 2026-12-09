from src.gold.metricas import carregar_silver, gerar_metricas, salvar_gold

# Carregar dados da Silver
eventos, produtos, avaliacoes = carregar_silver()

# Gerar métricas
quantidade, faturamento, ranking = gerar_metricas(
    eventos, produtos
)

# Salvar resultado Gold
salvar_gold(ranking)

print("\nRESUMO")
print("Quantidade de compras:", quantidade)
print(f"Faturamento total: R$ {faturamento:.2f}")
