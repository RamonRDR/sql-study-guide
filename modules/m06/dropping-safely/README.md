# Dropping objects safely

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use DROP with IF EXISTS on disposable databases and explain irreversible effects

## Prerequisites

[ALTER TABLE](../alter-table/README.md) and [Declaring primary and foreign keys](../key-constraints/README.md).

## Concepts

DROP TABLE and DROP VIEW remove an object and, for a table, all its rows. There is no undo outside a transaction or a backup. IF EXISTS turns a missing object into a no-op instead of an error, which makes setup scripts rerunnable; without it the statement fails.

Dependencies are handled differently. PostgreSQL refuses to drop a table that a view or a foreign key depends on, unless you add CASCADE, which also drops the dependent views and constraints. SQLite drops the table and leaves dependent views behind; they fail the next time you query them. When foreign keys are enabled, SQLite first deletes every row of the dropped table, so a child row that still references it with the default action makes the DROP fail.

Both engines support transactional DDL: a DROP inside BEGIN can still be undone with ROLLBACK. Use that, and list exactly what you drop.

## Examples

IF EXISTS against a missing table, then the same DROP without it:

```sql
DROP TABLE IF EXISTS ghost_table;
DROP TABLE ghost_table;
```

A view over a practice table. SQLite drops the table and breaks the view; PostgreSQL refuses the DROP:

```sql
DROP VIEW IF EXISTS draft_prices;
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
CREATE TEMP VIEW draft_prices AS SELECT sku, unit_price_cents FROM draft_products;
DROP TABLE draft_products;
SELECT sku FROM draft_prices;
```

Remove the broken view before you continue, so later lessons keep working in the same connection. In PostgreSQL the view still exists and is removed too:

```sql
DROP VIEW IF EXISTS draft_prices;
```

PostgreSQL only, CASCADE removes the view too (rerun the view setup first):

```sql
DROP TABLE draft_products CASCADE;
SELECT COUNT(*) AS remaining_views FROM pg_views WHERE viewname = 'draft_prices';
```

Dropping a parent that payments still reference:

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
DROP TABLE draft_orders;
```

## Expected results

DROP TABLE IF EXISTS ghost_table succeeds without output. Without IF EXISTS, SQLite reports no such table: ghost_table and PostgreSQL reports table "ghost_table" does not exist. SQLite drops draft_products and the next SELECT from draft_prices fails with no such table; PostgreSQL stops at the DROP with cannot drop table draft_products because other objects depend on it. After DROP ... CASCADE, PostgreSQL counts 0 views named draft_prices. Dropping draft_orders fails in both engines: SQLite with FOREIGN KEY constraint failed and PostgreSQL because other objects depend on it.

## Common errors

Running DROP on the wrong connection or database. Using CASCADE without listing what it removes. Assuming SQLite protects dependent views. Relying on IF EXISTS to hide a typo in the table name.

## Safety

Never practise DROP on a database you care about. Run these examples only on a disposable database, keep a backup before any real drop, and prefer BEGIN ... ROLLBACK while you check the effect.

## Guided activity

Inside BEGIN, drop draft_lines, confirm that the table is gone, and then run ROLLBACK and confirm that it is back. Explain why this works in PostgreSQL and SQLite but would not in every database system.

## Summary

DROP removes objects and data irreversibly outside a transaction; IF EXISTS makes scripts rerunnable, and the engines treat dependent views and foreign keys differently.

## Navigation

[Guide](../../../README.md) · [Previous: ALTER TABLE](../alter-table/README.md) · [Next: Views](../views/README.md)
