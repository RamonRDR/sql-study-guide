# Filtering groups with HAVING

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish row filtering with WHERE from group filtering with HAVING

## Prerequisites

[GROUP BY](../group-by/README.md).

## Concepts

A query is evaluated in a logical order: FROM, WHERE, GROUP BY, HAVING, SELECT and finally ORDER BY. WHERE runs before grouping and decides which rows enter the groups, so it cannot use aggregates. HAVING runs after grouping and decides which groups stay, so it usually tests an aggregate.

Put conditions about individual rows in WHERE and conditions about a whole group in HAVING. A row condition written in HAVING may still work, but it filters later and reads less clearly. An aggregate written in WHERE is an error in both engines, with different messages.

## Examples

Products with low stock, customers with two or more orders that were not cancelled, suppliers with an expensive active product, and the error of an aggregate in WHERE:

```sql
SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY product_id;
SELECT customer_id, COUNT(*) AS orders FROM orders WHERE status <> 'cancelled' GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id;
SELECT supplier_id, COUNT(*) AS products FROM products WHERE active = 1 GROUP BY supplier_id HAVING MAX(unit_price_cents) > 2000 ORDER BY supplier_id;
SELECT category_id, COUNT(*) AS products FROM products WHERE COUNT(*) > 2 GROUP BY category_id;
```

## Expected results

Four products have less than 20 units on hand: product 3 with 19, product 4 with 14, product 6 with 8 and product 10 with 11. Customers 1 and 2 have two orders each. Suppliers 1 and 3 keep a group, with 4 and 3 active products; supplier 2 is removed because its most expensive active product costs 1690. The last query fails: SQLite reports misuse of aggregate: COUNT() and PostgreSQL reports aggregate functions are not allowed in WHERE.

## Common errors

Writing an aggregate in WHERE. Moving a row filter to HAVING and making the intent harder to read. Forgetting that WHERE has already removed rows when HAVING counts them, as with the cancelled order of customer 3.

## Safety

These queries only read data. When a report feeds a decision, write down which rows WHERE removes before the groups are built.

## Guided activity

Find the warehouses whose net movement, the sum of quantity, is greater than 200 units. Then count only the sale movements per warehouse and keep the warehouses with more than three, deciding which condition belongs in WHERE and which in HAVING.

## Summary

WHERE filters rows before grouping and HAVING filters groups after it; aggregates belong in HAVING, never in WHERE.

## Navigation

[Guide](../../../README.md) · [Previous: GROUP BY](../group-by/README.md) · [Next: COUNT(*), COUNT(column) and COUNT(DISTINCT)](../count-variants/README.md)
