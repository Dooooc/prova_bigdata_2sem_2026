\# Registro Técnico de Uso de IA — Projeto MercadoFacil



\*\*Ferramenta utilizada:\*\* ChatGPT

\*\*Projeto:\*\* Prova Final de Big Data — MercadoFacil

\*\*Finalidade:\*\* Registrar as principais dúvidas técnicas, orientações recebidas e soluções aplicadas durante o desenvolvimento.



> \*\*Nota sobre a elaboração:\*\* Este documento é uma reconstrução temática das interações técnicas realizadas durante o projeto. As perguntas foram organizadas para representar as dúvidas e os problemas trabalhados, não sendo transcrições literais das mensagens originais.



\---



\## 1. Organização do projeto e ambiente Python



\### Pergunta 1 — Como organizar os arquivos do projeto?



\*\*Resposta do ChatGPT:\*\*



Foi recomendado separar o projeto por responsabilidades, mantendo os módulos dentro de `src/`, os testes dentro de `tests/`, os dados dentro de `data/` e a documentação dentro de `docs/`.



Essa organização facilita a manutenção, a execução independente das etapas e a compreensão do pipeline.



\*\*Aplicação no projeto:\*\*



Foram organizados módulos para API, Bronze, Silver, Gold, Machine Learning, NLP, NoSQL, SQL, RDD, Stream, visualização e pipeline.



\### Pergunta 2 — Como garantir que o ambiente Python utilize as versões corretas?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a utilização de um ambiente virtual e de versões fixadas no `requirements.txt`, evitando diferenças entre ambientes e problemas de compatibilidade.



\*\*Aplicação no projeto:\*\*



Foi criado um ambiente virtual com Python 3.10.11 e utilizadas dependências especificadas no arquivo `requirements.txt`.



\---



\## 2. Processamento de dados e pipeline



\### Pergunta 3 — Qual é a diferença entre Bronze, Silver e Gold?



\*\*Resposta do ChatGPT:\*\*



As camadas representam diferentes etapas de processamento:



\- \*\*Bronze:\*\* recebe e mantém os dados originais.

\- \*\*Silver:\*\* realiza limpeza, padronização, validação e tratamento de registros.

\- \*\*Gold:\*\* disponibiliza dados organizados para análises e indicadores de negócio.



\*\*Aplicação no projeto:\*\*



O MercadoFacil foi estruturado para processar os dados desde a entrada original até a geração de tabelas analíticas.



\### Pergunta 4 — Por que utilizar Parquet no processamento?



\*\*Resposta do ChatGPT:\*\*



O Parquet é um formato colunar que permite armazenar dados de maneira eficiente para consultas analíticas. Ele também oferece compressão e evita a necessidade de ler todas as colunas quando apenas algumas são necessárias.



\*\*Aplicação no projeto:\*\*



As saídas das etapas Silver e Gold foram gravadas em Parquet.



\### Pergunta 5 — Como tratar registros inválidos?



\*\*Resposta do ChatGPT:\*\*



Foi orientado que os registros fossem submetidos a regras de validação, separando os dados aceitos daqueles que não atendem aos requisitos.



Os registros rejeitados devem ser encaminhados para uma área de quarentena, acompanhados de uma justificativa.



\*\*Aplicação no projeto:\*\*



Foram implementadas validações de campos obrigatórios, tipos de dados, duplicidade, domínio de `event\_type`, preços inválidos e integridade referencial.



\### Pergunta 6 — Como identificar registros duplicados?



\*\*Resposta do ChatGPT:\*\*



Foi utilizada a identificação por chave de negócio, com apoio de funções de janela do Spark, para identificar ocorrências repetidas.



\*\*Aplicação no projeto:\*\*



A validação de duplicidade foi realizada com base no campo `event\_id`, mantendo uma ocorrência e encaminhando as demais para quarentena.



\### Pergunta 7 — Como garantir que um evento faça referência a um produto existente?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a utilização de uma verificação de integridade referencial entre os eventos e o cadastro de produtos.



Registros que não encontram correspondência no cadastro devem ser rejeitados.



\*\*Aplicação no projeto:\*\*



O processamento utilizou operações de junção no Spark para separar registros válidos e referências inexistentes.



\---



\## 3. Spark, Docker e execução local



\### Pergunta 8 — Por que o processamento funciona, mas a gravação Parquet apresenta erro no Windows?



\*\*Resposta do ChatGPT:\*\*



