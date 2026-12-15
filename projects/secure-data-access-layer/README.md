# Secure Data Access Layer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build a parameterized data access layer with least-privilege roles

## Prerequisites

[Parameterized queries](../../modules/m10/parameterized-queries/README.md) · [Roles and privileges](../../modules/m10/roles-privileges/README.md).

## Scenario

An application needs to look up customers, list products and record sales without ever exposing SQL injection or more privileges than necessary. You will write a small data access module in Python with the standard library only, test it against injection attempts, and design PostgreSQL roles that give the reporting and writing parts of the application only what they need.

## Tasks

1. Write inventory_access.py with a read-only connection, a writer connection with foreign keys on, a customer lookup with a placeholder, a product list whose sort column comes from an allowlist, and a sale recorder that validates its input and uses a transaction.
2. Write access_demo.py to exercise the module with normal input, an injection payload, unsupported sort keys, a write through the read-only connection and a sale with an unknown warehouse.
3. On PostgreSQL, create inventory_app_reader and inventory_app_writer, grant each only what it needs, and test them with SET ROLE inside a transaction that is rolled back.

## Expected results

Run the demo from the folder that holds inventory-practice.db and the two files:

```sh
python3 access_demo.py
```

```text
(1, 'Ana Example')
None
[('OFF-001', 450), ('OFF-002', 790), ('OFF-003', 2490)]
rejected: unsupported sort key: 'name'
rejected: unsupported sort key: 'sku; DROP TABLE products'
reader refused: attempt to write a readonly database
writer refused: FOREIGN KEY constraint failed
46
```

The PostgreSQL roles, tested in psql, which continues after errors by default:

```sql
-- PostgreSQL
BEGIN;
CREATE ROLE inventory_app_reader NOLOGIN;
CREATE ROLE inventory_app_writer NOLOGIN;
GRANT SELECT ON products, categories TO inventory_app_reader;
GRANT SELECT (customer_id, name, email) ON customers TO inventory_app_reader;
GRANT inventory_app_reader TO inventory_app_writer;
GRANT INSERT ON stock_movements TO inventory_app_writer;
GRANT inventory_app_writer TO CURRENT_USER;
SET ROLE inventory_app_reader;
SELECT customer_id, name FROM customers WHERE email = 'ana@example.com';
SAVEPOINT reader_checks;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-02', -2, 'sale');
ROLLBACK TO SAVEPOINT reader_checks;
SELECT * FROM orders;
ROLLBACK TO SAVEPOINT reader_checks;
RESET ROLE;
SET ROLE inventory_app_writer;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-02', -2, 'sale');
SELECT COUNT(*) AS products FROM products;
SAVEPOINT writer_checks;
DELETE FROM stock_movements WHERE movement_id = 21;
ROLLBACK TO SAVEPOINT writer_checks;
RESET ROLE;
ROLLBACK;
```

## Validation

The module passes when the demo prints exactly the output above: the payload finds no customer, unsupported sort keys are rejected before any SQL is built, the read-only connection refuses to write, the sale with warehouse 9 is rolled back, and the stock of product 1 ends at 46 after the valid sale of 2 units. The roles pass when the reader finds Ana but may not insert movements or read orders, the writer inserts a movement and counts 12 products through the reader role but may not delete, and the final ROLLBACK removes both roles.

## Reference solution

Try the tasks before reading this. inventory_access.py:

```python
import sqlite3

SORT_COLUMNS = {"sku": "sku", "price": "unit_price_cents"}
INSERT_SALE = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, 'sale')"
)


def connect_reader(path):
    return sqlite3.connect("file:" + path + "?mode=ro", uri=True)


def connect_writer(path):
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def find_customer(connection, email):
    return connection.execute(
        "SELECT customer_id, name FROM customers WHERE email = ?", (email,)
    ).fetchone()


def list_products(connection, category_id, sort_key="sku"):
    if sort_key not in SORT_COLUMNS:
        raise ValueError("unsupported sort key: " + repr(sort_key))
    query = (
        "SELECT sku, unit_price_cents FROM products WHERE category_id = ? AND active = 1 ORDER BY "
        + SORT_COLUMNS[sort_key]
    )
    return connection.execute(query, (category_id,)).fetchall()


def record_sale(connection, movement_id, product_id, warehouse_id, moved_on, quantity):
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    with connection:
        connection.execute(INSERT_SALE, (movement_id, product_id, warehouse_id, moved_on, -quantity))
```

access_demo.py:

```python
import sqlite3

import inventory_access as access

reader = access.connect_reader("inventory-practice.db")
print(access.find_customer(reader, "ana@example.com"))
print(access.find_customer(reader, "' OR '1' = '1"))
print(access.list_products(reader, 3, "price"))
for bad_key in ("name", "sku; DROP TABLE products"):
    try:
        access.list_products(reader, 3, bad_key)
    except ValueError as error:
        print("rejected:", error)
try:
    access.record_sale(reader, 21, 1, 1, "2026-02-02", 1)
except sqlite3.OperationalError as error:
    print("reader refused:", error)
reader.close()

writer = access.connect_writer("inventory-practice.db")
access.record_sale(writer, 21, 1, 1, "2026-02-02", 2)
try:
    access.record_sale(writer, 22, 1, 9, "2026-02-02", 1)
except sqlite3.IntegrityError as error:
    print("writer refused:", error)
print(writer.execute("SELECT SUM(quantity) FROM stock_movements WHERE product_id = 1").fetchone()[0])
writer.close()
```

## Rubric

- Injection safety, 35%: every value is a parameter, and every identifier comes from an allowlist.
- Least privilege, 30%: the reader cannot write, the writer cannot delete, and grants are made to roles rather than to people.
- Transactions and errors, 20%: failed writes leave no trace and raise clear errors.
- Tests, 15%: the demo covers normal input, attacks and refusals.

## Safety

Work only in your disposable practice database. The demo records one sale in inventory-practice.db, so reload the dataset afterwards; the roles exist only inside a rolled-back transaction. Never weaken privileges on a shared server.

## Navigation

[Guide](../../README.md) · [Previous: Query Performance Tuning](../query-performance-tuning/README.md)
