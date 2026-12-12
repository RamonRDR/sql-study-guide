# Correlated subqueries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write correlated subqueries and reason about their evaluation

## Prerequisites

[IN and EXISTS subqueries](../in-exists-subqueries/README.md).

## Concepts

A correlated subquery refers to a column of the outer query, so its result depends on the current outer row. Logically it is evaluated once per outer row: for each product, compute the average price of that product's category; for each order, find the latest date of that order's customer. Aliases on both levels, such as p outside and x inside, keep the references clear.

Correlated subqueries express per-row comparisons directly. Engines often rewrite them into joins, but on large tables a correlated subquery in SELECT can still run once per row; a join with a pre-aggregated derived table or a window function is the usual alternative.

## Examples

A value from another table per row, products above their category average, each customer's latest order, and a count per customer:

```sql
SELECT o.order_id, (SELECT c.name FROM customers AS c WHERE c.customer_id = o.customer_id) AS customer FROM orders AS o WHERE o.status = 'pending' ORDER BY o.order_id;
SELECT p.sku, p.unit_price_cents FROM products AS p WHERE p.unit_price_cents > (SELECT AVG(x.unit_price_cents) FROM products AS x WHERE x.category_id = p.category_id) ORDER BY p.sku;
SELECT o.customer_id, o.order_id, o.ordered_on FROM orders AS o WHERE o.ordered_on = (SELECT MAX(x.ordered_on) FROM orders AS x WHERE x.customer_id = o.customer_id) ORDER BY o.customer_id;
SELECT c.name, (SELECT COUNT(*) FROM orders AS o WHERE o.customer_id = c.customer_id) AS orders FROM customers AS c ORDER BY c.customer_id;
```

## Expected results

The pending orders 3 and 6 belong to Ana Example and Bruno Sample. Above their category average are CAB-003 (2190), OFF-003 (2490), STO-001 (1990) and TOL-001 (3490). The latest orders are order 3 for customer 1, order 6 for customer 2, order 4 for customer 3 and order 5 for customer 4. The counts are 2, 2, 1, 1 and 0; unlike a LEFT JOIN with COUNT(*), the correlated COUNT returns 0 for Elena Mock.

## Common errors

Forgetting the correlation condition, which turns the subquery into a single value for the whole table. Using the same alias inside and outside. Returning several rows from a correlated subquery used as a value.

## Safety

These queries only read data. On a large table, check the plan before putting a correlated subquery in SELECT; the performance module shows how.

## Guided activity

For each order line, return the line's quantity and the largest quantity on any line of the same order, with a correlated subquery. Then keep only the lines whose quantity equals that maximum.

## Summary

A correlated subquery depends on the outer row and is evaluated per row; it expresses per-row comparisons, with joins and window functions as alternatives at scale.

## Navigation

[Guide](../../../README.md) · [Previous: IN and EXISTS subqueries](../in-exists-subqueries/README.md) · [Next: Derived tables](../derived-tables/README.md)
