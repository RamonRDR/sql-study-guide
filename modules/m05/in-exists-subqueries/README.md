# IN and EXISTS subqueries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between IN and EXISTS and handle NULL with NOT IN

## Prerequisites

[Scalar subqueries](../scalar-subqueries/README.md) and [Semi-joins and anti-joins](../../m04/semi-anti-joins/README.md).

## Concepts

IN with a subquery keeps the rows whose value appears in the subquery's single column. EXISTS keeps the rows for which a correlated subquery returns at least one row. For positive questions the two usually give the same answer; choose the one that reads more clearly, and trust the optimizer of both engines to plan either well on small and medium tables.

The negative forms differ. NOT IN compares the value with every row of the list, and if the list contains a NULL, each comparison with it is unknown, so no row qualifies and the result is empty. NOT EXISTS ignores NULL in the subquery and returns what you expect. Prefer NOT EXISTS, or filter NULL out of the list explicitly. This lesson creates a temporary review_list table that contains a NULL.

## Examples

Products ordered in bulk, written with IN and with EXISTS:

```sql
SELECT sku FROM products WHERE product_id IN (SELECT product_id FROM order_items WHERE quantity >= 3) ORDER BY sku;
SELECT p.sku FROM products AS p WHERE EXISTS (SELECT 1 FROM order_items AS oi WHERE oi.product_id = p.product_id AND oi.quantity >= 3) ORDER BY p.sku;
```

Create the temporary table:

```sql
DROP TABLE IF EXISTS review_list;
CREATE TEMP TABLE review_list (customer_id INTEGER);
INSERT INTO review_list (customer_id) VALUES (3), (NULL);
```

NOT IN against a list with NULL, NOT EXISTS, and NOT IN with the NULL filtered out:

```sql
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list);
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM review_list AS r WHERE r.customer_id = c.customer_id) ORDER BY c.name;
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list WHERE customer_id IS NOT NULL) ORDER BY name;
```

## Expected results

Both bulk queries return OFF-001, OFF-002, STO-001, STO-002 and STO-003. NOT IN against review_list returns no rows at all, in both engines. NOT EXISTS and the filtered NOT IN return Ana Example, Bruno Sample, Diego Test and Elena Mock: every customer except customer 3.

## Common errors

Using NOT IN with a subquery that can return NULL. Writing IN with a subquery that returns more than one column. Assuming an empty NOT IN result means every row matched.

## Safety

These queries only read data. The temporary table disappears when the connection closes; the DROP makes the setup safe to run again.

## Guided activity

Find the suppliers that have no product in the Storage category, once with NOT IN and once with NOT EXISTS. Then explain which of the two would break if a product could have a NULL supplier_id.

## Summary

IN and EXISTS answer the same positive questions; for negative ones prefer NOT EXISTS, because NOT IN returns nothing when the list contains NULL.

## Navigation

[Guide](../../../README.md) · [Previous: Scalar subqueries](../scalar-subqueries/README.md) · [Next: Correlated subqueries](../correlated-subqueries/README.md)
