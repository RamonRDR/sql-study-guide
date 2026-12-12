# SELECT and column lists

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Select explicit columns, expressions and aliases instead of SELECT *

## Prerequisites

[Tables, rows and columns](../../m01/tables-rows-columns/README.md).

## Concepts

A SELECT list names the columns and expressions the result should contain, in order. Listing columns explicitly documents intent, returns only what you need and keeps working when someone adds a column to the table. SELECT * is handy for a first look but fragile in application code and reports.

An expression computes a value per row, such as quantity * unit_price_cents. An alias, written with AS, names a column of the result. Aliases make results readable and give computed columns a stable name; they do not rename anything in the table.

## Examples

A computed column with an alias, and two renamed columns:

```sql
SELECT order_id, product_id, quantity * unit_price_cents AS line_total_cents FROM order_items WHERE order_id = 1 ORDER BY product_id;
SELECT sku AS code, name AS product_name FROM products WHERE product_id = 3;
```

## Expected results

The first query returns two lines of order 1: product 1 with 2580 cents and product 7 with 2250 cents. The second returns CAB-003 and HDMI cable 2 m under the names code and product_name.

## Common errors

Using SELECT * in saved queries and breaking when columns change. Forgetting AS and creating an accidental alias, for example when a comma is missing between two column names. Expecting an alias defined in SELECT to be usable in WHERE: WHERE is evaluated before SELECT.

## Safety

SELECT only reads. Prefer explicit columns also to avoid exposing sensitive columns that a table may gain later.

## Guided activity

Write a query that returns each product's sku and its price in whole currency units, as unit_price_cents divided by 100, named price_units. Then rewrite a SELECT * on customers into an explicit column list.

## Summary

List the columns you need, compute values with expressions and name them with AS; avoid SELECT * outside quick exploration.

## Navigation

[Guide](../../../README.md) · [Next: Filtering with WHERE](../where-filters/README.md)
