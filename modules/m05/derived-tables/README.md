# Derived tables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Query subqueries placed in FROM

## Prerequisites

[Scalar subqueries](../scalar-subqueries/README.md).

## Concepts

A derived table is a subquery in FROM. Its result behaves like a temporary table for the rest of the query: you can filter it, join it and aggregate it again. That is how a query applies two levels of aggregation, such as the average of order totals, or filters on a computed column without HAVING.

Give every derived table an alias; PostgreSQL before version 16 requires it, and the alias is how the outer query refers to its columns. Name its computed columns, too. Aggregating in a derived table before joining is also the standard fix for the double counting shown in the joins with aggregation lesson.

## Examples

Large orders from a table of totals, the average order total, and a pre-aggregated join:

```sql
SELECT t.order_id, t.total_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t WHERE t.total_cents > 6000 ORDER BY t.order_id;
SELECT AVG(t.total_cents) AS avg_order_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t;
SELECT c.name, t.orders FROM customers AS c JOIN (SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id) AS t ON t.customer_id = c.customer_id WHERE t.orders > 1 ORDER BY c.name;
```

## Expected results

Orders 2, 4 and 5 have totals above 6000 cents: 8470, 7960 and 6860. The average order total is 6143.333333333333 in SQLite and 6143.3333333333333333 in PostgreSQL. Ana Example and Bruno Sample have more than one order, 2 each.

## Common errors

Leaving out the alias. Referring to an inner column by a name that the derived table did not expose. Nesting derived tables several levels deep when a CTE would read more clearly.

## Safety

These queries only read data. A derived table is recomputed in each query that uses it; it stores nothing.

## Guided activity

Build a derived table with the number of units sold per product and join it to products to list the sku of every product with more than 3 units sold. Then compute the maximum units sold with a second level of aggregation.

## Summary

A derived table is a named subquery in FROM; it enables two-level aggregation, filters on computed columns and aggregation before joins.

## Navigation

[Guide](../../../README.md) · [Previous: Correlated subqueries](../correlated-subqueries/README.md) · [Next: Common table expressions](../common-table-expressions/README.md)
