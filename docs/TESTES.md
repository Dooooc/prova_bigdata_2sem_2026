# Testes do Pipeline

## Objetivo

Verificar a qualidade dos dados tratados na camada Silver e a precisão das métricas geradas na camada Gold.

## Testes automatizados

Os testes foram implementados utilizando a biblioteca unittest do Python.

| Teste | Descrição | Resultado |
|---|---|---|
| test_silver_preserva_dados_validos | Verifica a preservação de registros válidos | Aprovado |
| test_silver_remove_evento_duplicado | Verifica a remoção de eventos duplicados | Aprovado |
| test_silver_remove_preco_negativo | Verifica a remoção de produtos com preço negativo e seus eventos associados | Aprovado |
| test_silver_remove_avaliacao_nota_invalida | Verifica a remoção de avaliações com notas fora do intervalo de 1 a 5 | Aprovado |
| test_gold_calcula_faturamento | Verifica a quantidade de compras e o faturamento | Aprovado |

## Resultado da execução

Comando utilizado:

python -m unittest discover -s tests -v

Resultado: 5 testes executados e aprovados.

## Conclusão

Os testes demonstraram que as regras implementadas na camada Silver removem os registros inválidos previstos e preservam os dados válidos.

A camada Gold também apresentou os resultados esperados para o cálculo de quantidade de compras e faturamento.
