# Common table expressions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Estruturar consultas em várias etapas com WITH

## Pré-requisitos

[Tabelas derivadas](../derived-tables/README.pt-BR.md).

## Conceitos

Uma common table expression, ou CTE, dá nome a uma subquery com WITH antes da consulta principal. Cada CTE é um passo com nome legível; CTEs posteriores e a consulta principal podem se referir a ela, e um único comando pode definir várias, separadas por vírgulas. Uma CTE pode ser referenciada mais de uma vez, o que uma tabela derivada não permite.

Uma CTE existe só durante o comando que a define. Os dois motores podem calcular uma CTE uma vez ou incorporá-la à consulta principal; o resultado é o mesmo, e o PostgreSQL oferece MATERIALIZED e NOT MATERIALIZED para controlar a escolha quando o desempenho exige.

## Exemplos

Gasto por cliente a partir de uma CTE de totais, dois passos para um relatório de estoque baixo e a mesma CTE usada duas vezes:

```sql
WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) SELECT o.customer_id, SUM(t.total_cents) AS spent_cents FROM orders AS o JOIN order_totals AS t ON t.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id ORDER BY spent_cents DESC;
WITH stock AS (SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id), ordered AS (SELECT product_id, SUM(quantity) AS units FROM order_items GROUP BY product_id) SELECT p.sku, s.on_hand, COALESCE(d.units, 0) AS units_ordered FROM products AS p JOIN stock AS s ON s.product_id = p.product_id LEFT JOIN ordered AS d ON d.product_id = p.product_id WHERE s.on_hand < 20 ORDER BY p.sku;
WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) SELECT order_id, total_cents FROM order_totals WHERE total_cents = (SELECT MAX(total_cents) FROM order_totals);
```

## Resultados esperados

O cliente 2 gastou 13900 centavos, o cliente 1 8140 e o cliente 4 6860, sem o pedido cancelado. O relatório de estoque baixo lista CAB-003 com 19 unidades em estoque e 1 pedida, STO-001 com 11 e 4, TOL-001 com 14 e 1, e TOL-003 com 8 e 0. O maior pedido é o 2, com 8470 centavos.

## Erros comuns

Escrever uma CTE enorme em vez de passos pequenos com nome. Esperar que uma CTE continue existindo depois do comando. Repetir um filtro em todos os passos em vez de aplicá-lo uma vez no passo certo.

## Segurança

Aqui as CTEs apenas leem dados. No PostgreSQL uma CTE também pode conter INSERT, UPDATE ou DELETE; o módulo de modificação de dados trata dos comandos que alteram dados.

## Atividade guiada

Reescreva como CTE a consulta com tabela derivada dos pedidos acima de 6000 centavos. Depois adicione uma segunda CTE com o número de linhas por pedido e junte as duas na consulta principal.

## Resumo

WITH dá nome a passos de consulta que os passos seguintes podem reutilizar; CTEs deixam consultas de vários passos legíveis e duram apenas um comando.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tabelas derivadas](../derived-tables/README.pt-BR.md) · [Próxima: CTEs recursivas](../recursive-ctes/README.pt-BR.md)
