# The inventory practice dataset

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Load the fictional inventory dataset and describe its tables

## Prerequisites

[SQL clients and tools](../sql-clients/README.md).

## Concepts

The whole guide uses one fictional inventory dataset: categories, suppliers, warehouses, products, customers, orders, order items and stock movements. Every name is invented and e-mail addresses use the reserved example.com domain.

The dataset has two files: [schema.sql](../../../dataset/inventory/schema.sql) creates the tables and their rules, and [seed.sql](../../../dataset/inventory/seed.sql) inserts the rows. The schema first drops the dataset tables, so loading both files again recreates a clean copy. Both files work in SQLite and PostgreSQL. SQLite only enforces foreign keys after PRAGMA foreign_keys = ON in each connection.

## Examples

From the repository folder, load the dataset into a practice file with sqlite3:

```text
sqlite3 inventory-practice.db
PRAGMA foreign_keys = ON;
.read dataset/inventory/schema.sql
.read dataset/inventory/seed.sql
```

Or into the PostgreSQL practice database:

```sh
psql -d sql_guide_practice -f dataset/inventory/schema.sql
psql -d sql_guide_practice -f dataset/inventory/seed.sql
```

Then count the rows of every table:

```sql
SELECT table_name, row_count FROM (
  SELECT 'categories' AS table_name, COUNT(*) AS row_count FROM categories
  UNION ALL SELECT 'suppliers', COUNT(*) FROM suppliers
  UNION ALL SELECT 'warehouses', COUNT(*) FROM warehouses
  UNION ALL SELECT 'products', COUNT(*) FROM products
  UNION ALL SELECT 'customers', COUNT(*) FROM customers
  UNION ALL SELECT 'orders', COUNT(*) FROM orders
  UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
  UNION ALL SELECT 'stock_movements', COUNT(*) FROM stock_movements
) AS counts ORDER BY table_name;
```

## Expected results

Eight rows in alphabetical order: categories 4, customers 5, order_items 12, orders 6, products 12, stock_movements 20, suppliers 3, warehouses 2. Loading the files a second time gives the same counts.

## Common errors

Running .read from another folder, so the relative path is not found. Loading seed.sql before schema.sql. In PostgreSQL, connecting to the wrong database and creating the tables there.

## Safety

Load the dataset only into inventory-practice.db, :memory: or sql_guide_practice. The schema drops tables with these names, so never run it against a database that holds anything you want to keep.

## Guided activity

Load the dataset, run the count query and compare your numbers with the expected results. Then use `.schema` or `\d` to describe three tables and write one sentence about what each stores.

## Summary

One fictional, recreatable dataset supports every lesson; schema.sql defines it and seed.sql fills it, in both engines.

## Navigation

[Guide](../../../README.md) · [Previous: SQL clients and tools](../sql-clients/README.md) · [Next: Your first queries](../first-queries/README.md)
