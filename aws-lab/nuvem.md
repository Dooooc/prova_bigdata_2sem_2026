\# Infraestrutura em Nuvem — MercadoFacil



\## 1. Objetivo



Este documento descreve a infraestrutura em nuvem utilizada no projeto MercadoFacil, incluindo armazenamento no Amazon S3, processamento com AWS Glue, catálogo de dados, consultas com Amazon Athena, provisionamento com Terraform e estimativas de custos.



A região AWS utilizada foi `us-east-1` (US East - N. Virginia).



\## 2. Arquitetura



O pipeline utiliza as seguintes camadas:



| Camada | Serviço/tecnologia | Responsabilidade |

|---|---|---|

| Raw | Amazon S3 | Armazenar os arquivos originais |

| Silver | AWS Glue / Apache Spark / Parquet | Validar, tipar e limpar os dados |

| Quarentena | Amazon S3 / Parquet | Armazenar registros rejeitados |

| Gold | Amazon S3 / Parquet | Disponibilizar tabelas analíticas |

| Catálogo | AWS Glue Data Catalog | Registrar metadados das tabelas |

| Consulta | Amazon Athena | Executar consultas SQL |



Bucket utilizado:



`mercadofacil-6325238-bigdata-2026`



Estrutura lógica:



```text

s3://mercadofacil-6325238-bigdata-2026/

├── raw/

│   ├── events.jsonl

│   ├── events.parquet

│   ├── features.parquet

│   ├── products.json

│   ├── products.parquet

│   ├── reviews.jsonl

│   └── titles.txt

├── silver/

│   ├── events/

│   ├── products/

│   └── reviews/

├── quarantine/

├── gold/

│   ├── receita\_por\_categoria/

│   └── faturamento\_por\_produto/

├── scripts/

│   └── mercadofacil\_glue.py

├── temp/

└── athena-results/

```



\## 3. Infraestrutura com Terraform



Os arquivos Terraform estão localizados em `aws-lab/infra/`.



A infraestrutura utiliza:



\- AWS Provider: versão 5.31.0.

\- Bucket S3 privado.

\- Bloqueio das quatro configurações de acesso público.

\- Criptografia padrão SSE-S3 com AES256.

\- Banco de dados Glue Catalog: `mercadofacil`.

\- Glue Job: `mercadofacil-etl`.

\- Glue Crawler: `mercadofacil-gold-crawler`.



\### 3.1 Restrição do AWS Academy



Durante a implantação, as políticas SCP do AWS Academy Learner Lab impediram a utilização do recurso nativo `aws\_s3\_bucket` do provider Terraform.



Como alternativa, foi utilizado `terraform\_data` com provisionadores `local-exec`, executando comandos da AWS CLI para:



1\. Verificar se o bucket já existe.

2\. Criar o bucket caso necessário.

3\. Configurar o bloqueio de acesso público.

4\. Configurar a criptografia AES256.

5\. Esvaziar e remover o bucket durante a destruição da infraestrutura.



Essa solução permitiu manter o gerenciamento do ciclo de vida do bucket dentro do fluxo Terraform, respeitando as restrições do ambiente acadêmico.



\### 3.2 Variáveis



As variáveis são:



\- `bucket\_name`: nome do bucket S3.

\- `lab\_role\_arn`: ARN da role disponibilizada pelo AWS Academy.



Os valores reais ficam no arquivo `terraform.tfvars`, que não deve ser versionado.



O arquivo `terraform.tfvars.example` apresenta os campos necessários sem armazenar valores sensíveis.



\### 3.3 Implantação



A partir da raiz do projeto:



```powershell

cd aws-lab/infra



terraform init

terraform fmt -check

terraform validate

terraform plan

terraform apply

```



O comando `terraform apply` deve ser confirmado pelo usuário.



Para consultar os recursos:



```powershell

terraform state list

terraform output

```



\## 4. Configuração do AWS Glue



O Job criado possui as seguintes configurações:



| Propriedade | Configuração |

|---|---|

| Nome | `mercadofacil-etl` |

| Versão Glue | 4.0 |

| Tipo de Job | `glueetl` |

| Linguagem | Python |

| Worker | G.1X |

| Quantidade de workers | 2 |

| DPUs estimadas | 2 |

| Timeout | 20 minutos |

| Script | `scripts/mercadofacil\_glue.py` |

| Role | `LabRole` |



Os caminhos são recebidos como argumentos:



\- `RAW\_PATH`

\- `SILVER\_PATH`

\- `GOLD\_PATH`

\- `QUARANTINE\_PATH`



