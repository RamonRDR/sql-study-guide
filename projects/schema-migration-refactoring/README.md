# Schema Migration & Refactoring

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Normalize a flawed schema through ordered migrations with a rollback script

## Prerequisites

[Schema migration basics](../../modules/m06/schema-migrations/README.md) · [Second and third normal forms](../../modules/m08/second-third-normal-forms/README.md).

## Scenario

An old sales table repeats customer and product names on every row, so renaming a product means updating many rows and forgetting one creates inconsistent data. You will normalize it through ordered migrations, prove that nothing was lost, and keep a rollback script that restores the original design.

## Tasks

1. Run the starting script, which creates legacy_sales with five sales.
2. Check the assumptions of the migration: every email has one name and every SKU has one product name.
3. Write migration 001 to create shop_customers, shop_products and shop_sales, 002 to copy the data, and 003 to keep the old table as legacy_sales_archive instead of dropping it.
4. Prove that the migration is lossless, and show that renaming a product now changes one row.
5. Write the rollback script, run it, and check that the original table is back and the new tables are gone.

## Expected results

Starting script:

```sql
DROP TABLE IF EXISTS shop_sales;
DROP TABLE IF EXISTS shop_products;
DROP TABLE IF EXISTS shop_customers;
DROP TABLE IF EXISTS legacy_sales_archive;
DROP TABLE IF EXISTS legacy_sales;
CREATE TABLE legacy_sales (sale_id INTEGER PRIMARY KEY, customer_email TEXT NOT NULL, customer_name TEXT NOT NULL, sku TEXT NOT NULL, product_name TEXT NOT NULL, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL);
INSERT INTO legacy_sales (sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents) VALUES (1, 'mara@example.com', 'Mara Sample', 'KIT-001', 'Tea kettle', 1, 3290), (2, 'mara@example.com', 'Mara Sample', 'KIT-002', 'Mug set', 2, 1890), (3, 'noel@example.com', 'Noel Demo', 'KIT-001', 'Tea kettle', 1, 3290), (4, 'otto@example.com', 'Otto Test', 'KIT-003', 'Bread bin', 1, 2590), (5, 'noel@example.com', 'Noel Demo', 'KIT-002', 'Mug set', 1, 1890);
```

Precondition checks, which must return no rows:

```sql
SELECT customer_email FROM legacy_sales GROUP BY customer_email HAVING COUNT(DISTINCT customer_name) > 1;
SELECT sku FROM legacy_sales GROUP BY sku HAVING COUNT(DISTINCT product_name) > 1;
```

After the three migrations:

```sql
SELECT (SELECT COUNT(*) FROM shop_customers) AS customers, (SELECT COUNT(*) FROM shop_products) AS products, (SELECT COUNT(*) FROM shop_sales) AS sales;
SELECT s.sale_id, c.email, c.name, p.sku, p.name, s.quantity, s.unit_price_cents FROM shop_sales AS s JOIN shop_customers AS c ON c.customer_id = s.customer_id JOIN shop_products AS p ON p.product_id = s.product_id EXCEPT SELECT sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents FROM legacy_sales_archive;
UPDATE shop_products SET name = 'Tea kettle 1.5 L' WHERE sku = 'KIT-001';
SELECT DISTINCT p.name FROM shop_sales AS s JOIN shop_products AS p ON p.product_id = s.product_id WHERE p.sku = 'KIT-001';
```

```text
3 | 3 | 5

(no rows)

Tea kettle 1.5 L
```

After the rollback, the first query returns 5 and the second fails because shop_sales no longer exists:

```sql
SELECT COUNT(*) AS sales FROM legacy_sales;
SELECT COUNT(*) FROM shop_sales;
```

## Validation

The migration passes when the counts are 3 customers, 3 products and 5 sales, the EXCEPT query returns no rows, so every original row can be rebuilt from the new tables, and a single UPDATE renames the kettle in every sale. The rollback passes when legacy_sales has its 5 rows again and selecting from shop_sales fails with no such table on SQLite or does not exist on PostgreSQL.

## Reference solution

Try the tasks before reading this. Run the migrations in order:

```sql
-- 001_create_tables.sql
CREATE TABLE shop_customers (customer_id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL);
CREATE TABLE shop_products (product_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, name TEXT NOT NULL);
CREATE TABLE shop_sales (sale_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES shop_customers (customer_id), product_id INTEGER NOT NULL REFERENCES shop_products (product_id), quantity INTEGER NOT NULL CHECK (quantity > 0), unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0));
```

```sql
-- 002_backfill.sql
INSERT INTO shop_customers (customer_id, email, name) SELECT ROW_NUMBER() OVER (ORDER BY customer_email), customer_email, customer_name FROM (SELECT DISTINCT customer_email, customer_name FROM legacy_sales) AS d;
INSERT INTO shop_products (product_id, sku, name) SELECT ROW_NUMBER() OVER (ORDER BY sku), sku, product_name FROM (SELECT DISTINCT sku, product_name FROM legacy_sales) AS d;
INSERT INTO shop_sales (sale_id, customer_id, product_id, quantity, unit_price_cents) SELECT s.sale_id, c.customer_id, p.product_id, s.quantity, s.unit_price_cents FROM legacy_sales AS s JOIN shop_customers AS c ON c.email = s.customer_email JOIN shop_products AS p ON p.sku = s.sku;
```

```sql
-- 003_archive_legacy.sql
ALTER TABLE legacy_sales RENAME TO legacy_sales_archive;
```

```sql
-- rollback.sql
ALTER TABLE legacy_sales_archive RENAME TO legacy_sales;
DROP TABLE shop_sales;
DROP TABLE shop_products;
DROP TABLE shop_customers;
```

## Rubric

- Lossless migration, 35%: counts match and the EXCEPT check is empty.
- Order and safety, 25%: preconditions run first, migrations are numbered, and the old table is archived rather than dropped.
- Rollback, 25%: the rollback restores the starting state exactly.
- Design, 15%: the new tables have keys, foreign keys and checks.

## Safety

Work only in your disposable practice database. Every table of the project is dropped first by the starting script. Never test a migration on data you cannot restore.

## Navigation

[Guide](../../README.md) · [Previous: Analytics with Window Functions](../window-analytics/README.md) · [Next: Query Performance Tuning](../query-performance-tuning/README.md)
