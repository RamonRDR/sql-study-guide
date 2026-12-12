# Primary keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose natural or surrogate primary keys and explain uniqueness and identity

## Prerequisites

[Tables, rows and columns](../tables-rows-columns/README.md).

## Concepts

A primary key is a column, or set of columns, whose values identify each row uniquely and are never NULL. The DBMS rejects a second row with the same key. A natural key comes from the domain, such as a product SKU; a surrogate key is an artificial number with no business meaning, such as product_id.

Surrogate keys stay stable when business data changes and keep references short; natural keys carry meaning and prevent real duplicates. A common design uses a surrogate primary key plus a UNIQUE constraint on the natural key, which is what products does with product_id and sku. A key can also combine columns: order_items uses order_id and product_id together.

## Examples

Look up a product by its natural key, which is unique:

```sql
SELECT sku, name FROM products WHERE sku = 'OFF-003';
```

Then try to insert a category whose primary key already exists:

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicates');
```

## Expected results

The lookup returns OFF-003, A4 paper ream. The insert fails: SQLite reports UNIQUE constraint failed: categories.category_id, and PostgreSQL reports duplicate key value violates unique constraint. No row is added.

## Common errors

Choosing a natural key that can change or repeat, such as a person's name. Relying on application code alone to prevent duplicates instead of a constraint. Forgetting that a composite key is unique only as a combination.

## Safety

The failed insert changes nothing, but run it only on the practice database. If an insert succeeds by mistake, reload the dataset to return to a clean state.

## Guided activity

Decide the primary key for warehouses and justify the choice between warehouse_id and code. Then try inserting a warehouse with an existing code and record the error message in your engine.

## Summary

A primary key uniquely identifies each row; combine a stable surrogate key with UNIQUE natural keys when both matter.

## Navigation

[Guide](../../../README.md) · [Previous: Tables, rows and columns](../tables-rows-columns/README.md) · [Next: Foreign keys and relationships](../foreign-keys/README.md)