O script utiliza Apache Spark para ler os dados, validar registros, gerar as tabelas analíticas e gravar os resultados em Parquet.



\### 4.1 Upload dos dados e script



Na raiz do projeto:



```powershell

aws s3 cp aws-lab/data/local/ s3://mercadofacil-6325238-bigdata-2026/raw/ --recursive

```



```powershell

aws s3 cp aws-lab/job/mercadofacil\_glue.py s3://mercadofacil-6325238-bigdata-2026/scripts/mercadofacil\_glue.py

```



Para conferir os arquivos:



```powershell

aws s3 ls s3://mercadofacil-6325238-bigdata-2026/ --recursive

```



\### 4.2 Execução do Job



```powershell

aws glue start-job-run --job-name mercadofacil-etl

```



Para consultar o estado:



```powershell

aws glue get-job-runs --job-name mercadofacil-etl

```



A execução realizada em 06/12/2026 foi concluída com estado `SUCCEEDED`, sem mensagem de erro.



## 5. Execução da infraestrutura com Terraform

A infraestrutura do projeto é provisionada utilizando Terraform, com o provider AWS na versão 5.31.0 e região `us-east-1`.

### 5.1. Inicialização

Dentro da pasta `aws-lab/infra`, execute:

```powershell
terraform init
```

Esse comando inicializa o diretório de trabalho, instala o provider AWS e prepara o ambiente para execução do Terraform.

### 5.2. Formatação e validação

Verifique a formatação dos arquivos:

```powershell
terraform fmt -check
```

Valide a configuração:

```powershell
terraform validate
```

Os dois comandos devem terminar sem erros.

### 5.3. Planejamento da infraestrutura

Execute:

```powershell
terraform plan
```

O planejamento apresenta os recursos que serão criados, modificados ou removidos, permitindo revisar as alterações antes da aplicação.

### 5.4. Aplicação da infraestrutura

Execute:

```powershell
terraform apply
```

O comando solicita confirmação antes de aplicar as alterações. Após revisar o planejamento, confirme a execução digitando `yes`.

O `terraform apply` foi executado e confirmado pelo usuário em 06/12/2026, com conclusão bem-sucedida.

Resultado apresentado:

```text
Apply complete! Resources: 4 added, 0 changed, 0 destroyed.
```

Recursos criados:

- Bucket S3: `mercadofacil-6325238-bigdata-2026`.
- Glue Catalog Database: `mercadofacil`.
- Glue Job: `mercadofacil-etl`.
- Glue Crawler: `mercadofacil-gold-crawler`.

### 5.5. Consulta dos recursos e saídas

Para listar os recursos gerenciados pelo Terraform:

```powershell
terraform state list
```

Resultado:

```text
aws_glue_catalog_database.mercadofacil
aws_glue_crawler.mercadofacil
aws_glue_job.mercadofacil
terraform_data.s3_bucket
```

Para consultar as saídas configuradas:

```powershell
terraform output
```

As evidências dessas consultas estão armazenadas em:

- `aws-lab/evidencias/terraform_recursos.txt`
- `aws-lab/evidencias/terraform_outputs.txt`

### 5.6. Observação sobre o bucket S3

Devido às restrições SCP do AWS Academy Learner Lab, o recurso nativo `aws_s3_bucket` não pôde ser utilizado. Como alternativa, foi utilizado `terraform_data` com provisionadores `local-exec`, executando comandos AWS CLI para criação, configuração de acesso privado, criptografia e exclusão do bucket.

Essa alternativa permite que o bucket seja controlado pelo ciclo de vida do Terraform dentro das permissões disponíveis no ambiente acadêmico.



\## 6. Consultas com Amazon Athena



O Athena foi configurado para consultar o banco `mercadofacil`, utilizando o mecanismo Athena Engine 3.



Os resultados das consultas foram armazenados em:



`s3://mercadofacil-6325238-bigdata-2026/athena-results/`



\### 6.1 Receita por categoria



```sql

SELECT \*

FROM receita\_por\_categoria

LIMIT 10;

```



Resultado obtido:



| Categoria | Receita |

|---|---:|

| casa | 6846.10 |

| eletronicos | 4653.41 |

| esporte | 1661.63 |

| livros | 5703.36 |

| moda | 4475.27 |



Bytes lidos informados pelo Athena: 153 bytes.



\### 6.2 Faturamento por produto



```sql

SELECT \*

FROM faturamento\_por\_produto

ORDER BY faturamento DESC

LIMIT 10;

```



Os dez produtos com maior faturamento foram retornados corretamente.



O primeiro colocado foi o produto `2011`, com 9 vendas e faturamento de aproximadamente 3889.81.



