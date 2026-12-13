# INNER JOIN

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Combine matching rows from two or more tables

## Prerequisites

[Why joins exist](../why-joins/README.md).

## Concepts

INNER JOIN, or simply JOIN, returns one row for each pair of rows that satisfies the ON condition. Rows without a match on the other side do not appear. More tables join one at a time: each new JOIN adds a table and its own ON condition.

When two tables have a column with the same name, such as name in products and categories, an unqualified reference is ambiguous and both engines reject it. Qualify every column with its table alias as soon as a query has more than one table.

## Examples

Orders with their customers, products with their categories, four tables in one query, a count that shows the unmatched customer disappearing, and an ambiguous column:

```sql
SELECT o.order_id, c.name AS customer, o.status FROM orders AS o INNER JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id;
SELECT p.sku, c.name AS category FROM products AS p JOIN categories AS c ON c.category_id = p.category_id WHERE p.supplier_id = 2 ORDER BY p.sku;
SELECT o.order_id, c.name AS customer, p.sku, oi.quantity FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE o.order_id = 5 ORDER BY p.sku;
SELECT COUNT(DISTINCT c.customer_id) AS customers_with_orders FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id;
SELECT name FROM products JOIN categories ON categories.category_id = products.category_id;
```

## Expected results

The first query returns orders 1 to 6 with Ana Example, Bruno Sample, Ana Example, Carla Demo, Diego Test and Bruno Sample. Supplier 2 sells CAB-001 and CAB-002 in Cables, OFF-001 in Office Supplies and STO-003 in Storage. Order 5 belongs to Diego Test and contains CAB-003 (1), OFF-002 (3) and TOL-002 (2). Only 4 of the 5 customers appear in the join, because customer 5 has no orders. The last query fails: SQLite reports ambiguous column name: name and PostgreSQL reports column reference name is ambiguous.

## Common errors

Forgetting that INNER JOIN drops unmatched rows. Leaving columns unqualified. Writing the join condition against the wrong column, which still runs and silently returns wrong pairs.

## Safety

Joins only read data. Check a joined result against the row count you expect; a surprising count is the first sign of a wrong condition.

## Guided activity

Write a query that returns every order line with the order date, the customer name, the product sku and the line total in cents, sorted by order_id and sku. Then count its rows and explain why the count equals the number of order lines.

## Summary

INNER JOIN keeps only matching pairs; join one table at a time with its own ON condition and qualify every column.

## Navigation

[Guide](../../../README.md) · [Previous: Why joins exist](../why-joins/README.md) · [Next: LEFT JOIN and missing matches](../left-join/README.md)
