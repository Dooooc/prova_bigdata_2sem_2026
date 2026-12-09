# Análise dos resultados — MercadoFacil

## 1. Resultados obtidos na amostra

O processamento da amostra apresentou os seguintes resultados:

- Eventos: 60 registros, sendo 40 visualizações, 14 adições ao carrinho e 6 compras.
- Produtos: 10 produtos distribuídos entre eletrônicos (4), livros (3) e moda (3).
- Receita total das compras: R$ 1.816,26.
- Usuários com ao menos uma compra: 6.
- Categoria com maior receita: livros, com R$ 885,52.
- Acurácia do modelo de Machine Learning: 0,9444 (94,44%).
- Análise de sentimentos: 10 negativos, 3 neutros e 2 positivos.

Os resultados mostram que a categoria livros apresentou a maior participação na receita, com aproximadamente 48,76% do total.

## 2. Análise do modelo de Machine Learning

Foi utilizado o algoritmo DecisionTreeClassifier, com `random_state=42`, para garantir a reprodutibilidade.

As features utilizadas foram `price`, `price_ratio` e `user_bucket`, conforme especificado na atividade.

A divisão dos dados foi realizada com `train_test_split`, utilizando 70% dos registros para treinamento e 30% para teste, com `random_state=42` e `shuffle=True`.

A acurácia obtida foi de 0,9444, ou seja, o modelo classificou corretamente aproximadamente 94,44% das observações do conjunto de teste.

### Linha de base de comparação

Foi utilizado o DummyClassifier com estratégia `most_frequent`, que sempre prevê a classe mais frequente no conjunto de treinamento.

A distribuição completa apresenta 54 registros da classe 0 e 6 da classe 1, demonstrando um desbalanceamento entre as classes. No conjunto de teste, foram encontrados 16 registros da classe 0 e 2 da classe 1.

A linha de base obteve acurácia de 0,8889 (88,89%), enquanto o DecisionTreeClassifier alcançou 0,9444 (94,44%).

Portanto, a árvore de decisão apresentou desempenho 5,55 pontos percentuais superior à linha de base.

Apesar do resultado positivo, o desbalanceamento das classes e o tamanho reduzido da amostra exigem cautela na interpretação. É recomendável avaliar também precisão, recall, F1-score e matriz de confusão.

### Por que event_type_idx não pode ser utilizada como feature?

A variável `event_type_idx` representa uma transformação numérica do tipo de evento. Ela está diretamente relacionada ao comportamento que se deseja prever, podendo revelar indiretamente o resultado da conversão.

Sua utilização provocaria vazamento de informação (*data leakage*), pois o modelo teria acesso a uma informação que não deveria estar disponível no momento da previsão.

Por esse motivo, ela foi excluída das features, mantendo apenas `price`, `price_ratio` e `user_bucket`.

### Limitações do modelo

A amostra possui apenas 60 registros, o que é insuficiente para garantir que o desempenho se mantenha em dados reais e em maior escala.

Além disso, uma única divisão entre treino e teste pode produzir resultados diferentes dependendo da composição dos dados.

Como melhoria, seria possível utilizar validação cruzada, avaliar outras métricas, como precisão, recall e F1-score, e testar o modelo com um conjunto de dados maior e mais representativo.

## 3. Relação entre sentimento e rating

A classificação de sentimentos foi comparada com as avaliações numéricas dos produtos.

Na amostra, os resultados foram:

| Rating | Negativo | Neutro | Positivo |
|---|---:|---:|---:|
| 1 | 5 | 0 | 0 |
| 2 | 5 | 0 | 0 |
| 3 | 0 | 3 | 0 |
| 4 | 0 | 0 | 2 |
| 5 | 0 | 0 | 0 |

Os resultados apresentam correspondência entre as avaliações numéricas e os sentimentos identificados pelo léxico. As avaliações 1 e 2 foram classificadas como negativas, as avaliações 3 como neutras e as avaliações 4 como positivas.

Entretanto, essa correspondência deve ser interpretada com cautela, pois a amostra contém apenas 15 avaliações e não apresenta registros com rating 5.

## 4. Limitações da análise de sentimentos

A abordagem utiliza um léxico simples, contando palavras positivas e negativas. Ela não considera completamente o contexto em que as palavras aparecem.

Por exemplo, uma frase como "não gostei" pode ser interpretada incorretamente caso a negação não seja tratada adequadamente. Ironia, expressões regionais, erros de escrita e palavras com múltiplos significados também podem prejudicar a classificação.

Como melhoria, seria possível implementar tratamento de negação, ampliar o vocabulário e utilizar modelos de processamento de linguagem natural treinados em avaliações de produtos.

## 5. Considerações sobre os resultados

A amostra permitiu validar o funcionamento das etapas de ingestão, tratamento, processamento distribuído, análise, classificação e disponibilização dos resultados por API.

Os resultados foram reproduzidos tanto no ambiente local quanto no container Docker, demonstrando a possibilidade de executar o pipeline em um ambiente controlado e reproduzível.

Entretanto, os indicadores apresentados representam somente a amostra fornecida. Para conclusões de negócio mais robustas, seria necessário processar um volume maior de dados e avaliar o comportamento dos modelos em diferentes cenários.