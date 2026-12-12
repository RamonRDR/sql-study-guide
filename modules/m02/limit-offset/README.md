# LIMIT and OFFSET

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Paginate results and explain why stable ordering is required

## Prerequisites

[Sorting with ORDER BY](../order-by/README.md).

## Concepts

LIMIT caps the number of rows and OFFSET skips rows before returning them; together they paginate a result. Pagination is only correct with an ORDER BY that identifies rows uniquely, otherwise a row can appear on two pages or on none.

OFFSET still reads and discards the skipped rows, so deep pages get slower. Keyset pagination asks for rows after the last key seen, for example sku greater than the last sku of the previous page, and stays fast. The SQL standard also defines FETCH FIRST n ROWS ONLY, which PostgreSQL supports; LIMIT works in both engines.

## Examples

Pages of four products by sku, a keyset page, and a tie-breaker on a repeated value:

```sql
SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 4;
SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 8;
SELECT sku FROM products WHERE sku > 'OFF-003' ORDER BY sku LIMIT 3;
SELECT order_id, product_id, quantity FROM order_items ORDER BY quantity DESC, order_id, product_id LIMIT 3;
```

## Expected results

Page two returns OFF-002, OFF-003, STO-001 and STO-002. Page three returns STO-003, TOL-001, TOL-002 and TOL-003. The keyset query returns STO-001, STO-002 and STO-003. The last query returns order 6 product 11 (6), order 1 product 7 (5) and order 4 product 10 (4).

## Common errors

Paginating without ORDER BY. Ordering only by a column with repeated values, such as quantity, and getting unstable pages. Computing OFFSET as page number times page size; with pages numbered from one, OFFSET is (page number - 1) times page size, so page two of four rows uses OFFSET 4.

## Safety

LIMIT is not a safety net for UPDATE or DELETE; those statements need a correct WHERE clause.

## Guided activity

Write the query for page three of orders, two per page, ordered by ordered_on and order_id. Then rewrite it as a keyset query using the last row of page two.

## Summary

LIMIT and OFFSET paginate only with a unique, stable order; prefer keyset pagination for deep pages.

## Navigation

[Guide](../../../README.md) · [Previous: Sorting with ORDER BY](../order-by/README.md) · [Next: DISTINCT and duplicates](../distinct/README.md)
