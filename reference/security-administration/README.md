# Security & Administration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare intent, syntax, effect and dialect support for 6 logical operations

## Scope

One entry per logical operation, with a Standard SQL form and SQLite and PostgreSQL variants. Examples run on the fictional practice dataset; similar syntax is never taken as proof of equivalent behaviour, and each difference is stated in a note.

Statuses:

- `standard`: Form defined by the SQL standard, shown as the conceptual baseline; not executed.
- `extension`: No standard form is claimed; each engine uses its own syntax.
- `verified`: Example run by scripts/m12_smoke.py on a fresh copy of the practice dataset, with the result shown.
- `documentary`: Syntax shown but not run by the reference checks; the evidence line names the lesson whose checks cover it, or none.
- `unsupported`: The engine has no direct equivalent; see the note.

Related lessons: [Roles and privileges](../../modules/m10/roles-privileges/README.md) · [Parameterized queries](../../modules/m10/parameterized-queries/README.md) · [SQL injection](../../modules/m10/sql-injection/README.md) · [Backup and restore](../../modules/m10/backup-restore/README.md) · [Tables, rows and columns](../../modules/m01/tables-rows-columns/README.md) · [SQL clients and tools](../../modules/m00/sql-clients/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Create a role · `m12.security-administration.create-role`

Create a database role that can own objects or receive privileges.

Effect: Changes roles or privileges; use only a disposable server. · Related lessons: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

**Standard SQL** · `standard`: `CREATE ROLE inventory_reader`

**SQLite** · `unsupported`. The engine has no direct equivalent; see the note.

**PostgreSQL** · `documentary`

```sql
CREATE ROLE inventory_reader NOLOGIN;
```

Evidence: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

Note: SQLite has no users or roles: access is controlled by file permissions and the application. The M10 roles session runs on a disposable PostgreSQL server in CI.

### Grant a privilege · `m12.security-administration.grant-privilege`

Allow a role to perform an action on an object, and nothing more.

Effect: Changes roles or privileges; use only a disposable server. · Related lessons: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

**Standard SQL** · `standard`: `GRANT SELECT ON products TO inventory_reader`

**SQLite** · `unsupported`. The engine has no direct equivalent; see the note.

**PostgreSQL** · `documentary`

```sql
GRANT SELECT ON products TO inventory_reader;
```

Evidence: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

Note: SQLite has no GRANT: restrict access with file permissions and a read-only connection. Grant the smallest privilege the application needs.

### Revoke a privilege · `m12.security-administration.revoke-privilege`

Remove a previously granted privilege from a role.

Effect: Changes roles or privileges; use only a disposable server. · Related lessons: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

**Standard SQL** · `standard`: `REVOKE SELECT ON products FROM inventory_reader`

**SQLite** · `unsupported`. The engine has no direct equivalent; see the note.

**PostgreSQL** · `documentary`

```sql
REVOKE SELECT ON products FROM inventory_reader;
```

Evidence: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

Note: SQLite has no REVOKE. In PostgreSQL, privileges granted to PUBLIC still apply after revoking them from one role.

### Parameterized statement · `m12.security-administration.parameterized-statement`

Send values separately from the SQL text so that input is never parsed as SQL.

Effect: Reads data only. · Related lessons: [Parameterized queries](../../modules/m10/parameterized-queries/README.md) · [SQL injection](../../modules/m10/sql-injection/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `documentary`

```sql
SELECT sku FROM products WHERE category_id = ?;
```

Evidence: [Python sqlite3 module (optional)](../../modules/m10/python-sqlite3/README.md)

**PostgreSQL** · `verified`

```sql
PREPARE ref_by_category (integer) AS SELECT sku FROM products WHERE category_id = $1 ORDER BY sku;
EXECUTE ref_by_category(4);
```

Result:

```text
STO-001
STO-002
STO-003
```

Note: Placeholders depend on the driver: Python sqlite3 uses ?, PostgreSQL uses $1 in PREPARE and drivers such as psycopg use %s. Never build SQL by concatenating input.

### Back up a database · `m12.security-administration.backup-copy`

Write a consistent copy of a database to a file you can restore later.

Effect: Writes a file outside the database; check the destination path first. · Related lessons: [Backup and restore](../../modules/m10/backup-restore/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `documentary`

```sql
VACUUM INTO 'inventory-backup.db';
```

Evidence: [Backup and restore](../../modules/m10/backup-restore/README.md)

**PostgreSQL** · `documentary`

```sql
pg_dump --format=custom --file=inventory.dump inventory_practice;
```

Evidence: none

Note: VACUUM INTO is SQL that the M10 checks run on a practice file. pg_dump is a client program, not SQL, and is documented without being executed. Store backups outside the repository.

### Inspect table columns · `m12.security-administration.inspect-columns`

List the columns of a table from the catalog instead of guessing them.

Effect: Reads data only. · Related lessons: [Tables, rows and columns](../../modules/m01/tables-rows-columns/README.md) · [SQL clients and tools](../../modules/m00/sql-clients/README.md)

**Standard SQL** · `standard`: `SELECT column_name FROM information_schema.columns WHERE table_name = 'products'`

**SQLite** · `verified`

```sql
SELECT count(*) FROM pragma_table_info('products');
```

Result:

```text
7
```

**PostgreSQL** · `verified`

```sql
SELECT count(*) FROM information_schema.columns WHERE table_name = 'products' AND table_schema = current_schema();
```

Result:

```text
7
```

Note: SQLite exposes table metadata through PRAGMA table_info; PostgreSQL implements the standard information_schema.

## Navigation

[Guide](../../README.md) · [Previous: Indexes & Performance](../indexes-performance/README.md)
