# Grouping pitfalls

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Detect non-aggregated columns, ambiguous results and SQLite bare-column behavior

## Prerequisites

[GROUP BY](../group-by/README.md).

## Concepts

SQLite accepts bare columns: columns in the SELECT list that are neither grouped nor aggregated. When the query has a single MIN or MAX, SQLite takes the bare columns from the row that holds that value; in other cases it picks an arbitrary row of the group. PostgreSQL follows the standard and rejects the query. Portable code never relies on bare columns; finding the row behind a maximum is covered by the subqueries and window functions modules.

SQLite also lets HAVING and GROUP BY refer to an alias defined in the SELECT list, while PostgreSQL rejects an alias in HAVING because the alias is defined later in the logical order. Repeat the aggregate instead. Finally, integer division truncates: SUM divided by COUNT of integer columns drops the fraction in both engines, while AVG keeps it.

## Examples

A bare column, its portable form, an alias in HAVING, its portable form, and a mean computed by integer division:

```sql
SELECT category_id, sku, MAX(unit_price_cents) AS top_price FROM products GROUP BY category_id ORDER BY category_id;
SELECT category_id, MAX(unit_price_cents) AS top_price FROM products GROUP BY category_id ORDER BY category_id;
SELECT category_id, COUNT(*) AS product_count FROM products GROUP BY category_id HAVING product_count > 2 ORDER BY category_id;
SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id HAVING COUNT(*) > 2 ORDER BY category_id;
SELECT SUM(quantity) / COUNT(*) AS avg_units FROM order_items;
SELECT AVG(quantity) AS avg_units FROM order_items;
```

## Expected results

The bare column query returns CAB-003, TOL-001, OFF-003 and STO-001 with 2190, 3490, 2490 and 1990 in SQLite; PostgreSQL fails with column products.sku must appear in the GROUP BY clause or be used in an aggregate function. The portable form returns the same prices in both engines. The alias in HAVING returns four categories with 3 products in SQLite; PostgreSQL fails with column product_count does not exist. Repeating COUNT(*) works in both. Integer division returns 2 in both engines; AVG returns 2.5833333333333335 in SQLite and 2.5833333333333333 in PostgreSQL.

## Common errors

Trusting a query that runs in SQLite and fails elsewhere. Reading a bare column as if it came from a meaningful row when the query has more than one aggregate. Using an alias in HAVING. Computing a mean with integer division.

## Safety

Run the queries you plan to share on every engine you support; the smoke tests of this guide do exactly that for each published statement.

## Guided activity

Rewrite SELECT supplier_id, sku, COUNT(*) AS products FROM products GROUP BY supplier_id so that it is valid in PostgreSQL, keeping one row per supplier. Then compute the mean price of category 2 with AVG and with SUM divided by COUNT and compare.

## Summary

Select only grouped or aggregated columns, repeat aggregates instead of using aliases in HAVING, and use AVG rather than integer division; SQLite accepts things that PostgreSQL rejects.

## Navigation

[Guide](../../../README.md) · [Previous: Conditional aggregation](../conditional-aggregation/README.md) · [Next: Building summary reports](../summary-reports/README.md)
