# Regras da Camada Silver

A camada Silver é responsável por limpar, padronizar e validar os dados recebidos da camada Bronze.

## Eventos
- Remover registros duplicados pelo event_id.
- Remover registros com campos obrigatórios ausentes.
- Manter somente eventos com preço positivo.
- Manter somente eventos associados a produtos existentes.

## Produtos
- Remover registros duplicados pelo product_id.
- Remover registros com campos obrigatórios ausentes.
- Manter somente produtos com preço positivo.

## Avaliações
- Remover registros duplicados pelo review_id.
- Remover registros com campos obrigatórios ausentes.
- Manter somente avaliações associadas a produtos existentes.
- Aceitar notas entre 1 e 5.

## Persistência
Os dados tratados são armazenados em arquivos Parquet na pasta data/silver.

## Testes de qualidade
Foram realizados testes com:
- Evento duplicado.
- Produto com preço negativo.
- Avaliação com nota fora do intervalo permitido.

Todos os registros inválidos foram removidos corretamente.