Foi identificado um problema de compatibilidade relacionado ao Hadoop e à ausência de configuração do `winutils.exe` no ambiente Windows.



Como alternativa, foi recomendada a execução do processamento em um ambiente Linux por meio do Docker.



\*\*Aplicação no projeto:\*\*



Foi criado um Dockerfile com Python 3.10, Java 17 e as dependências necessárias para executar o Spark.



\### Pergunta 9 — Como executar o processamento dentro do Docker e acessar os arquivos do computador?



\*\*Resposta do ChatGPT:\*\*



Foi explicado o uso de volumes do Docker, permitindo compartilhar diretórios entre o computador e o contêiner.



\*\*Comando utilizado:\*\*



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



\*\*Aplicação no projeto:\*\*



O processamento foi executado com sucesso no Docker, utilizando o conjunto de dados de teste.



\### Pergunta 10 — Como verificar se o processamento gerou os resultados corretamente?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a conferência das pastas de saída, dos arquivos Parquet e dos resultados das tabelas geradas.



\*\*Resultado observado:\*\*



\- 1.000 eventos processados.

\- 50 produtos.

\- 250 avaliações.

\- 1.000 eventos válidos na execução de teste.

\- 0 registros rejeitados nessa amostra.

\- Tabelas Gold de receita por categoria e faturamento por produto geradas.



\---



\## 4. Terraform e infraestrutura AWS



\### Pergunta 11 — Qual é a função do Terraform no projeto?



\*\*Resposta do ChatGPT:\*\*



O Terraform permite descrever e gerenciar recursos de infraestrutura por meio de arquivos de configuração, tornando a criação e a manutenção dos recursos mais organizadas e reproduzíveis.



\*\*Aplicação no projeto:\*\*



Foram criados arquivos para configurar o provedor AWS, variáveis, recursos e saídas.



\### Pergunta 12 — Como verificar se a configuração Terraform está correta?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a execução dos comandos de formatação, validação e planejamento antes da aplicação da infraestrutura.



\*\*Comandos utilizados:\*\*



```powershell

terraform fmt -check

terraform validate

terraform plan

```



\*\*Resultado observado:\*\*



A formatação, a validação e o planejamento foram concluídos com sucesso.



\### Pergunta 13 — Por que houve problema ao criar o bucket S3 pelo Terraform?



\*\*Resposta do ChatGPT:\*\*



Foi identificada uma restrição de permissões do ambiente AWS Academy, que impedia a utilização direta do recurso nativo `aws\_s3\_bucket`.



Foi discutida uma alternativa utilizando `terraform\_data` e comandos da AWS CLI para criar, configurar e excluir o bucket.



\*\*Aplicação no projeto:\*\*



A alternativa foi implementada e documentada em `aws-lab/nuvem.md`.



\### Pergunta 14 — Como evitar o envio de credenciais e arquivos sensíveis ao GitHub?



\*\*Resposta do ChatGPT:\*\*



Foi recomendado utilizar arquivos de variáveis locais e regras no `.gitignore`, evitando versionar credenciais, arquivos `.tfvars` reais, estados do Terraform e chaves privadas.



\*\*Aplicação no projeto:\*\*



Os arquivos sensíveis foram incluídos nas regras de exclusão, mantendo o arquivo de exemplo `terraform.tfvars.example`.



\### Pergunta 15 — Como verificar se a infraestrutura foi criada?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a conferência do estado do Terraform e das saídas dos recursos criados.



\*\*Comandos utilizados:\*\*



```powershell

terraform state list

terraform output

```



\*\*Resultado observado:\*\*



O Terraform informou a criação de quatro recursos:



\- `aws\_glue\_catalog\_database.mercadofacil`

\- `aws\_glue\_crawler.mercadofacil`

\- `aws\_glue\_job.mercadofacil`

\- `terraform\_data.s3\_bucket`



A aplicação terminou com:



```text

Apply complete! Resources: 4 added, 0 changed, 0 destroyed.

```



\---



\## 5. AWS Glue, S3 e Athena



\### Pergunta 16 — Como enviar os dados originais para o S3?



\*\*Resposta do ChatGPT:\*\*



Foi orientado o envio dos arquivos originais para o caminho `raw/`, preservando os dados de entrada.



\*\*Comando utilizado:\*\*



```powershell

aws s3 cp aws-lab/data/local/ s3://mercadofacil-6325238-bigdata-2026/raw/ --recursive

```



\*\*Aplicação no projeto:\*\*



