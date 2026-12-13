# Schema migration basics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write ordered, reversible migration scripts and record schema versions

## Prerequisites

[ALTER TABLE](../alter-table/README.md) and [Dropping objects safely](../dropping-safely/README.md).

## Concepts

A migration is a numbered script that moves a schema from one version to the next. Applying the scripts in order rebuilds the same schema on any database: a developer laptop, a test server or production. Each migration has an up part, which makes the change, and, where possible, a down part, which reverts it.

Record what has been applied in a version table, such as schema_migrations with a primary key on version. Insert the version in the same transaction as the change; both engines support transactional DDL, so ROLLBACK undoes the change and the record together. Stop at the first error and run ROLLBACK yourself. PostgreSQL refuses to commit a transaction after an error, and its COMMIT then rolls back; SQLite undoes only the failing statement and keeps the transaction open, so a COMMIT would keep the successful statements, for example a new column without its version record. The primary key makes a second application of the same version fail instead of silently changing the schema twice.

Keep migrations small, never edit one that has already been applied elsewhere, and add a new one instead. Some changes are not reversible: a down migration cannot recover the data of a dropped column.

## Examples

Migration 1 creates the version table and a supplier_notes table. The first two statements only reset this practice; a real migration never drops the version table:

```sql
BEGIN;
DROP TABLE IF EXISTS schema_migrations;
DROP TABLE IF EXISTS supplier_notes;
CREATE TEMP TABLE schema_migrations (version INTEGER PRIMARY KEY, description TEXT NOT NULL);
CREATE TEMP TABLE supplier_notes (note_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, note TEXT NOT NULL);
INSERT INTO schema_migrations (version, description) VALUES (1, 'create supplier_notes');
COMMIT;
```

Migration 2, up: add a column and record the version:

```sql
BEGIN;
ALTER TABLE supplier_notes ADD COLUMN reviewed INTEGER NOT NULL DEFAULT 0;
INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed');
COMMIT;
```

Check the recorded versions:

```sql
SELECT version, description FROM schema_migrations ORDER BY version;
SELECT MAX(version) AS current_version FROM schema_migrations;
```

SQLite, list the columns of the temporary table:

```sql
SELECT name FROM pragma_table_info('supplier_notes', 'temp') ORDER BY cid;
```

PostgreSQL, list the same columns:

```sql
SELECT column_name FROM information_schema.columns WHERE table_name = 'supplier_notes' ORDER BY ordinal_position;
```

Recording migration 2 again:

```sql
INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed');
```

Migration 2, down: remove the column and the record, then check again with the column queries above:

```sql
BEGIN;
ALTER TABLE supplier_notes DROP COLUMN reviewed;
DELETE FROM schema_migrations WHERE version = 2;
COMMIT;
SELECT version, description FROM schema_migrations ORDER BY version;
```

## Expected results

After migration 2, schema_migrations lists 1 create supplier_notes and 2 add supplier_notes.reviewed, and the current version is 2. The column lists are note_id, supplier_id, note and reviewed in both engines. Recording version 2 again fails: SQLite reports UNIQUE constraint failed: schema_migrations.version and PostgreSQL reports duplicate key value violates unique constraint. After the down migration only version 1 remains, and the columns are note_id, supplier_id and note.

## Common errors

Applying migrations by hand in a different order on each database. Editing a migration that has already run. Recording the version outside the transaction that makes the change. Running COMMIT in SQLite after a statement of the migration failed. Writing a down migration that claims to restore data it cannot recover.

## Safety

Apply migrations to a disposable copy before any shared database, and keep a backup. These examples use temporary tables only; the version table and supplier_notes disappear with the connection.

## Guided activity

Write migration 3, which adds a required priority column to supplier_notes with a default of 3 and a CHECK between 1 and 5. Write its up and down parts, apply and revert it, and check schema_migrations and the columns after each step.

## Summary

Migrations are ordered, small scripts recorded in a version table and applied in transactions; write a down part when the change can be reverted.

## Navigation

[Guide](../../../README.md) · [Previous: Generated columns](../generated-columns/README.md)
