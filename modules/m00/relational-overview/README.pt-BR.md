# Visão geral dos bancos relacionais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever tabelas, linhas, colunas e relacionamentos em nível introdutório

## Pré-requisitos

[Bancos de dados e SGBDs](../what-is-a-database/README.pt-BR.md).

## Conceitos

Um banco de dados relacional organiza os dados em tabelas. Cada tabela descreve um tipo de coisa, como produtos. Uma linha é um item, como um produto; uma coluna é um atributo, como o preço, e todos os valores de uma coluna têm o mesmo tipo.

Uma chave primária identifica cada linha de forma única. Uma chave estrangeira em uma tabela aponta para a chave primária de outra, criando um relacionamento: cada produto pertence a uma categoria, e uma categoria tem muitos produtos. O SGBD pode aplicar essas regras para que dados inválidos sejam rejeitados.

## Exemplos

Um esboço de duas tabelas relacionadas do dataset de estoque que você vai carregar depois:

```text
categories                 products
category_id | name         product_id | sku     | category_id
1           | Cables       1          | CAB-001 | 1
2           | Hand Tools   4          | TOL-001 | 2
```

O valor 1 em products.category_id aponta para a linha Cables em categories.

## Resultados esperados

Você consegue ler o esboço assim: o produto CAB-001 pertence à categoria Cables, e o produto TOL-001 pertence a Hand Tools. Nada é executado nesta aula.

## Erros comuns

Repetir o nome da categoria em cada produto em vez de referenciá-la pela chave, o que abre espaço para grafias inconsistentes. Supor que as linhas têm uma ordem natural: tabelas são conjuntos de linhas, e a ordem só existe quando a consulta a pede.

## Segurança

Esta aula apenas lê um esboço. Mais adiante, o próprio banco aplica as chaves para que erros sejam rejeitados em vez de gravados silenciosamente.

## Atividade guiada

Desenhe uma tabela chamada suppliers com três colunas à sua escolha e duas linhas fictícias. Marque a chave primária e descreva como products poderia referenciar um fornecedor.

## Resumo

Tabelas têm linhas e colunas; chaves primárias identificam linhas, e chaves estrangeiras relacionam tabelas entre si.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Bancos de dados e SGBDs](../what-is-a-database/README.pt-BR.md) · [Próxima: SQLite e PostgreSQL](../sqlite-and-postgresql/README.pt-BR.md)
