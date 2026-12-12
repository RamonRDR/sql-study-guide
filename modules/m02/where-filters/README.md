# Filtering with WHERE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Filter rows with comparison and logical operators

## Prerequisites

[SELECT and column lists](../select-columns/README.md).

## Concepts

WHERE keeps the rows whose condition is true. Comparison operators are =, the not-equal operator, greater than, less than and their or-equal forms. Logical operators combine conditions: AND requires both, OR requires at least one and NOT inverts a condition.

AND binds more tightly than OR, so a OR b AND c means a OR (b AND c). Parentheses make the intended grouping explicit and are worth adding whenever AND and OR appear together.

## Examples

Combining conditions, inverting one, and the effect of parentheses:

```sql
SELECT sku FROM products WHERE unit_price_cents > 2000 AND active = 1 ORDER BY sku;
SELECT sku FROM products WHERE category_id = 2 OR supplier_id = 2 ORDER BY sku;
SELECT sku FROM products WHERE NOT (active = 1);
SELECT COUNT(*) AS matches FROM products WHERE category_id = 1 OR category_id = 2 AND active = 0;
SELECT COUNT(*) AS matches FROM products WHERE (category_id = 1 OR category_id = 2) AND active = 0;
```

## Expected results

The first query returns CAB-003, OFF-003 and TOL-001. The second returns seven products: CAB-001, CAB-002, OFF-001, STO-003, TOL-001, TOL-002 and TOL-003. The third returns TOL-003. The last two return 4 and 1: without parentheses, every category 1 product matches; with them, only the inactive product of categories 1 and 2 does.

## Common errors

Mixing AND and OR without parentheses and filtering the wrong rows. Writing a range as a single chained comparison, which SQL does not support. Comparing text and numbers in different types.

## Safety

A WHERE clause also limits UPDATE and DELETE later in the guide; a wrong condition there changes the wrong rows. Always test the condition with SELECT first.

## Guided activity

Write a query for active products of supplier 3 that cost 1000 cents or more. Then add a second condition with OR and use parentheses so that the active filter still applies to both branches.

## Summary

WHERE keeps rows whose condition is true; combine conditions with AND, OR and NOT, and use parentheses to control grouping.

## Navigation

[Guide](../../../README.md) · [Previous: SELECT and column lists](../select-columns/README.md) · [Next: Filtering NULL values](../null-filters/README.md)
