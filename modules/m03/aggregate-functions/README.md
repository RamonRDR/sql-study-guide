# Aggregate functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use COUNT, SUM, AVG, MIN and MAX and explain how they treat NULL

## Prerequisites

[Filtering with WHERE](../../m02/where-filters/README.md).

## Concepts

An aggregate function reads many rows and returns one value. COUNT counts, SUM adds, AVG computes the arithmetic mean, and MIN and MAX return the smallest and largest value. Without GROUP BY, the whole filtered result is a single group, so the query returns exactly one row.

Aggregates over a column skip NULL values: SUM, AVG, MIN, MAX and COUNT of a column only see the rows where the column has a value. COUNT(*) counts rows, whatever they contain. Over zero rows, COUNT returns 0 and the other aggregates return NULL; COALESCE turns that NULL into a value such as 0 when the report needs one.

The dataset declares every column NOT NULL, so this lesson creates a small temporary table, stock_counts, where one count is missing. The type of AVG differs by engine: SQLite returns a floating-point number, while PostgreSQL returns an exact numeric value with many decimal places. ROUND keeps the meaning portable, but the display still differs: 1723.0 in SQLite and 1723 in PostgreSQL.

## Examples

Create the temporary table; the DROP makes the setup safe to run again in the same connection:

```sql
DROP TABLE IF EXISTS stock_counts;
CREATE TEMP TABLE stock_counts (product_id INTEGER PRIMARY KEY, counted INTEGER);
INSERT INTO stock_counts (product_id, counted) VALUES (1, 10), (2, NULL), (3, 4);
```

Aggregates with a NULL, aggregates over the catalog, the mean of a category, and an empty input:

```sql
SELECT COUNT(*) AS row_count, COUNT(counted) AS counted_rows, SUM(counted) AS total, AVG(counted) AS average, MIN(counted) AS lowest, MAX(counted) AS highest FROM stock_counts;
SELECT COUNT(*) AS products, MIN(unit_price_cents) AS cheapest, MAX(unit_price_cents) AS dearest, SUM(unit_price_cents) AS price_sum FROM products;
SELECT AVG(unit_price_cents) AS avg_price FROM products WHERE category_id = 1;
SELECT ROUND(AVG(unit_price_cents)) AS avg_price FROM products WHERE category_id = 1;
SELECT SUM(quantity) AS units, COUNT(*) AS lines FROM order_items WHERE product_id = 99;
SELECT COALESCE(SUM(quantity), 0) AS units FROM order_items WHERE product_id = 99;
```

## Expected results

The first query returns 3 rows, 2 counted rows, a total of 14, lowest 4 and highest 10; the average is 7.0 in SQLite and 7.0000000000000000 in PostgreSQL, because the NULL row is ignored. The catalog query returns 12 products, 450, 3490 and 17650. The category 1 mean is 1723.3333333333333 in SQLite and 1723.3333333333333333 in PostgreSQL; rounded, it is 1723.0 and 1723. No order line has product 99, so SUM returns NULL and COUNT returns 0; with COALESCE the result is 0.

## Common errors

Expecting AVG of a column to count NULL rows as zero. Expecting SUM of an empty result to be 0 instead of NULL. Comparing AVG results as text across engines, where the number of decimal places differs. Adding prices in floating point instead of integer cents.

## Safety

Aggregates only read data. The temporary table disappears when the connection closes and does not touch the dataset.

## Guided activity

Write one query that returns the number of order lines, the total units and the largest quantity on a single line of the order_items table. Then filter it to order 5 and check the result by hand.

## Summary

COUNT, SUM, AVG, MIN and MAX turn many rows into one value, skip NULL in columns, and return NULL over empty input except COUNT; round AVG when engines must agree.

## Navigation

[Guide](../../../README.md) · [Next: GROUP BY](../group-by/README.md)
