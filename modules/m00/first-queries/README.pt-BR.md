# Suas primeiras consultas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar, ler e repetir com segurança comandos SELECT simples no dataset

## Pré-requisitos

[O dataset de prática de estoque](../inventory-dataset/README.pt-BR.md), carregado em um banco de prática.

## Conceitos

SELECT lê dados sem alterá-los, por isso é seguro repeti-lo. FROM indica a tabela, WHERE mantém só as linhas que atendem à condição, ORDER BY define a ordem do resultado e LIMIT limita a quantidade de linhas. Sem ORDER BY, o motor pode devolver as linhas em qualquer ordem.

Valores de texto usam aspas simples, como 'Cables'. Aspas duplas são para identificadores, como nomes de colunas. Palavras-chave não diferenciam maiúsculas de minúsculas, mas escrevê-las em maiúsculas deixa as consultas mais legíveis.

## Exemplos

Três consultas somente leitura no dataset:

```sql
SELECT sku, name, unit_price_cents FROM products ORDER BY sku LIMIT 3;
SELECT COUNT(*) AS active_products FROM products WHERE active = 1;
SELECT name FROM categories ORDER BY name;
```

## Resultados esperados

A primeira consulta devolve CAB-001 (USB-C cable 1 m, 1290), CAB-002 (USB-C cable 2 m, 1690) e CAB-003 (HDMI cable 2 m, 2190). A segunda devolve 11. A terceira devolve Cables, Hand Tools, Office Supplies e Storage, nessa ordem. Executá-las de novo dá os mesmos resultados, porque SELECT não altera dados.

## Erros comuns

Usar aspas duplas para texto: o PostgreSQL acusa uma coluna inexistente, e o SQLite pode tratá-la silenciosamente como texto. Esperar uma ordem estável sem ORDER BY. Errar o nome de uma tabela, o que gera um erro de tabela ou relação inexistente.

## Segurança

SELECT é somente leitura, então você pode repetir essas consultas à vontade. Comandos que alteram dados vêm depois, sempre no banco de prática e dentro de transações.

## Atividade guiada

Escreva uma consulta que liste o sku e o nome dos produtos inativos, e outra que liste os cinco produtos mais baratos ordenados por preço. Confira se as duas dão os mesmos resultados no SQLite e, se tiver instalado, no PostgreSQL.

## Resumo

SELECT, FROM, WHERE, ORDER BY e LIMIT leem dados com segurança; só o ORDER BY garante a ordem do resultado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O dataset de prática de estoque](../inventory-dataset/README.pt-BR.md)
