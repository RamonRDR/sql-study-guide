# Second and third normal forms

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Remove partial and transitive dependencies

## Prerequisites

[First normal form](../first-normal-form/README.md).

## Concepts

A functional dependency A → B means that each value of A determines one value of B: a product_id determines one product name. The second normal form (2NF) forbids partial dependencies, where a non-key column depends on only part of a composite key. The third normal form (3NF) forbids transitive dependencies, where a non-key column depends on another non-key column.

A flat table of order lines keyed by order and product shows both. The product name depends only on product_id, which is part of the key, and the customer email depends on customer_id, which is not a key of the line. Every repetition is a chance for an update anomaly: change the name in one row and the table now holds two names for one product. A GROUP BY with COUNT(DISTINCT) finds such violations in existing data.

The fix decomposes the table, moving each dependency into a table keyed by its determinant. A decomposition is lossless when joining the parts gives back exactly the original rows. The dataset is already in 3NF; this lesson builds the flat table from it on purpose.

## Examples

Build the flat table, count its rows and check both dependencies:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
SELECT COUNT(*) AS line_rows, COUNT(DISTINCT product_id) AS products FROM order_lines_flat;
SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1;
SELECT customer_id, COUNT(DISTINCT customer_email) AS emails FROM order_lines_flat GROUP BY customer_id HAVING COUNT(DISTINCT customer_email) > 1;
```

Change one copy of a product name and check again:

```sql
UPDATE order_lines_flat SET product_name = 'USB-C cable (1 m)' WHERE order_id = 1 AND product_id = 1;
SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1;
```

Rebuild the flat table, move product names into their own table and join it back:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
DROP TABLE IF EXISTS line_products;
CREATE TEMP TABLE line_products AS SELECT DISTINCT product_id, product_name FROM order_lines_flat;
SELECT COUNT(*) AS rejoined_rows FROM order_lines_flat AS f JOIN line_products AS lp ON lp.product_id = f.product_id;
```

## Expected results

The flat table has 12 rows for 11 products, so one name is stored twice. Both dependency checks return no rows at first. After the update, product 1 has 2 different names, which is the anomaly. The decomposed table joins back to 12 rows, one per original line.

## Common errors

Copying descriptive columns into line tables for convenience. Treating a dependency check that passes today as proof of design. Decomposing on a column that is not a determinant, which loses or invents rows. Normalizing without knowing the real dependencies.

## Safety

The flat and decomposed tables are temporary copies; the dataset is only read.

## Guided activity

Write the dependency check for customer_email in the flat table after changing one row's email. Then decompose the customer columns into their own table and prove with a join that the decomposition is lossless.

## Summary

2NF removes partial dependencies and 3NF removes transitive ones; decompose each dependency into a table keyed by its determinant and check that the join is lossless.

## Navigation

[Guide](../../../README.md) · [Previous: First normal form](../first-normal-form/README.md) · [Next: BCNF and when to stop](../bcnf-and-limits/README.md)
