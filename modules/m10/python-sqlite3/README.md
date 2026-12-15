# Python sqlite3 module (optional)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Connect, query and manage transactions with Python's sqlite3 module

## Prerequisites

[Parameterized queries](../parameterized-queries/README.md) · [Transactions and ACID](../../m07/transactions/README.md).

## Concepts

Python ships with the sqlite3 module, so a program can use the practice database without installing anything. sqlite3.connect opens a file and returns a connection; execute runs one statement and returns a cursor; fetchone, fetchmany and fetchall read rows as tuples, and a cursor can also be used directly in a for loop. Setting row_factory to sqlite3.Row gives rows that can be read by column name. executemany runs one statement for each set of parameters.

By default, the module opens a transaction implicitly before INSERT, UPDATE and DELETE, and nothing is saved until commit. Using the connection in a with block commits when the block ends normally and rolls back when an exception leaves it, which gives the atomic behaviour of the transactions lesson with very little code. The with block does not close the connection; call close when you are done. Python 3.12 added an autocommit attribute for finer control, but the default behaviour shown here works on every supported version.

Foreign keys are off by default in each new SQLite connection, so a program that relies on them must run PRAGMA foreign_keys = ON after connecting, just like the command-line shell.

## Examples

Run these programs from the folder that holds inventory-practice.db. Read rows by column name:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
connection.row_factory = sqlite3.Row
cursor = connection.execute(
    "SELECT sku, unit_price_cents FROM products WHERE category_id = ? ORDER BY sku",
    (3,),
)
for row in cursor:
    print(row["sku"], row["unit_price_cents"])
connection.close()
```

```text
OFF-001 450
OFF-002 790
OFF-003 2490
```

Read rows in steps:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
cursor = connection.execute("SELECT sku FROM products WHERE active = ? ORDER BY sku", (1,))
print(cursor.fetchone())
print(cursor.fetchmany(2))
print(len(cursor.fetchall()), "more")
connection.close()
```

```text
('CAB-001',)
[('CAB-002',), ('CAB-003',)]
8 more
```

A transfer whose second movement points to a missing warehouse:

```python
import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 9, "2026-02-01", 5, "adjustment"),
]
try:
    with connection:
        connection.executemany(INSERT_MOVEMENT, transfer)
except sqlite3.IntegrityError as error:
    print("rolled back:", error)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
```

```text
rolled back: FOREIGN KEY constraint failed
20 movements
```

The same transfer with a valid warehouse:

```python
import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 2, "2026-02-01", 5, "adjustment"),
]
with connection:
    connection.executemany(INSERT_MOVEMENT, transfer)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
```

```text
22 movements
```

## Expected results

The first program prints the three office products with their prices. The second prints CAB-001 as a tuple, then CAB-002 and CAB-003, then 8 more for the remaining active products. The failed transfer prints rolled back: FOREIGN KEY constraint failed and 20 movements, because the with block rolled back the first movement too. The valid transfer commits both movements, and the count becomes 22.

## Common errors

Forgetting commit, or the with block, and losing changes when the program ends. Expecting the with block to close the connection. Leaving foreign keys off. Building SQL with string formatting instead of placeholders.

## Safety

The last program changes inventory-practice.db. Reload the dataset afterwards, or work on a copy of the file.

## Guided activity

Write a program that raises the price of one product chosen by SKU, using a placeholder and a with block, prints the number of changed rows from the cursor's rowcount, and then prints the new price.

## Summary

The sqlite3 module connects, queries with placeholders and wraps changes in transactions with a with block, using only the standard library.

## Navigation

[Guide](../../../README.md) · [Previous: Parameterized queries](../parameterized-queries/README.md) · [Next: Scripting with psql](../psql-scripting/README.md)
