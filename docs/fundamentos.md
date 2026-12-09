\# Fundamentos de Big Data — HDFS



\## 1. O que é HDFS?



O HDFS (Hadoop Distributed File System) é um sistema de arquivos distribuído desenvolvido para armazenar grandes volumes de dados em vários computadores de um cluster.



Em vez de armazenar um arquivo inteiro em uma única máquina, o HDFS divide os arquivos em blocos e distribui esses blocos entre os nós do cluster.



Essa arquitetura permite trabalhar com grandes volumes de dados, oferece tolerância a falhas e facilita o processamento distribuído.



\## 2. Principais componentes



\- \*\*NameNode:\*\* gerencia os metadados do sistema de arquivos, como nomes, diretórios e localização dos blocos.

\- \*\*DataNode:\*\* armazena fisicamente os blocos de dados e atende às operações de leitura e escrita.

\- \*\*Replication Factor:\*\* determina quantas cópias de cada bloco devem existir no cluster.



\## 3. Tamanho dos blocos e replicação



Para este exemplo, serão considerados:



\- Tamanho de bloco: 128 MiB.

\- Fator de replicação: 3.

\- Cada bloco possui até 128 MiB de capacidade lógica.



O tamanho do bloco influencia a quantidade de blocos necessários para armazenar um arquivo. O fator de replicação determina quantas cópias serão armazenadas no cluster.



\## 4. Cálculo utilizando o arquivo da amostra



O arquivo `events.jsonl` possui 7.790 bytes.



Considerando blocos de 128 MiB:



128 MiB = 134.217.728 bytes.



Quantidade de blocos:



`ceil(7.790 / 134.217.728) = 1 bloco`



Com fator de replicação 3:



`1 × 3 = 3 cópias`



Armazenamento físico aproximado dos dados:



`7.790 × 3 = 23.370 bytes`



Embora cada bloco tenha capacidade de até 128 MiB, o último bloco pode armazenar menos dados. Portanto, não significa que os 128 MiB completos serão ocupados por cada cópia.



\## 5. Cálculo em escala de 1 TB



Para demonstrar o comportamento em maior escala, considera-se um arquivo de eventos com 1 TB decimal, equivalente a 1.000.000.000.000 bytes.



Tamanho do bloco:



`128 MiB = 134.217.728 bytes`



Quantidade de blocos:



`ceil(1.000.000.000.000 / 134.217.728) = 7.451 blocos`



Com fator de replicação 3:



`7.451 × 3 = 22.353 cópias de blocos`



Armazenamento físico aproximado dos dados:



`1 TB × 3 = 3 TB`



A capacidade total reservada considerando blocos completos e as três réplicas seria aproximadamente:



`7.451 × 128 MiB × 3 = 2,78 TiB`



A diferença ocorre porque o último bloco de cada arquivo pode ficar parcialmente preenchido.



\## 6. O que cada parâmetro garante?



\### Tamanho do bloco



O tamanho do bloco define como os arquivos são divididos para armazenamento distribuído. Blocos maiores reduzem a quantidade de metadados necessários para arquivos grandes e favorecem operações sequenciais.



\### Fator de replicação



O fator de replicação mantém cópias dos blocos em diferentes nós do cluster. Com fator 3, existem três cópias de cada bloco, permitindo que os dados continuem disponíveis caso um nó apresente falha.



Essa replicação aumenta a tolerância a falhas, mas também aumenta o espaço físico necessário para armazenamento.



\## 7. Aplicação no MercadoFacil



No projeto MercadoFacil, os eventos de navegação, adição ao carrinho e compra representam dados que podem crescer rapidamente.



Em um cenário de grande volume, o HDFS permite distribuir esses dados entre diferentes nós, enquanto o processamento distribuído possibilita executar operações sobre grandes conjuntos de registros.



A arquitetura demonstra conceitos importantes de Big Data, como armazenamento distribuído, divisão em blocos, replicação e tolerância a falhas.
