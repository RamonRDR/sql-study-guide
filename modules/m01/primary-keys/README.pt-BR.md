# Chaves primárias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher chaves primárias naturais ou substitutas e explicar unicidade e identidade

## Pré-requisitos

[Tabelas, linhas e colunas](../tables-rows-columns/README.pt-BR.md).

## Conceitos

Uma chave primária é uma coluna, ou conjunto de colunas, cujos valores identificam cada linha de forma única e nunca são NULL. O SGBD rejeita uma segunda linha com a mesma chave. Uma chave natural vem do domínio, como o SKU de um produto; uma chave substituta é um número artificial sem significado de negócio, como product_id.

Chaves substitutas ficam estáveis quando os dados de negócio mudam e deixam as referências curtas; chaves naturais carregam significado e evitam duplicatas reais. Um desenho comum usa chave primária substituta mais uma restrição UNIQUE na chave natural, que é o que products faz com product_id e sku. Uma chave também pode combinar colunas: order_items usa order_id e product_id juntos.

## Exemplos

Busque um produto pela chave natural, que é única:

```sql
SELECT sku, name FROM products WHERE sku = 'OFF-003';
```

Depois tente inserir uma categoria cuja chave primária já existe:

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicates');
```

## Resultados esperados

A busca devolve OFF-003, A4 paper ream. A inserção falha: o SQLite informa UNIQUE constraint failed: categories.category_id, e o PostgreSQL informa duplicate key value violates unique constraint. Nenhuma linha é adicionada.

## Erros comuns

Escolher uma chave natural que pode mudar ou se repetir, como o nome de uma pessoa. Confiar só no código da aplicação para evitar duplicatas em vez de uma restrição. Esquecer que uma chave composta é única apenas como combinação.

## Segurança

A inserção que falha não altera nada, mas execute-a apenas no banco de prática. Se uma inserção funcionar por engano, recarregue o dataset para voltar a um estado limpo.

## Atividade guiada

Decida a chave primária de warehouses e justifique a escolha entre warehouse_id e code. Depois tente inserir um armazém com um code já existente e anote a mensagem de erro do seu motor.

## Resumo

Uma chave primária identifica cada linha de forma única; combine uma chave substituta estável com chaves naturais UNIQUE quando as duas importarem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tabelas, linhas e colunas](../tables-rows-columns/README.pt-BR.md) · [Próxima: Chaves estrangeiras e relacionamentos](../foreign-keys/README.pt-BR.md)
