# Scalar subqueries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use single-value subqueries in SELECT and WHERE

## Prerequisites

[INNER JOIN](../../m04/inner-join/README.md) and [Aggregate functions](../../m03/aggregate-functions/README.md).

## Concepts

A subquery is a query in parentheses inside another statement. A scalar subquery returns one column and at most one row, so it can stand wherever a single value fits: in WHERE, to compare with a computed value such as the average price, or in SELECT, to add that value to every row. When it returns no row, its value is NULL.

A scalar subquery that returns more than one row is a mistake. PostgreSQL stops with an error. SQLite does not: it silently uses the first row the subquery produces, so the query runs and may answer a different question. Make the subquery return one row by design, with an aggregate or a filter on a unique key.

## Examples

Products above the average price, the distance to the cheapest price, an empty subquery, and a subquery that returns two rows:

```sql
SELECT sku FROM products WHERE unit_price_cents > (SELECT AVG(unit_price_cents) FROM products) ORDER BY sku;
SELECT sku, unit_price_cents - (SELECT MIN(unit_price_cents) FROM products) AS above_cheapest_cents FROM products WHERE category_id = 2 ORDER BY sku;
SELECT (SELECT sku FROM products WHERE product_id = 99) AS missing_sku;
SELECT sku FROM products WHERE supplier_id = (SELECT supplier_id FROM suppliers WHERE country_code <> 'BR' ORDER BY supplier_id) ORDER BY sku;
```

## Expected results

The average price is about 1470.83 cents, so the first query returns CAB-002, CAB-003, OFF-003, STO-001 and TOL-001. Category 2 products are 3040, 700 and 440 cents above the cheapest price of 450. The empty subquery returns NULL. The last subquery returns suppliers 2 and 3: SQLite uses supplier 2, the first row, and returns CAB-001, CAB-002, OFF-001 and STO-003; PostgreSQL fails with more than one row returned by a subquery used as an expression.

## Common errors

Writing a scalar subquery that can return several rows and trusting SQLite's silent choice. Forgetting that an empty scalar subquery yields NULL, which then makes comparisons unknown. Recomputing the same scalar subquery in many places instead of once in a CTE.

## Safety

Subqueries only read data here. Test a scalar subquery on its own first and check that it returns exactly one row.

## Guided activity

Return the orders placed on the same date as the latest order, using a scalar subquery with MAX. Then return each product's price as a percentage of the most expensive product, using integer division.

## Summary

A scalar subquery supplies one value to WHERE or SELECT; it is NULL when empty, and more than one row is an error in PostgreSQL but silently accepted in SQLite.

## Navigation

[Guide](../../../README.md) · [Next: IN and EXISTS subqueries](../in-exists-subqueries/README.md)
