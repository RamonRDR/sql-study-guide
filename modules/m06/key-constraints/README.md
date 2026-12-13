# Declaring primary and foreign keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Declare keys and ON DELETE/ON UPDATE actions, enabling foreign key enforcement in SQLite

## Prerequisites

[Primary keys](../../m01/primary-keys/README.md), [Foreign keys and relationships](../../m01/foreign-keys/README.md) and [UNIQUE and CHECK constraints](../unique-and-check/README.md).

## Concepts

A PRIMARY KEY identifies each row: its columns are unique and, in practice, required. A key may combine several columns, such as an order and a line number. A FOREIGN KEY, written with REFERENCES, requires each value to exist in the referenced key of another table.

ON DELETE and ON UPDATE choose what happens to child rows when the parent row changes. NO ACTION, the default, and RESTRICT reject the change while children exist. CASCADE deletes or updates the children too. SET NULL and SET DEFAULT reset the child column.

SQLite parses foreign keys but enforces them only after PRAGMA foreign_keys = ON, which applies to the current connection and must be run each time you connect. The smoke tests run with it enabled; check yours with PRAGMA foreign_keys, which returns 1 when enforcement is on. In SQLite a foreign key must reference a table in the same database, so this lesson's temporary tables reference each other, never the dataset tables. PostgreSQL always enforces foreign keys.

## Examples

SQLite only, turn enforcement on and check it:

```sql
PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;
```

A parent table and a child table with a composite key and ON DELETE CASCADE:

```sql
DROP TABLE IF EXISTS draft_payments;
DROP TABLE IF EXISTS draft_lines;
DROP TABLE IF EXISTS draft_orders;
CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL);
CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id) ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no));
INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'), (2, 1, 'STO-001');
```

A duplicate composite key, and a line for an order that does not exist:

```sql
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 2, 'TOL-001');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (3, 1, 'CAB-002');
```

Deleting a parent cascades to its lines:

```sql
DELETE FROM draft_orders WHERE draft_order_id = 1;
SELECT draft_order_id, line_no, sku FROM draft_lines ORDER BY draft_order_id, line_no;
```

A payments table with the default action blocks the deletion of its order (rerun the setup first):

```sql
DROP TABLE IF EXISTS draft_payments;
DROP TABLE IF EXISTS draft_lines;
DROP TABLE IF EXISTS draft_orders;
CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL);
CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id) ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no));
INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'), (2, 1, 'STO-001');
CREATE TEMP TABLE draft_payments (payment_id INTEGER PRIMARY KEY, draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id), amount_cents INTEGER NOT NULL);
INSERT INTO draft_payments (payment_id, draft_order_id, amount_cents) VALUES (1, 2, 5000);
DELETE FROM draft_orders WHERE draft_order_id = 2;
```

## Expected results

PRAGMA foreign_keys returns 1. The duplicate line (1, 2) fails: SQLite reports UNIQUE constraint failed: draft_lines.draft_order_id, draft_lines.line_no and PostgreSQL reports duplicate key value violates unique constraint. The line for order 3 fails with FOREIGN KEY constraint failed in SQLite and violates foreign key constraint in PostgreSQL. After deleting order 1, only line (2, 1, STO-001) remains. Deleting order 2 while a payment references it fails with the same foreign key errors.

## Common errors

Forgetting PRAGMA foreign_keys = ON in SQLite and believing the keys are enforced. Using CASCADE where history must be kept. Referencing a column that is not a primary key or unique. Dropping and recreating tables in the wrong order, parents before children.

## Safety

CASCADE deletes rows you did not name. Use it only when the child rows have no meaning without the parent, and test it on a disposable copy first. In this lesson it touches only temporary tables.

## Guided activity

Change draft_lines so that deleting an order sets draft_order_id to NULL instead of cascading, and explain why that conflicts with the composite primary key. Then design a draft_shipments table that references draft_orders with ON DELETE RESTRICT.

## Summary

Primary keys identify rows and foreign keys protect references; ON DELETE chooses between blocking and propagating changes, and SQLite enforces foreign keys only with PRAGMA foreign_keys = ON.

## Navigation

[Guide](../../../README.md) · [Previous: UNIQUE and CHECK constraints](../unique-and-check/README.md) · [Next: ALTER TABLE](../alter-table/README.md)