Bytes lidos informados pelo Athena: 1115 bytes.



As evidências das duas consultas estão em:



\- `aws-lab/evidencias/athena\_receita\_categoria.txt`

\- `aws-lab/evidencias/athena\_faturamento.txt`



\## 7. Teste local com Docker



Antes da execução na AWS, o processamento foi testado localmente em Docker.



O ambiente utiliza:



\- Python 3.10.

\- Java 17.

\- Apache Spark 3.5.1.

\- Dependências fixadas em `requirements.txt`.



A imagem foi criada com:



```powershell

docker build -t mercadofacil-etl .

```



Execução com o volume reduzido:



```powershell

docker run --rm `

&#x20; -v "${PWD}/aws-lab/data/local:/app/aws-lab/data/local" `

&#x20; -v "${PWD}/aws-lab/data/resultado:/app/aws-lab/data/resultado" `

&#x20; --entrypoint python `

&#x20; mercadofacil-etl `

&#x20; aws-lab/job/mercadofacil\_glue.py `

&#x20; --input aws-lab/data/local `

&#x20; --output aws-lab/data/resultado

```



O teste realizado utilizou:



\- 1000 eventos.

\- 50 produtos.

\- 250 avaliações.



O processamento local foi concluído, gerando as camadas Silver, Gold e quarentena em Parquet.



Os resultados locais foram utilizados para validar a consistência das consultas executadas posteriormente no Athena.



\## 8. Dimensionamento teórico para grandes volumes



Para avaliar um cenário de crescimento, considera-se o seguinte volume hipotético:



| Conjunto | Volume considerado |

|---|---:|

| Eventos | 1 TB |

| Produtos | 1 TB |

| Avaliações | 1 TB |

| Features | 1 TB |

| \*\*Total de dados Raw\*\* | \*\*4 TB\*\* |



Esse cenário é uma projeção teórica, não um teste executado com 4 TB.



O processamento pode ser dimensionado aumentando a quantidade de workers e escolhendo tipos de worker adequados à memória e ao volume de dados.



O Job utilizado no projeto possui 2 workers G.1X, equivalentes a aproximadamente 2 DPUs.



Para estimar o custo de execução do Glue com esse dimensionamento:



`Custo = DPUs × horas de execução × preço por DPU-hora`



Utilizando o preço de referência de US$ 0,44 por DPU-hora em us-east-1:



| Duração hipotética | DPUs | Custo estimado |

|---|---:|---:|

| 1 hora | 2 | US$ 0,88 |

| 4 horas | 2 | US$ 3,52 |

| 8 horas | 2 | US$ 7,04 |



Esses valores são cenários matemáticos de custo, não previsões de duração para processar 4 TB. O tempo real depende de volume após compressão, complexidade das transformações, paralelismo, quantidade de arquivos e capacidade de leitura e escrita.



Para um ambiente de produção, seria necessário realizar testes de desempenho com amostras representativas e ajustar os workers com base nos resultados.



\## 9. Estimativa de custos



Os valores abaixo são referências de preços públicos consultados em 06/12/2026 para a região `us-east-1`, em dólares americanos, antes de impostos e eventuais créditos.



\### 9.1 AWS Glue



Referência: US$ 0,44 por DPU-hora.



O Job configurado utiliza 2 DPUs.



A execução observada durou aproximadamente 92 segundos.



Estimativa do custo computacional dessa execução:



`2 × (92 / 3600) × 0,44 ≈ US$ 0,0224`



O valor é uma estimativa baseada no tempo observado e na tarifa de referência. A cobrança real deve ser conferida no faturamento AWS.



\### 9.2 Amazon S3



Para fins de projeção, considera-se S3 Standard a US$ 0,023 por GB-mês na primeira faixa de armazenamento em us-east-1.



Considerando somente os 4 TB de dados Raw e usando 1 TB = 1024 GB:



`4096 × 0,023 = US$ 94,21 por mês`



Esse valor não inclui as cópias adicionais produzidas nas camadas Silver e Gold, quarentena, resultados do Athena, requisições ou transferência de dados.



O custo real dependerá da quantidade armazenada e do tempo de retenção.



\### 9.3 Amazon Athena



A referência de preço utilizada é US$ 5,00 por TB examinado em us-east-1.



O Athena possui cobrança mínima de 10 MB por consulta, com arredondamento para MB.



Embora as consultas do projeto tenham informado 153 bytes e 1115 bytes lidos, a cobrança teórica mínima para duas consultas será calculada considerando 10 MB por consulta:



`2 × 10 MB × US$ 5,00 / 1 TB`



O custo é muito pequeno nesse cenário. Em grandes volumes, o uso de Parquet, seleção apenas das colunas necessárias e filtros adequados reduz o volume examinado.



\### 9.4 Outros custos



Também podem existir custos relacionados a:



\- Requisições PUT, GET e LIST no S3.

\- Armazenamento dos resultados de consultas.

\- Logs e métricas do CloudWatch.

\- Execuções do Glue Crawler.

\- Transferência de dados para fora da região.

\- Armazenamento adicional de Silver, Gold e quarentena.



O Glue Data Catalog possui uma faixa gratuita para os primeiros objetos e acessos, conforme as condições da AWS.



\### 9.5 Frequência e retenção



Para uma operação de produção, uma estratégia inicial possível seria:



\- Executar o pipeline uma vez por dia.

\- Manter os dados Raw por 90 dias.

\- Manter Silver e Gold pelo período necessário às análises.

\- Aplicar políticas de ciclo de vida para dados históricos que não precisem permanecer em acesso frequente.



Essas frequências e prazos são propostas de dimensionamento, não configurações aplicadas no ambiente acadêmico.



## 10. Comparação de layout físico

O projeto utiliza arquivos Parquet, formato colunar que permite leitura seletiva de colunas e compressão. Para avaliar o impacto do particionamento, foi realizado um experimento com a tabela `receita_por_categoria`, utilizando os mesmos dados em dois layouts físicos.

### 10.1. Layouts utilizados

**Layout 1 — Sem particionamento**

Tabela: `receita_por_categoria`

Localização:

`s3://mercadofacil-6325238-bigdata-2026/gold/receita_por_categoria/`

