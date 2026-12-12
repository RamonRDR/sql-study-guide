# DISTINCT and duplicates

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Remove duplicate rows and explain the meaning and cost of DISTINCT

## Prerequisites

[SELECT and column lists](../select-columns/README.md).

## Concepts

DISTINCT removes duplicate rows from the result. It compares whole rows of the SELECT list, not one column: with two columns, a pair is a duplicate only when both values repeat. COUNT(DISTINCT column) counts different values.

To remove duplicates, the engine must sort or hash the result, which costs time and memory on large data. DISTINCT is the right tool to ask for unique values. When it is used to hide duplicates caused by a query mistake, such as a wrong join later in the guide, it masks the real problem.

## Examples

Distinct values of one column, of a pair of columns, and a distinct count:

```sql
SELECT DISTINCT customer_id FROM orders ORDER BY customer_id;
SELECT DISTINCT status FROM orders ORDER BY status;
SELECT DISTINCT customer_id, status FROM orders ORDER BY customer_id, status;
SELECT COUNT(DISTINCT customer_id) AS customers FROM orders;
```

## Expected results

The first query returns customers 1, 2, 3 and 4. The second returns cancelled, pending and shipped. The third returns six pairs: customer 1 pending and shipped, customer 2 pending and shipped, customer 3 cancelled and customer 4 shipped. The last returns 4.

## Common errors

Expecting DISTINCT to apply to the first column only. Adding DISTINCT to silence unexpected duplicates instead of finding their cause. Writing DISTINCT inside parentheses as if it were a function of one column.

## Safety

DISTINCT only reads data. On large tables, check its cost before using it in frequent queries.

## Guided activity

List the distinct pairs of category_id and supplier_id in products, then count how many different suppliers each query result mentions. Explain why the pair list is longer than the supplier list.

## Summary

DISTINCT removes duplicate result rows across all selected columns; use it to ask for unique values, not to hide query errors.

## Navigation

[Guide](../../../README.md) · [Previous: LIMIT and OFFSET](../limit-offset/README.md) · [Next: CASE expressions](../case-expressions/README.md)
