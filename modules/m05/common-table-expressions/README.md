# Common table expressions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Structure multi-step queries with WITH

## Prerequisites

[Derived tables](../derived-tables/README.md).

## Concepts

A common table expression, or CTE, names a subquery with WITH before the main query. Each CTE is a step with a readable name; later CTEs and the main query can refer to it, and a single statement can define several, separated by commas. A CTE can be referenced more than once, which a derived table cannot.

A CTE exists only for the statement that defines it. Both engines may compute a CTE once or inline it into the main query; the result is the same, and PostgreSQL offers MATERIALIZED and NOT MATERIALIZED to control the choice when performance requires it.

## Examples

Spending per customer from a CTE of order totals, two steps for a low stock report, and the same CTE used twice:

```sql
WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) SELECT o.customer_id, SUM(t.total_cents) AS spent_cents FROM orders AS o JOIN order_totals AS t ON t.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id ORDER BY spent_cents DESC;
WITH stock AS (SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id), ordered AS (SELECT product_id, SUM(quantity) AS units FROM order_items GROUP BY product_id) SELECT p.sku, s.on_hand, COALESCE(d.units, 0) AS units_ordered FROM products AS p JOIN stock AS s ON s.product_id = p.product_id LEFT JOIN ordered AS d ON d.product_id = p.product_id WHERE s.on_hand < 20 ORDER BY p.sku;
WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) SELECT order_id, total_cents FROM order_totals WHERE total_cents = (SELECT MAX(total_cents) FROM order_totals);
```

## Expected results

Customer 2 spent 13900 cents, customer 1 8140 and customer 4 6860, without the cancelled order. The low stock report lists CAB-003 with 19 units on hand and 1 ordered, STO-001 with 11 and 4, TOL-001 with 14 and 1, and TOL-003 with 8 and 0. The largest order is order 2, with 8470 cents.

## Common errors

Writing one huge CTE instead of small named steps. Expecting a CTE to persist after the statement. Repeating a filter in every step instead of applying it once at the right step.

## Safety

CTEs here only read data. In PostgreSQL a CTE can also contain INSERT, UPDATE or DELETE; the data modification module treats statements that change data.

## Guided activity

Rewrite the derived-table query for orders above 6000 cents as a CTE. Then add a second CTE with the number of lines per order and join both in the main query.

## Summary

WITH names query steps that later steps can reuse; CTEs make multi-step queries readable and last only for one statement.

## Navigation

[Guide](../../../README.md) · [Previous: Derived tables](../derived-tables/README.md) · [Next: Recursive CTEs](../recursive-ctes/README.md)