O arquivo Parquet contém todas as categorias no mesmo conjunto de dados, sem divisão por diretórios.

**Layout 2 — Particionado por categoria**

Tabela: `receita_por_categoria_particionada`

Localização:

`s3://mercadofacil-6325238-bigdata-2026/gold/receita_por_categoria_particionada/`

Os dados foram organizados em diretórios Hive, utilizando a coluna `category` como chave de partição:

```text
gold/
└── receita_por_categoria_particionada/
    ├── category=casa/
    ├── category=eletronicos/
    ├── category=esporte/
    ├── category=livros/
    └── category=moda/
```

A tabela particionada foi registrada no Athena e suas partições foram reconhecidas com o comando `MSCK REPAIR TABLE`.

### 10.2. Consultas executadas

Foi utilizada a mesma consulta lógica nas duas tabelas, filtrando a categoria `casa`:

```sql
SELECT category, revenue
FROM receita_por_categoria
WHERE category = 'casa';
```

Na tabela particionada:

```sql
SELECT category, revenue
FROM receita_por_categoria_particionada
WHERE category = 'casa';
```

### 10.3. Resultados medidos no Athena

As duas consultas foram concluídas com sucesso em 06/12/2026.

| Métrica | Sem particionamento | Particionado |
|---|---:|---:|
| Status | SUCCEEDED | SUCCEEDED |
| Dados lidos | 153 bytes | 39 bytes |
| Tempo de execução | 465 ms | 578 ms |

Identificadores das execuções:

- Sem particionamento: `29f436c6-620a-4e91-83c7-80f51f05c1ce`
- Particionado: `ff68f1f7-c0b6-4fe9-85f5-9f9bf05dc6ae`

### 10.4. Validação dos resultados

As duas consultas retornaram o mesmo resultado:

| Categoria | Receita |
|---|---:|
| casa | 6846.0999999999985 |

O layout particionado reduziu os dados lidos de 153 para 39 bytes, representando uma redução aproximada de **74,5%**.

Entretanto, o tempo medido aumentou de 465 ms para 578 ms. Como o conjunto de dados utilizado é pequeno, o overhead de execução e outros fatores do serviço podem influenciar o tempo. Portanto, essa medição não permite concluir que o layout particionado será mais lento em grandes volumes.

### 10.5. Conclusão

O experimento demonstrou que o particionamento por categoria permitiu ao Athena ler menos dados ao consultar uma categoria específica, graças à eliminação das partições que não atendem ao filtro.

Em cenários com volumes maiores e consultas frequentes por categoria, esse recurso pode reduzir a quantidade de dados examinados e o custo das consultas. A escolha do particionamento deve considerar a distribuição dos dados, a frequência dos filtros e a quantidade de arquivos gerados.

**Evidência:** `aws-lab/evidencias/comparacao_layouts.txt`.


\## 11. Segurança e permissões



A infraestrutura utiliza a role `LabRole` fornecida pelo AWS Academy Learner Lab.



