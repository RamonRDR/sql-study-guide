# Foreign keys and relationships

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain how foreign keys model one-to-many relationships and referential integrity

## Prerequisites

[Primary keys](../primary-keys/README.md).

## Concepts

A foreign key is a column whose values must match a primary or unique key in another table, called the parent. products.category_id references categories.category_id: each product points to one category, and one category can be referenced by many products. That is a one-to-many relationship.

Referential integrity means no child row points to a parent that does not exist. The DBMS checks it on insert and update, and on parent deletion. PostgreSQL always enforces foreign keys; SQLite enforces them only after PRAGMA foreign_keys = ON in the connection.

## Examples

Find the children of category 4 and then the parent row they point to:

```sql
SELECT sku, category_id FROM products WHERE category_id = 4 ORDER BY sku;
SELECT name FROM categories WHERE category_id = 4;
```

Then try to insert a product that references a category that does not exist:

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'BAD-001', 'Orphan product', 99, 1, 100);
```

## Expected results

The first query returns STO-001, STO-002 and STO-003, all with category 4; the second returns Storage. The insert fails: SQLite reports FOREIGN KEY constraint failed when foreign keys are on, and PostgreSQL reports a violation of the foreign key constraint.

## Common errors

Forgetting PRAGMA foreign_keys = ON in SQLite, so the orphan row is silently accepted. Deleting a parent row that still has children. Declaring the foreign key on the wrong side: it belongs to the many side.

## Safety

If the orphan insert succeeds because foreign keys were off, reload the dataset with the pragma enabled. Never disable constraint checks to make data fit.

## Guided activity

List every foreign key in the dataset schema and draw the relationships between the eight tables, marking the one side and the many side of each.

## Summary

Foreign keys model one-to-many relationships and keep every reference valid; enable them explicitly in SQLite.

## Navigation

[Guide](../../../README.md) · [Previous: Primary keys](../primary-keys/README.md) · [Next: Core data types](../data-types/README.md)