Os arquivos de eventos, produtos, avaliações, features e títulos foram enviados para o bucket.



\### Pergunta 17 — Como executar o processamento no AWS Glue?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a configuração de um Glue Job com o script de processamento armazenado no S3 e os caminhos de entrada e saída definidos.



\*\*Comando utilizado:\*\*



```powershell

aws glue start-job-run --job-name mercadofacil-etl

```



\*\*Resultado observado:\*\*



A execução do Job foi concluída com estado `SUCCEEDED`.



\### Pergunta 18 — Qual é a função do Glue Crawler?



\*\*Resposta do ChatGPT:\*\*



O Crawler identifica a estrutura dos dados armazenados e registra ou atualiza as tabelas no Glue Data Catalog, facilitando o acesso por ferramentas de consulta.



\*\*Aplicação no projeto:\*\*



O Crawler foi configurado para analisar os dados da camada Gold.



\*\*Resultado observado:\*\*



A última execução do Crawler foi concluída com estado `SUCCEEDED`.



\### Pergunta 19 — Como consultar os resultados com Athena?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a utilização de SQL para consultar as tabelas catalogadas no Glue Data Catalog.



\*\*Consultas utilizadas:\*\*



```sql

SELECT \*

FROM receita\_por\_categoria

LIMIT 10;

```



```sql

SELECT \*

FROM faturamento\_por\_produto

ORDER BY faturamento DESC

LIMIT 10;

```



\*\*Resultado observado:\*\*



As duas consultas foram concluídas com sucesso no Athena.



Os resultados foram comparados com os resultados obtidos localmente no Spark.



\---



\## 6. Comparação de layouts no Athena



\### Pergunta 20 — Como comparar uma tabela particionada com uma tabela não particionada?



\*\*Resposta do ChatGPT:\*\*



Foi explicado que a comparação deveria utilizar consultas equivalentes, aplicando o mesmo filtro e observando métricas como bytes lidos e tempo de execução.



\*\*Aplicação no projeto:\*\*



Foi comparada a tabela `receita\_por\_categoria` com a tabela `receita\_por\_categoria\_particionada`.



\*\*Resultados observados:\*\*



| Métrica | Não particionada | Particionada |

|---|---:|---:|

| Status | SUCCEEDED | SUCCEEDED |

| Dados lidos | 153 bytes | 39 bytes |

| Tempo do mecanismo | 465 ms | 578 ms |



A tabela particionada apresentou redução de aproximadamente 74,5% nos dados lidos.



Foi observado que, devido ao pequeno volume de dados utilizado, o tempo de execução não necessariamente diminuiu.



\---



\## 7. Documentação e entrega



\### Pergunta 21 — Como documentar as regras da camada Silver?



\*\*Resposta do ChatGPT:\*\*



Foi recomendado registrar os campos obrigatórios, as regras de validação, os critérios de rejeição, o tratamento de duplicidades e os caminhos de saída dos dados.



\*\*Aplicação no projeto:\*\*



Foi elaborado o documento `aws-lab/REGRAS\_SILVER.md`, descrevendo as regras implementadas no processamento.



\### Pergunta 22 — Como registrar as evidências da execução na AWS?



\*\*Resposta do ChatGPT:\*\*



Foi orientado o registro dos resultados de identidade da conta, recursos Terraform, execução do Glue, execução do Crawler, consultas Athena e listagem dos arquivos no S3.



\*\*Aplicação no projeto:\*\*



Foram organizados arquivos de evidências textuais em `aws-lab/evidencias/`.



\### Pergunta 23 — Como organizar as alterações finais no Git?



\*\*Resposta do ChatGPT:\*\*



Foi orientada a conferência dos arquivos modificados, a exclusão de arquivos desnecessários do controle de versão, a verificação de espaços em branco e a organização dos commits.



\*\*Comando de verificação utilizado:\*\*



```powershell

git diff --cached --check

```



Também foi discutida a necessidade de separar o commit do projeto da entrega final individual, respeitando a orientação do README da prova.



\---



\## 8. Considerações finais



O ChatGPT foi utilizado como ferramenta de apoio técnico durante diferentes etapas do projeto MercadoFacil.



As orientações auxiliaram na compreensão dos conceitos, na resolução de problemas de execução, na configuração da infraestrutura e na documentação das atividades.



As soluções foram aplicadas e verificadas por meio de execuções locais, Docker, Terraform, AWS Glue e Athena.
