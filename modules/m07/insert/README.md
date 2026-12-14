# INSERT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Insert single and multiple rows with explicit column lists

## Prerequisites

[NOT NULL and DEFAULT](../../m06/not-null-default/README.md) and [Declaring primary and foreign keys](../../m06/key-constraints/README.md).

## Concepts

INSERT adds rows. Always name the target columns: INSERT INTO table (columns) VALUES (values). The list documents intent, keeps working when columns are added, and lets omitted columns take their defaults. Without it, values are matched to the columns by position, which breaks silently or loudly when the table changes. One VALUES clause can hold several rows, separated by commas, and INSERT ... SELECT inserts the rows a query returns.

Every insert must satisfy the table's constraints: NOT NULL, UNIQUE, CHECK and foreign keys. A row that breaks one is rejected, and the statement changes nothing.

From this module on, examples change the dataset tables. Each one runs inside BEGIN and ROLLBACK, so you can see the change and then undo it; the next lessons explain transactions in detail. Statements that are expected to fail run on their own, because a failure changes nothing.

## Examples

One row, then two rows in one statement, inside a transaction that is rolled back:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SELECT category_id, name FROM categories WHERE category_id = 5;
INSERT INTO customers (customer_id, name, email) VALUES (6, 'Felipe Trial', 'felipe@example.com'), (7, 'Gina Draft', 'gina@example.com');
SELECT COUNT(*) AS customers FROM customers;
ROLLBACK;
```

A product whose supplier comes from a query:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) SELECT 13, 'LGT-001', 'Desk lamp', 5, supplier_id, 2590 FROM suppliers WHERE name = 'Atlas Parts Co.';
SELECT sku, supplier_id, active FROM products WHERE product_id = 13;
ROLLBACK;
```

No column list, a duplicate category name and a missing category:

```sql
INSERT INTO categories VALUES ('Lighting');
INSERT INTO categories (category_id, name) VALUES (5, 'Cables');
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
```

## Expected results

Inside the transaction, category 5 is Lighting and the customer count is 7. The inserted product returns LGT-001, supplier 1 and active 1, which came from the column default. After ROLLBACK the dataset is unchanged. Without a column list, SQLite reports table categories has 2 columns but 1 values were supplied, and PostgreSQL tries to put Lighting into category_id: invalid input syntax for type integer: "Lighting". The duplicate name fails with UNIQUE constraint failed: categories.name or duplicate key value violates unique constraint. The product for the missing category 5 fails with FOREIGN KEY constraint failed or violates foreign key constraint.

## Common errors

Omitting the column list. Listing columns and values in different orders. Inserting children before their parents. Choosing keys by hand that collide with existing rows.

## Safety

Run these examples on a disposable database, and keep them inside BEGIN and ROLLBACK while you practise. In SQLite, turn on PRAGMA foreign_keys = ON first, or the missing-parent example will be accepted.

## Guided activity

Inside a transaction, add a warehouse WH-E named East Hub and a receipt of 10 units of STO-002 into it. Check both rows, then roll back and confirm they are gone.

## Summary

INSERT with an explicit column list adds one or many rows, or the result of a query; constraints reject invalid rows.

## Navigation

[Guide](../../../README.md) · [Next: UPDATE](../update/README.md)
