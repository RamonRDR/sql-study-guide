# Your first queries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run, read and safely repeat simple SELECT statements against the dataset

## Prerequisites

[The inventory practice dataset](../inventory-dataset/README.md), loaded into a practice database.

## Concepts

SELECT reads data without changing it, which makes it safe to repeat. FROM names the table, WHERE keeps only matching rows, ORDER BY defines the order of the result and LIMIT caps the number of rows. Without ORDER BY, the engine may return rows in any order.

Text values use single quotes, such as 'Cables'. Double quotes are for identifiers such as column names. Keywords are not case-sensitive, but writing them in capitals makes queries easier to read.

## Examples

Three read-only queries against the dataset:

```sql
SELECT sku, name, unit_price_cents FROM products ORDER BY sku LIMIT 3;
SELECT COUNT(*) AS active_products FROM products WHERE active = 1;
SELECT name FROM categories ORDER BY name;
```

## Expected results

The first query returns CAB-001 (USB-C cable 1 m, 1290), CAB-002 (USB-C cable 2 m, 1690) and CAB-003 (HDMI cable 2 m, 2190). The second returns 11. The third returns Cables, Hand Tools, Office Supplies and Storage, in that order. Running them again returns the same results, because SELECT does not modify data.

## Common errors

Using double quotes for text: PostgreSQL reports a missing column, and SQLite may silently treat it as text. Expecting a stable order without ORDER BY. Misspelling a table name, which produces a no such table or relation does not exist error.

## Safety

SELECT is read-only, so you can repeat these queries freely. Statements that change data come later, always on the practice database and inside transactions.

## Guided activity

Write a query that lists the sku and name of inactive products, then one that lists the five cheapest products ordered by price. Check that both return the same results in SQLite and, if installed, PostgreSQL.

## Summary

SELECT, FROM, WHERE, ORDER BY and LIMIT read data safely; only ORDER BY guarantees the order of the result.

## Navigation

[Guide](../../../README.md) · [Previous: The inventory practice dataset](../inventory-dataset/README.md)
