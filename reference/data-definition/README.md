# Data Definition

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare intent, syntax, effect and dialect support for 10 logical operations

## Scope

One entry per logical operation, with a Standard SQL form and SQLite and PostgreSQL variants. Examples run on the fictional practice dataset; similar syntax is never taken as proof of equivalent behaviour, and each difference is stated in a note.

Statuses:

- `standard`: Form defined by the SQL standard, shown as the conceptual baseline; not executed.
- `extension`: No standard form is claimed; each engine uses its own syntax.
- `verified`: Example run by scripts/m12_smoke.py on a fresh copy of the practice dataset, with the result shown.
- `documentary`: Syntax shown but not run by the reference checks; the evidence line names the lesson whose checks cover it, or none.
- `unsupported`: The engine has no direct equivalent; see the note.

Related lessons: [CREATE TABLE](../../modules/m06/create-table/README.md) · [Schema migration basics](../../modules/m06/schema-migrations/README.md) · [ALTER TABLE](../../modules/m06/alter-table/README.md) · [Dropping objects safely](../../modules/m06/dropping-safely/README.md) · [Views](../../modules/m06/views/README.md) · [Generated columns](../../modules/m06/generated-columns/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Create a table · `m12.data-definition.create-table`

Define a table with typed columns and a primary key.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [CREATE TABLE](../../modules/m06/create-table/README.md)

**Standard SQL** · `standard`: `CREATE TABLE name (id INTEGER PRIMARY KEY, body VARCHAR(200) NOT NULL)`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_notes (note_id INTEGER PRIMARY KEY, body TEXT NOT NULL);
INSERT INTO ref_notes (note_id, body) VALUES (1, 'first');
SELECT note_id, body FROM ref_notes;
```

Result:

```text
1 | first
```

Note: SQLite applies type affinity and accepts most type names; PostgreSQL enforces the declared types.

### Create a table if missing · `m12.data-definition.create-table-if-missing`

Skip creation without error when the table already exists; the existing definition is kept as it is.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [CREATE TABLE](../../modules/m06/create-table/README.md) · [Schema migration basics](../../modules/m06/schema-migrations/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE IF NOT EXISTS categories (category_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
SELECT count(*) FROM categories;
```

Result:

```text
4
```

Note: IF NOT EXISTS checks only the name: a different existing definition is not reported.

### Add a column · `m12.data-definition.add-column`

Add a column to an existing table; existing rows receive the default.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [ALTER TABLE](../../modules/m06/alter-table/README.md)

**Standard SQL** · `standard`: `ALTER TABLE name ADD COLUMN label VARCHAR(40) DEFAULT 'unlabeled' NOT NULL`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY);
INSERT INTO ref_bins (bin_id) VALUES (1);
ALTER TABLE ref_bins ADD COLUMN label TEXT NOT NULL DEFAULT 'unlabeled';
SELECT bin_id, label FROM ref_bins;
```

Result:

```text
1 | unlabeled
```

Note: SQLite requires a non-NULL default when adding a NOT NULL column.

### Rename a column · `m12.data-definition.rename-column`

Change a column name; queries and views that use the old name must be updated.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [ALTER TABLE](../../modules/m06/alter-table/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY, label TEXT);
INSERT INTO ref_bins (bin_id, label) VALUES (1, 'A');
ALTER TABLE ref_bins RENAME COLUMN label TO tag;
SELECT tag FROM ref_bins;
```

Result:

```text
A
```

### Rename a table · `m12.data-definition.rename-table`

Change a table name while keeping its rows.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [ALTER TABLE](../../modules/m06/alter-table/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY);
INSERT INTO ref_bins (bin_id) VALUES (1);
ALTER TABLE ref_bins RENAME TO ref_boxes;
SELECT count(*) FROM ref_boxes;
```

Result:

```text
1
```

### Drop a column · `m12.data-definition.drop-column`

Remove a column and its data from a table.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [ALTER TABLE](../../modules/m06/alter-table/README.md) · [Dropping objects safely](../../modules/m06/dropping-safely/README.md)

**Standard SQL** · `standard`: `ALTER TABLE name DROP COLUMN legacy RESTRICT`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY, legacy TEXT, label TEXT);
INSERT INTO ref_bins (bin_id, legacy, label) VALUES (1, 'old', 'A');
ALTER TABLE ref_bins DROP COLUMN legacy;
SELECT * FROM ref_bins;
```

Result:

```text
1 | A
```

Note: SQLite supports DROP COLUMN since 3.35 and refuses it for columns used by keys, indexes or constraints.

### Drop a table if it exists · `m12.data-definition.drop-table-if-exists`

Remove a table without an error when it is already gone; this deletes its data.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [Dropping objects safely](../../modules/m06/dropping-safely/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `verified`

```sql
CREATE TABLE ref_tmp (x INTEGER);
DROP TABLE IF EXISTS ref_tmp;
DROP TABLE IF EXISTS ref_tmp;
SELECT count(*) FROM sqlite_schema WHERE name = 'ref_tmp';
```

Result:

```text
0
```

**PostgreSQL** · `verified`

```sql
CREATE TABLE ref_tmp (x INTEGER);
DROP TABLE IF EXISTS ref_tmp;
DROP TABLE IF EXISTS ref_tmp;
SELECT to_regclass('ref_tmp') IS NULL;
```

Result:

```text
t
```

Note: The check differs: SQLite lists objects in sqlite_schema, PostgreSQL resolves names with to_regclass.

### Create a view · `m12.data-definition.create-view`

Save a query under a name and select from it like a table.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [Views](../../modules/m06/views/README.md)

**Standard SQL** · `standard`: `CREATE VIEW name AS SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE VIEW ref_active_products AS SELECT sku FROM products WHERE active = 1;
SELECT count(*) FROM ref_active_products;
```

Result:

```text
11
```

### Drop a view · `m12.data-definition.drop-view`

Remove a view; the underlying tables and rows are not touched.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [Views](../../modules/m06/views/README.md) · [Dropping objects safely](../../modules/m06/dropping-safely/README.md)

**Standard SQL** · `standard`: `DROP VIEW name RESTRICT`

**SQLite** · `verified`

```sql
CREATE VIEW ref_view AS SELECT sku FROM products;
DROP VIEW ref_view;
SELECT * FROM ref_view;
```

Expected error containing: `no such table: ref_view`

**PostgreSQL** · `verified`

```sql
CREATE VIEW ref_view AS SELECT sku FROM products;
DROP VIEW ref_view;
SELECT * FROM ref_view;
```

Expected error containing: `relation "ref_view" does not exist`

### Generated column · `m12.data-definition.generated-column`

Derive a column from other columns of the same row; it cannot be written directly.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [Generated columns](../../modules/m06/generated-columns/README.md)

**Standard SQL** · `standard`: `total INTEGER GENERATED ALWAYS AS (qty * price)`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_lines (qty INTEGER NOT NULL, price INTEGER NOT NULL, total INTEGER GENERATED ALWAYS AS (qty * price) STORED);
INSERT INTO ref_lines (qty, price) VALUES (3, 250);
SELECT total FROM ref_lines;
```

Result:

```text
750
```

Note: SQLite supports generated columns since 3.31, VIRTUAL by default. PostgreSQL 16 requires STORED, so the example uses STORED on both.

## Navigation

[Guide](../../README.md) · [Previous: Window Functions](../window-functions/README.md) · [Next: Constraints](../constraints/README.md)
