# Window function basics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain OVER, PARTITION BY and ORDER BY in window functions

## Prerequisites

[GROUP BY](../../m03/group-by/README.md) and [Sorting with ORDER BY](../../m02/order-by/README.md).

## Concepts

A window function computes a value over a set of rows related to the current row, called its window, and keeps every row. GROUP BY collapses each group into one row; a window function adds the group's value to each row of the group. The OVER clause defines the window: PARTITION BY splits rows into partitions, and ORDER BY inside OVER orders rows within each partition, which matters for running totals and rankings.

OVER () with nothing inside makes the whole result one window. Window functions are computed after WHERE, GROUP BY and HAVING, so they see only the rows that survived the filters, and they cannot appear in WHERE. Filter on a window result in an outer query instead. Both engines in this guide support window functions; SQLite has since version 3.25.

## Examples

Units per order on every line, each price as a share of its category maximum, a total over the filtered rows, and a window function in WHERE:

```sql
SELECT order_id, product_id, quantity, SUM(quantity) OVER (PARTITION BY order_id) AS order_units FROM order_items WHERE order_id IN (1, 5) ORDER BY order_id, product_id;
SELECT sku, unit_price_cents, MAX(unit_price_cents) OVER (PARTITION BY category_id) AS category_max, unit_price_cents * 100 / MAX(unit_price_cents) OVER (PARTITION BY category_id) AS pct_of_max FROM products WHERE category_id IN (1, 2) ORDER BY sku;
SELECT sku, unit_price_cents, SUM(unit_price_cents) OVER () AS listed_total FROM products WHERE category_id = 4 ORDER BY sku;
SELECT sku FROM products WHERE SUM(unit_price_cents) OVER () > 0;
```

## Expected results

The order lines of order 1 show 7 units for the order and those of order 5 show 6. The share query returns 58, 77 and 100 percent for the cables and 100, 32 and 25 for the hand tools, using integer division. The Storage query shows a total of 3220 on each row, the sum of the three filtered products only. The last query fails: SQLite reports misuse of window function SUM() and PostgreSQL reports window functions are not allowed in WHERE.

## Common errors

Expecting a window function to reduce the number of rows. Filtering on a window result in WHERE. Forgetting PARTITION BY and computing over the whole result.

## Safety

Window functions only read data. On large tables each distinct window may need its own sort; reuse the same OVER clause where you can.

## Guided activity

For each product, return its price and the average price of its supplier on the same row, rounded with ROUND. Then keep only the products above their supplier average by wrapping the query in a derived table.

## Summary

Window functions add a value computed over related rows while keeping every row; OVER, PARTITION BY and ORDER BY define the window, after WHERE and GROUP BY.

## Navigation

[Guide](../../../README.md) · [Previous: Recursive CTEs](../recursive-ctes/README.md) · [Next: Ranking functions](../ranking-functions/README.md)