Não foram criadas novas roles ou políticas IAM, respeitando as limitações do ambiente.



Em um ambiente de produção, uma política de menor privilégio para o Glue deveria contemplar:



\- Leitura de objetos no prefixo `raw/`.

\- Escrita e leitura necessárias nos prefixos `silver/`, `gold/`, `quarantine/` e `temp/`.

\- Permissões necessárias para acessar o Glue Data Catalog.

\- Escrita de logs no CloudWatch.

\- Acesso ao script armazenado no S3.



O acesso aos objetos deve ser limitado aos prefixos do projeto, evitando permissões amplas sobre todos os buckets da conta.



O bucket foi configurado com bloqueio de acesso público e criptografia padrão SSE-S3.



## 12. Destruição da infraestrutura

Após concluir o processamento dos dados, executar o AWS Glue, validar as tabelas no Athena e salvar todas as evidências, a infraestrutura provisionada deve ser removida para evitar custos desnecessários no AWS Academy Learner Lab.

### 12.1. Comando de destruição

A partir da raiz do projeto, execute:

```powershell
cd aws-lab/infra

terraform destroy
```

O Terraform apresentará os recursos que serão removidos. Após revisar o planejamento, confirme a operação digitando `yes`.

### 12.2. Recursos removidos

A operação remove os seguintes recursos:

- Bucket S3 `mercadofacil-6325238-bigdata-2026`, incluindo todos os objetos armazenados.
- Glue Catalog Database `mercadofacil`.
- Glue Job `mercadofacil-etl`.
- Glue Crawler `mercadofacil-gold-crawler`.

O bucket é esvaziado e excluído pelo provisionador `local-exec` associado ao recurso `terraform_data.s3_bucket`, utilizando o comando AWS CLI `aws s3 rb --force`.

### 12.3. Validação da destruição

Após a conclusão, execute:

```powershell
terraform state list
```

A saída deve estar vazia, indicando que não existem recursos gerenciados no estado do Terraform.

O resultado esperado da operação é semelhante a:

```text
Destroy complete! Resources: 4 destroyed.
```

### 12.4. Evidências

Salvar o resultado da operação em:

`aws-lab/evidencias/terraform_destroy.txt`

Também é recomendável registrar a confirmação de que o bucket foi removido.

**Atenção:** o `terraform destroy` exclui permanentemente os objetos armazenados no bucket S3, incluindo dados Raw, Silver, Gold, quarentena, scripts e resultados do Athena. Todas as evidências necessárias devem ser salvas localmente antes da execução.


\## 13. Destruição da infraestrutura



Após finalizar os testes e salvar as evidências, a infraestrutura pode ser removida com:



```powershell

cd aws-lab/infra

terraform destroy

```



A operação deve ser confirmada pelo usuário.



O provisionador de destruição do bucket executa:



```powershell

aws s3 rb s3://mercadofacil-6325238-bigdata-2026 --force

```



Esse comando remove os objetos do bucket e depois exclui o bucket.



\*\*Atenção:\*\* a destruição elimina os arquivos Raw, Silver, Gold, scripts e resultados do Athena armazenados no bucket. As evidências e os documentos locais devem estar salvos antes dessa etapa.



\## 14. Referências de preços



Preços consultados em 06/12/2026:



\- AWS Glue Pricing: https://aws.amazon.com/glue/pricing/

\- Amazon S3 Pricing: https://aws.amazon.com/s3/pricing/

\- Amazon Athena Pricing: https://aws.amazon.com/athena/pricing/



Os preços podem mudar conforme região, faixa de uso, impostos, créditos e alterações na tabela pública da AWS. Para estimativas de produção, utilizar o AWS Pricing Calculator e validar os valores no faturamento da conta.


## Scripts auxiliares

A pasta `aws-lab/scripts/` contém scripts PowerShell para facilitar a reprodução das operações na AWS.

| Arquivo | Finalidade |
|---|---|
| `executar_glue.ps1` | Inicia o Glue Job `mercadofacil-etl` e acompanha sua execução até o estado final. |
| `consultar_athena.ps1` | Executa consultas SQL nas tabelas Gold `receita_por_categoria` e `faturamento_por_produto` e apresenta os resultados. |

O processamento principal permanece implementado em `aws-lab/job/mercadofacil_glue.py`. Esse arquivo é enviado separadamente para o caminho `scripts/` do bucket S3, conforme a configuração do Glue Job.

Os scripts auxiliares utilizam o AWS CLI e dependem de credenciais válidas do AWS Academy Learner Lab, além das permissões necessárias para os serviços consultados.
