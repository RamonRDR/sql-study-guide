# UNION, INTERSECT and EXCEPT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Combine result sets and distinguish UNION from UNION ALL

## Prerequisites

[DISTINCT and duplicates](../../m02/distinct/README.md).

## Concepts

Set operations combine the results of two queries vertically. UNION returns the rows of both and removes duplicates; UNION ALL keeps them and is cheaper because it does not compare rows. INTERSECT returns rows present in both results and EXCEPT returns rows of the first that are not in the second; both remove duplicates.

Both queries must return the same number of columns with compatible types; the column names come from the first query. ORDER BY appears once, at the end, and sorts the combined result. PostgreSQL also supports INTERSECT ALL and EXCEPT ALL, which keep duplicates; SQLite does not and reports a syntax error.

## Examples

Customers with shipped or pending orders in four combinations, a PostgreSQL-only variant, and two different tables in one list:

```sql
SELECT customer_id FROM orders WHERE status = 'shipped' UNION SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' UNION ALL SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' EXCEPT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT ALL SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT sku AS code FROM products WHERE category_id = 4 UNION ALL SELECT code FROM warehouses ORDER BY code;
```

## Expected results

UNION returns customers 1, 2 and 4. UNION ALL returns 1, 1, 2, 2 and 4. INTERSECT returns 1 and 2, the customers with both a shipped and a pending order. EXCEPT returns 4, who has shipped but no pending orders. INTERSECT ALL returns 1 and 2 in PostgreSQL and fails in SQLite with near ALL: syntax error. The last query returns STO-001, STO-002, STO-003, WH-N and WH-S under the column name code.

## Common errors

Using UNION when duplicates matter, or UNION ALL when they do not and must be removed. Adding ORDER BY to the first query instead of the end. Combining columns of different meaning just because the types match.

## Safety

Set operations only read data. Label the source of each part with a constant column when a combined list mixes different kinds of rows.

## Guided activity

Return the product_id values that appear both in order_items and in sale movements, then those that appear in order_items but have no sale movement. Explain each result using the dataset.

## Summary

UNION, INTERSECT and EXCEPT combine query results and remove duplicates; UNION ALL keeps them, and ORDER BY sorts the combined result once.

## Navigation

[Guide](../../../README.md) · [Previous: Semi-joins and anti-joins](../semi-anti-joins/README.md) · [Next: Joins with aggregation](../joins-with-aggregation/README.md)
