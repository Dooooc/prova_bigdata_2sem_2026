\# Modelo Dimensional — MercadoFacil



\## 1. Objetivo



O modelo dimensional tem como objetivo organizar os dados do MercadoFacil para facilitar consultas analíticas e apoiar decisões de negócio.



Foi escolhido o modelo estrela (\*Star Schema\*), pois ele separa os dados de análise em uma tabela fato central e dimensões relacionadas.



\## 2. Granularidade



A granularidade definida é de \*\*um registro por evento realizado por um usuário\*\*.



Cada linha da tabela fato representa uma ocorrência, como visualização de produto, adição ao carrinho ou compra.



Essa escolha permite analisar o comportamento dos usuários e também calcular indicadores de vendas.



\## 3. Tabela fato



\### FATO\_EVENTO



Armazena os eventos realizados pelos usuários.



| Campo | Descrição |

|---|---|

| evento\_id | Identificador do evento |

| usuario\_sk | Chave estrangeira da dimensão usuário |

| produto\_sk | Chave estrangeira da dimensão produto |

| data\_sk | Chave estrangeira da dimensão tempo |

| tipo\_evento\_sk | Chave estrangeira da dimensão tipo de evento |

| valor | Valor associado ao evento |

| quantidade | Medida quantitativa, com valor 1 por evento |



A tabela permite calcular quantidade de eventos, compras e receita.



\## 4. Tabelas dimensão



\### DIM\_USUARIO



Armazena informações relacionadas aos usuários.



| Campo | Descrição |

|---|---|

| usuario\_sk | Chave substituta da dimensão |

| usuario\_id | Identificador original do usuário |



Permite agrupar eventos e compras por usuário.



\### DIM\_PRODUTO



Armazena informações descritivas dos produtos.



| Campo | Descrição |

|---|---|

| produto\_sk | Chave substituta da dimensão |

| produto\_id | Identificador original do produto |

| categoria | Categoria do produto |

| marca | Marca do produto |

| titulo | Nome ou descrição do produto |



Permite analisar receita e quantidade de compras por produto, marca e categoria.



\### DIM\_TEMPO



Armazena informações de calendário.



| Campo | Descrição |

|---|---|

| data\_sk | Chave da dimensão |

| data\_completa | Data do evento |

| ano | Ano |

| mes | Mês |

| dia | Dia do mês |



Permite analisar tendências e comparar resultados por períodos.



\### DIM\_TIPO\_EVENTO



Armazena os tipos de eventos registrados.



| Campo | Descrição |

|---|---|

| tipo\_evento\_sk | Chave substituta |

| tipo\_evento | Tipo do evento |



Exemplos: `view`, `add\_to\_cart` e `purchase`.



\## 5. Medidas



As principais medidas da tabela fato são:



\- \*\*Quantidade:\*\* representa a quantidade de eventos registrados.

\- \*\*Valor:\*\* representa o valor associado ao evento.

\- \*\*Receita:\*\* calculada pela soma do valor dos eventos cujo tipo seja `purchase`.



A receita deve considerar somente eventos de compra, evitando contabilizar visualizações e adições ao carrinho como vendas.



\## 6. Relacionamentos



A tabela FATO\_EVENTO se relaciona com as quatro dimensões por meio de chaves estrangeiras:



\- FATO\_EVENTO → DIM\_USUARIO

\- FATO\_EVENTO → DIM\_PRODUTO

\- FATO\_EVENTO → DIM\_TEMPO

\- FATO\_EVENTO → DIM\_TIPO\_EVENTO



Cada dimensão pode estar relacionada a vários registros da tabela fato.



\## 7. Consulta analítica proposta



A consulta analítica definida responde à seguinte pergunta de negócio:



\*\*Qual é a receita total de compras por categoria de produto?\*\*



A consulta relaciona a tabela fato com as dimensões de produto e tipo de evento, filtra somente as compras e agrupa os resultados por categoria.



O resultado permite identificar quais categorias geram maior receita e apoiar decisões comerciais, como planejamento de estoque e ações de marketing.



O código SQL de criação das tabelas e da consulta está disponível no arquivo `modelo-dimensional.sql`.
