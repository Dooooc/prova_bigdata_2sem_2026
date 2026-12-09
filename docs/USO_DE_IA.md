# Relatório de Uso de Inteligência Artificial — Prova Final de Big Data

## 1. Ferramenta utilizada

- **Ferramenta:** ChatGPT, da OpenAI.
- **Modelo:** GPT-6.
- **Outras ferramentas de IA:** Não foram utilizadas outras ferramentas de inteligência artificial no desenvolvimento do projeto.
- **Projeto:** MercadoFacil — Prova Final de Big Data.

## 2. Etapas em que a IA foi utilizada

### 2.1. Planejamento e organização do projeto

**Resumo da solicitação:** Ajuda para compreender os requisitos da prova, organizar as etapas de implementação e identificar os arquivos e entregáveis necessários.

**O que foi aproveitado:** Orientações para organizar a estrutura do projeto, separar as etapas do pipeline e planejar a validação dos resultados.

**O que foi descartado:** Sugestões que não correspondiam aos requisitos específicos do enunciado.

**Validação:** Conferência com o README e execução das etapas previstas na prova.

### 2.2. Desenvolvimento em Python e processamento de dados

**Resumo da solicitação:** Apoio na implementação e compreensão dos módulos Python, processamento dos dados e organização dos resultados.

**O que foi aproveitado:** Orientações sobre leitura, transformação, processamento e gravação dos dados.

**O que foi descartado:** Abordagens incompatíveis com a estrutura existente ou com os requisitos da prova.

**Validação:** Execução dos scripts e conferência dos arquivos gerados.

### 2.3. ETL com PySpark — Bronze, Silver e Gold

**Resumo da solicitação:** Apoio na implementação do processamento de dados, validações, tratamento de registros inválidos, quarentena e geração das tabelas analíticas.

**O que foi aproveitado:**
- Organização das etapas Bronze, Silver e Gold.
- Validação de campos obrigatórios.
- Tratamento de duplicidades e registros inválidos.
- Separação dos registros rejeitados em quarentena.
- Geração das tabelas de receita por categoria e faturamento por produto.

**O que foi descartado:** Soluções que não atendiam às regras de qualidade definidas para os dados.

**Validação:** Execução do processamento local em Docker, com 1.000 eventos, 50 produtos e 250 avaliações. Foram gerados os resultados Silver, Gold e quarentena em Parquet.

### 2.4. Docker e ambiente reproduzível

**Resumo da solicitação:** Ajuda para configurar o ambiente com Python, Java e Spark e executar o processamento de forma reproduzível.

**O que foi aproveitado:** Orientações para construção da imagem Docker, montagem de volumes e execução do script de ETL.

**O que foi descartado:** A tentativa de gravação Parquet diretamente no ambiente Windows apresentou problemas relacionados ao Hadoop e ao `winutils`; foi adotada a execução em Docker.

**Validação:** Construção da imagem e execução do ETL dentro do container, com geração dos arquivos Parquet.

### 2.5. Infraestrutura com Terraform e AWS

**Data:** 06/12/2026.

**Resumo da solicitação:** Apoio na configuração da infraestrutura da prova utilizando Terraform e AWS Academy Learner Lab.

**O que foi aproveitado:**
- Configuração do provider AWS na versão exigida.
- Criação do banco de dados do Glue.
- Configuração do Glue Job e do Crawler.
- Configuração do bucket S3 privado e com criptografia.
- Documentação das restrições de permissões do ambiente acadêmico.

**O que foi descartado:** A utilização direta do recurso `aws_s3_bucket` foi inviabilizada pelas restrições SCP do ambiente. Foi utilizada uma alternativa com `terraform_data` e AWS CLI, documentando a limitação.

**Validação:** `terraform fmt`, `terraform validate`, `terraform plan` e `terraform apply`. A aplicação terminou com quatro recursos adicionados, sem alterações ou destruições.

### 2.6. AWS Glue, Crawler e Athena

**Data:** 06/12/2026.

**Resumo da solicitação:** Orientações para enviar os dados ao S3, executar o processamento no Glue, catalogar as tabelas e consultar os resultados no Athena.

**O que foi aproveitado:** Orientações para execução do Job, inicialização do Crawler e consultas SQL sobre as tabelas Gold.

**O que foi descartado:** Consultas e procedimentos que não correspondiam à estrutura efetivamente criada no catálogo.

**Validação:**
- Glue Job finalizado com estado `SUCCEEDED`.
- Crawler finalizado com estado `SUCCEEDED`.
- Consultas Athena executadas com sucesso.
- Resultados do Athena conferidos com os resultados locais do Spark.

### 2.7. Comparação de layouts no Athena

**Data:** 06/12/2026.

**Resumo da solicitação:** Ajuda para comparar uma tabela não particionada com uma tabela particionada, utilizando consultas equivalentes.

**O que foi aproveitado:** Procedimento para criar a tabela particionada, reparar as partições e comparar bytes lidos e tempo de execução.

**Validação:** Ambas as consultas foram concluídas com sucesso. A consulta não particionada leu 153 bytes e a particionada leu 39 bytes, uma redução de aproximadamente 74,5% nos dados lidos. O tempo de execução foi maior na tabela particionada nesse experimento pequeno, mostrando a influência do overhead.

### 2.8. Documentação e preparação da entrega

**Resumo da solicitação:** Apoio na organização da documentação técnica, evidências, arquivos de configuração e etapas finais de entrega no GitHub.

**O que foi aproveitado:** Orientações para documentar regras Silver, arquitetura, custos, execução, resultados e evidências.

**O que foi descartado:** Sugestões que não correspondiam às exigências do README ou que poderiam incluir arquivos sensíveis no repositório.

**Validação:** Conferência dos arquivos, execução dos comandos e verificação do Git. O relatório de uso de IA e a entrega final ainda precisam ser concluídos.

## 3. Como as respostas foram validadas

As orientações fornecidas pela IA não foram consideradas automaticamente corretas. Foram verificadas por meio de:

- Execução dos scripts Python e PySpark.
- Execução do pipeline dentro do Docker.
- Conferência dos arquivos Parquet gerados.
- Testes e validações locais.
- Comandos `terraform fmt`, `validate`, `plan` e `apply`.
- Consulta dos estados de execução do Glue e do Crawler.
- Execução de consultas no Athena.
- Comparação dos resultados locais com os resultados na AWS.
- Conferência das exigências do README da prova.

## 4. Reflexão sobre o uso da IA

A inteligência artificial ajudou principalmente a organizar o desenvolvimento, esclarecer erros encontrados e orientar a implementação de etapas que envolviam tecnologias diferentes, como Python, PySpark, Docker, Terraform e serviços da AWS.

Entretanto, as respostas nem sempre estavam adequadas ao ambiente ou às restrições existentes. Um exemplo foi a dificuldade de gravação Parquet no Windows, que exigiu a adoção do Docker. Também foi necessário adaptar a criação do bucket S3 devido às restrições do AWS Academy.

O principal aprendizado foi que a IA pode auxiliar no desenvolvimento e na resolução de problemas, mas suas respostas precisam ser compreendidas, testadas e conferidas. A validação prática foi essencial para garantir que o projeto funcionasse.