# Decisões técnicas

> Template. Apague as instruções em itálico e preencha tudo com as **suas**
> escolhas. Cada estágio e cada parte da nuvem precisa de uma entrada.
> Argumentos genéricos ("é a mais usada", "é mais fácil") não pontuam.
> Use fatos dos dados da MercadoFacil: tamanho, formato, cardinalidade,
> distribuição, custo, tempo medido.

## Como preencher uma entrada

| Campo | O que escrever |
|---|---|
| **Problema** |O problema encontrado foi a alta demanda de dados e a falta de organização deles, dificultando o processamento e a análise das informações. |

| **Escolha** |Foi escolhido utilizar os serviços da AWS, como S3 para armazenar os dados no formato Parquet, Glue para catalogar e organizar as informações e Athena para realizar consultas SQL. Dessa forma, foi criado um pipeline em que os dados são armazenados, catalogados e posteriormente consultados para gerar análises.|

| **Alternativas consideradas** |Uma alternativa seria utilizar Python com Pandas e arquivos CSV para armazenar e processar os dados localmente. Essa opção seria mais simples e adequada para pequenos volumes de dados, porém poderia apresentar limitações de memória e desempenho conforme a quantidade de informações aumentasse. |

| **Por que a escolha** |
A escolha foi feita porque a AWS permite trabalhar com grandes volumes de dados. O Parquet melhora a eficiência das consultas por organizar os dados em colunas, permitindo ler apenas as informações necessárias. O Glue facilita a catalogação e o Athena permite realizar consultas SQL para analisar os dados de vendas.

| **Limitações e riscos** |A solução pode apresentar custos elevados dependendo do volume de dados armazenados e da quantidade de consultas realizadas. Além disso, exige conhecimento técnico para configuração e manutenção dos serviços e pode gerar dependência da infraestrutura da AWS.|

| **O que mudaria em outro cenário** | Se a MercadoFacil trabalhasse com um volume pequeno de dados, como 300 vendas por mês, eu optaria por Python com Pandas, pois seria uma solução mais simples, econômica e suficiente para processar essas informações, evitando custos e complexidade desnecessários com serviços da AWS. |

### Exemplo de forma (domínio fictício, não faz parte da prova)

> **Problema:** deduplicar 2 milhões de cadastros de clientes de uma rede de
> farmácias que chegam em CSV diário.
> **Escolha:** chave composta de CPF normalizado e data de nascimento, mantendo o registro mais recente.
> **Alternativas consideradas:** comparação aproximada de nomes.
> **Por que a escolha:** 98% dos registros têm CPF válido (medido em 50 mil
> linhas), a chave exata é determinística e roda em uma passada. A comparação aproximada custaria
> comparações quadráticas sem ganho para esses 98%.
> **Limitações e riscos:** os 2% sem CPF não são deduplicados; CPF digitado errado gera duplicata.
> **O que mudaria:** se a proporção sem CPF passasse de 10%, eu avaliaria combinar com comparação aproximada.

---

## wordcount
- **Problema:**
- **Escolha:**
- **Alternativas consideradas:**
- **Por que a escolha:**
- **Limitações e riscos:**
- **O que mudaria em outro cenário:**

## stream
(mesmos campos)

## NoSQL
(mesmos campos)

## RDD
(mesmos campos)

## SQL
(mesmos campos)

## ML
(mesmos campos)

## NLP
(mesmos campos)

## DW
(mesmos campos)

## visualização
(mesmos campos)

## pipeline integrado
(mesmos campos)

## api
(mesmos campos)

## Nuvem (AWS)
Uma entrada para cada decisão abaixo, com os mesmos campos:
- Alternativa ao recurso bloqueado para criar o bucket
- Definição e propósito de cada camada (`raw`, `silver`, `gold`)
- Regras de validação da silver e tratamento dos rejeitados
- Escolha das tabelas gold
- Tipo e número de workers do job
- Organização física dos dados comparada no Athena
