# CROSS JOIN and accidental Cartesian products

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize intended and accidental Cartesian products

## Prerequisites

[INNER JOIN](../inner-join/README.md).

## Concepts

CROSS JOIN returns every combination of rows from both tables: the Cartesian product. With 12 products and 2 warehouses it returns 24 rows. It is useful on purpose, for example to build a grid of every warehouse and category before counting what exists in each cell.

The same product appears by accident when a join condition is missing. Listing tables with commas and forgetting the WHERE condition, or writing an ON that does not relate the tables, multiplies the rows. A result with far more rows than either table, or totals that are too large by a round factor, is the usual sign.

## Examples

An intended product, a grid of warehouses and categories, an accidental product, and its fix:

```sql
SELECT COUNT(*) AS combinations FROM products CROSS JOIN warehouses;
SELECT w.code, c.name AS category FROM warehouses AS w CROSS JOIN categories AS c ORDER BY w.code, c.name;
SELECT COUNT(*) AS rows_returned FROM orders, order_items;
SELECT COUNT(*) AS rows_returned FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id;
```

## Expected results

The first query returns 24 combinations. The grid returns 8 rows: WH-N and WH-S with Cables, Hand Tools, Office Supplies and Storage. Listing orders and order_items without a condition returns 72 rows, 6 orders times 12 lines; joining them on order_id returns the 12 real lines.

## Common errors

Using the comma syntax and forgetting the join condition. Trusting totals without checking the row count. Adding DISTINCT to hide the duplicates of an accidental product instead of fixing the condition.

## Safety

A Cartesian product of two large tables can return millions of rows and load the server. Count rows first on unfamiliar tables, and prefer explicit JOIN with ON over commas.

## Guided activity

Build the grid of every warehouse and every reason in stock_movements with CROSS JOIN, using the three reason values. Then predict its row count before running it.

## Summary

CROSS JOIN returns every combination on purpose; an accidental Cartesian product comes from a missing or wrong join condition and shows up as inflated row counts.

## Navigation

[Guide](../../../README.md) · [Previous: Self joins](../self-join/README.md) · [Next: Semi-joins and anti-joins](../semi-anti-joins/README.md)
