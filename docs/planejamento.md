\# Planejamento do Projeto — MercadoFacil



\## 1. Problema de negócio



O MercadoFacil é uma plataforma de comércio eletrônico que gera dados relacionados à navegação dos usuários, visualização de produtos, adições ao carrinho, compras e avaliações.



O desafio consiste em organizar e processar esses dados para transformar registros brutos em informações úteis para o negócio.



Sem uma estrutura adequada de processamento e análise, torna-se difícil identificar categorias mais rentáveis, compreender o comportamento dos consumidores e avaliar a experiência dos clientes.



\## 2. Objetivos mensuráveis



O projeto tem como objetivos:



\- Processar os arquivos de eventos, produtos, avaliações e features.

\- Eliminar registros duplicados e dados inválidos na camada Silver.

\- Gerar indicadores de faturamento por produto e categoria.

\- Identificar usuários que realizaram compras.

\- Classificar avaliações utilizando análise de sentimentos.

\- Treinar um modelo de Machine Learning para prever conversões.

\- Disponibilizar indicadores por meio de uma API HTTP.

\- Executar o pipeline em ambiente local e em container Docker.

\- Demonstrar uma arquitetura que possa ser expandida para grandes volumes de dados na nuvem.



\## 3. Dados e fontes



Os dados utilizados são arquivos fornecidos na estrutura do projeto.



| Arquivo | Conteúdo | Formato |

|---|---|---|

| events.jsonl | Eventos dos usuários | JSONL |

| products.json | Cadastro de produtos | JSON |

| reviews.jsonl | Avaliações dos produtos | JSONL |

| features.parquet | Características para Machine Learning | Parquet |

| titles.txt | Títulos para contagem de palavras | TXT |



Os dados são utilizados como fonte para as etapas de ingestão, tratamento, processamento e análise.



\## 4. Ferramentas de Big Data



\### Python



Utilizado para implementar as etapas de processamento, integração, análise e disponibilização dos resultados.



\### Pandas



Utilizado para leitura, transformação e manipulação de dados tabulares.



\### Apache Spark



Utilizado para processamento distribuído, operações com RDD e consultas estruturadas com Spark SQL.



\### Parquet



Formato colunar utilizado para armazenar dados tratados, permitindo leitura eficiente e organização dos dados analíticos.



\### MapReduce com MRJob



Utilizado na etapa de contagem de palavras, demonstrando o paradigma de processamento distribuído por meio das etapas de mapeamento e redução.



\### Scikit-learn



Utilizado para treinamento e avaliação do modelo de classificação de conversão.



\### Docker



Utilizado para empacotar a aplicação e suas dependências em um ambiente reproduzível.



\### AWS S3, Glue e Athena



Planejados para a arquitetura em nuvem:



\- S3: armazenamento dos dados.

\- Glue: processamento ETL e catalogação.

\- Athena: consultas SQL diretamente sobre os dados armazenados.



\## 5. Arquitetura proposta



A arquitetura utiliza o conceito de Data Lake com separação das camadas Bronze, Silver e Gold.



\- \*\*Bronze:\*\* recebe os dados originais.

\- \*\*Silver:\*\* aplica limpeza, padronização e validação.

\- \*\*Gold:\*\* armazena resultados agregados e indicadores analíticos.



Após a geração dos indicadores, os resultados podem ser consultados pela API e utilizados em visualizações.



Na arquitetura em nuvem, o armazenamento pode ser realizado no S3, o processamento pelo Glue e as consultas pelo Athena.



O desenho da arquitetura está disponível em `docs/img/arquitetura.png`.



\## 6. Riscos e limitações



| Risco | Impacto | Mitigação |

|---|---|---|

| Dados duplicados | Indicadores incorretos | Remoção de duplicidades na Silver |

| Valores ausentes ou inválidos | Erros nas análises | Validação e tratamento dos registros |

| Desbalanceamento das classes | Avaliação inadequada do modelo | Comparação com baseline e métricas adicionais |

| Baixo volume de dados na amostra | Resultados pouco generalizáveis | Testes com volumes maiores |

| Falhas de infraestrutura | Interrupção do processamento | Docker e ambientes reproduzíveis |

| Custos na nuvem | Aumento de despesas | Dimensionamento e monitoramento dos recursos |



\## 7. Cronograma de execução



O desenvolvimento foi organizado nas seguintes etapas:



| Etapa | Atividade |

|---|---|

| 1 | Análise dos requisitos e dos dados |

| 2 | Configuração do ambiente e dependências |

| 3 | Implementação da ingestão Bronze |

| 4 | Tratamento e validação Silver |

| 5 | Geração dos indicadores Gold |

| 6 | Implementação das etapas de processamento e análise |

| 7 | Construção do pipeline integrado |

| 8 | Desenvolvimento e validação da API |

| 9 | Configuração e testes com Docker |

| 10 | Documentação e visualizações |

| 11 | Planejamento da execução em nuvem |



\## 8. Resultado esperado



O resultado esperado é uma solução capaz de receber dados brutos, aplicar tratamento, executar análises e disponibilizar indicadores de negócio.



A arquitetura também demonstra como os componentes podem ser adaptados para processamento de grandes volumes de dados utilizando serviços de nuvem, mantendo uma execução local reproduzível para validação.
