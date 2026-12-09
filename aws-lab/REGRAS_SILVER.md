\# Regras de Validação — Camada Silver



\## 1. Objetivo



A camada Silver tem como objetivo garantir a qualidade, consistência e integridade dos dados recebidos na camada Bronze antes de sua utilização nas análises da camada Gold.



O processamento é realizado com Apache Spark, utilizando validações de campos obrigatórios, regras de negócio, deduplicação e integridade referencial.



Os registros que não atendem às regras são encaminhados para a quarentena, acompanhados de seus respectivos motivos de rejeição.



\## 2. Campos obrigatórios



Os campos são considerados inválidos quando apresentam valor nulo. Para campos do tipo texto, também são rejeitados valores vazios ou compostos apenas por espaços.



\### 2.1 Eventos (events)



\- `event\_id`

\- `user\_id`

\- `product\_id`

\- `event\_type`

\- `price`

\- `ts`



\### 2.2 Produtos (products)



\- `product\_id`

\- `category`

\- `brand`

\- `price`

\- `title`



\### 2.3 Avaliações (reviews)



\- `review\_id`

\- `product\_id`

\- `rating`

\- `text`



\## 3. Regras de negócio



\### 3.1 Eventos



\- O campo `event\_type` deve pertencer ao domínio permitido: `view`, `add\_to\_cart` ou `purchase`.

\- O campo `price` deve possuir valor maior que zero.



Motivos de rejeição:

\- `event\_type\_fora\_do\_dominio`

\- `preco\_evento\_invalido`



\### 3.2 Produtos



\- O campo `price` deve possuir valor maior que zero.



Motivo de rejeição:

\- `preco\_produto\_invalido`



\### 3.3 Avaliações



\- O campo `rating` deve apresentar valor entre 1 e 5, inclusive.



Motivo de rejeição:

\- `avaliacao\_fora\_do\_intervalo`



\## 4. Deduplicação



A deduplicação é realizada utilizando uma janela do Apache Spark, agrupando os registros pela chave identificadora de cada conjunto.



As chaves utilizadas são:



| Conjunto | Chave de identificação |

|---|---|

| Eventos | `event\_id` |

| Produtos | `product\_id` |

| Avaliações | `review\_id` |



Quando existem registros com a mesma chave, uma ocorrência é mantida e as demais são rejeitadas.



Motivos de rejeição:

\- `duplicidade\_event\_id`

\- `duplicidade\_product\_id`

\- `duplicidade\_review\_id`



\## 5. Integridade referencial



Após as validações individuais, é verificada a existência dos produtos referenciados pelos eventos e pelas avaliações.



Somente são mantidos eventos e avaliações cujo `product\_id` exista na tabela de produtos válidos da camada Silver.



Os registros que fazem referência a produtos inexistentes são encaminhados para a quarentena.



Motivo de rejeição:

\- `produto\_inexistente`



\## 6. Quarentena



Os registros rejeitados são armazenados separadamente dos dados válidos.



A estrutura da quarentena contém:



| Campo | Descrição |

|---|---|

| `origem` | Conjunto de dados de origem (`events`, `products` ou `reviews`) |

| `registro` | Conteúdo original do registro serializado em JSON |

| `motivo\_rejeicao` | Motivo ou motivos que levaram à rejeição |



Quando um registro apresenta mais de uma inconsistência, os motivos são concatenados utilizando o caractere `|`.



A quarentena permite identificar os problemas encontrados durante o processamento sem misturar registros inválidos aos dados confiáveis da camada Silver.



\## 7. Formato de armazenamento



Os dados aprovados nas validações são armazenados no formato Parquet:



\- `silver/events/`

\- `silver/products/`

\- `silver/reviews/`



Os registros rejeitados são armazenados em:



\- `quarantine/`



A gravação utiliza o modo `overwrite`, substituindo os resultados anteriores em cada execução.



\## 8. Resultado esperado



Ao final do processamento, a camada Silver contém somente os registros que passaram pelas validações implementadas.



Os registros inválidos ficam separados na quarentena, permitindo rastreabilidade e análise das inconsistências.



Essas regras garantem uma base mais consistente para a geração das tabelas analíticas da camada Gold.
