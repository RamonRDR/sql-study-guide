# UNION, INTERSECT e EXCEPT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar conjuntos de resultados e distinguir UNION de UNION ALL

## Pré-requisitos

[DISTINCT e duplicatas](../../m02/distinct/README.pt-BR.md).

## Conceitos

Operações de conjunto combinam verticalmente os resultados de duas consultas. UNION devolve as linhas das duas e remove duplicatas; UNION ALL as mantém e é mais barato porque não compara linhas. INTERSECT devolve as linhas presentes nos dois resultados e EXCEPT devolve as linhas do primeiro que não estão no segundo; os dois removem duplicatas.

As duas consultas precisam devolver o mesmo número de colunas com tipos compatíveis; os nomes das colunas vêm da primeira consulta. ORDER BY aparece uma vez, no final, e ordena o resultado combinado. O PostgreSQL também suporta INTERSECT ALL e EXCEPT ALL, que mantêm duplicatas; o SQLite não suporta e informa um erro de sintaxe.

## Exemplos

Clientes com pedidos enviados ou pendentes em quatro combinações, uma variante só do PostgreSQL e duas tabelas diferentes em uma lista:

```sql
SELECT customer_id FROM orders WHERE status = 'shipped' UNION SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' UNION ALL SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' EXCEPT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT ALL SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT sku AS code FROM products WHERE category_id = 4 UNION ALL SELECT code FROM warehouses ORDER BY code;
```

## Resultados esperados

UNION devolve os clientes 1, 2 e 4. UNION ALL devolve 1, 1, 2, 2 e 4. INTERSECT devolve 1 e 2, os clientes com um pedido enviado e um pendente. EXCEPT devolve 4, que tem pedido enviado mas nenhum pendente. INTERSECT ALL devolve 1 e 2 no PostgreSQL e falha no SQLite com near ALL: syntax error. A última consulta devolve STO-001, STO-002, STO-003, WH-N e WH-S na coluna code.

## Erros comuns

Usar UNION quando as duplicatas importam, ou UNION ALL quando não importam e precisam ser removidas. Colocar ORDER BY na primeira consulta em vez do final. Combinar colunas de significados diferentes só porque os tipos combinam.

## Segurança

Operações de conjunto apenas leem dados. Identifique a origem de cada parte com uma coluna constante quando uma lista combinada mistura tipos diferentes de linhas.

## Atividade guiada

Devolva os valores de product_id que aparecem tanto em order_items quanto em movimentações de venda, e depois os que aparecem em order_items mas não têm movimentação de venda. Explique cada resultado usando o dataset.

## Resumo

UNION, INTERSECT e EXCEPT combinam resultados de consultas e removem duplicatas; UNION ALL as mantém, e ORDER BY ordena o resultado combinado uma vez.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Semi-joins e anti-joins](../semi-anti-joins/README.pt-BR.md) · [Próxima: Joins com agregação](../joins-with-aggregation/README.pt-BR.md)
