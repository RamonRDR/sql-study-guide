# Constraints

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

Related lessons: [Primary keys](../../modules/m01/primary-keys/README.md) · [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md) · [Foreign keys and relationships](../../modules/m01/foreign-keys/README.md) · [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md) · [NOT NULL and DEFAULT](../../modules/m06/not-null-default/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Primary key · `m12.constraints.primary-key`

Identify each row uniquely; a duplicate key is rejected.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [Primary keys](../../modules/m01/primary-keys/README.md) · [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md)

**Standard SQL** · `standard`: `id INTEGER PRIMARY KEY`

**SQLite** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicate');
```

Expected error containing: `UNIQUE constraint failed: categories.category_id`

**PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicate');
```

Expected error containing: `duplicate key value violates unique constraint`

Note: In SQLite, a primary key column other than INTEGER PRIMARY KEY accepts NULL unless it is also declared NOT NULL.

### Foreign key · `m12.constraints.foreign-key`

Require a referenced row to exist; an orphan reference is rejected.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [Foreign keys and relationships](../../modules/m01/foreign-keys/README.md) · [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md)

**Standard SQL** · `standard`: `category_id INTEGER REFERENCES categories (category_id)`

**SQLite** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (99, 'BAD-001', 'Orphan', 99, 1, 100);
```

Expected error containing: `FOREIGN KEY constraint failed`

**PostgreSQL** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (99, 'BAD-001', 'Orphan', 99, 1, 100);
```

Expected error containing: `violates foreign key constraint`

Note: SQLite enforces foreign keys only after PRAGMA foreign_keys = ON on each connection; the checks here turn it on.

### Unique constraint · `m12.constraints.unique`

Reject a second row with the same value in a unique column.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

**Standard SQL** · `standard`: `email VARCHAR(200) NOT NULL UNIQUE`

**SQLite** · `verified`

```sql
INSERT INTO customers (customer_id, name, email) VALUES (9, 'Copy', 'ana@example.com');
```

Expected error containing: `UNIQUE constraint failed: customers.email`

**PostgreSQL** · `verified`

```sql
INSERT INTO customers (customer_id, name, email) VALUES (9, 'Copy', 'ana@example.com');
```

Expected error containing: `duplicate key value violates unique constraint`

### Check constraint · `m12.constraints.check`

Reject a row for which a condition is false.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

**Standard SQL** · `standard`: `price INTEGER CHECK (price >= 0)`

**SQLite** · `verified`

```sql
UPDATE products SET unit_price_cents = -1 WHERE product_id = 1;
```

Expected error containing: `CHECK constraint failed`

**PostgreSQL** · `verified`

```sql
UPDATE products SET unit_price_cents = -1 WHERE product_id = 1;
```

Expected error containing: `violates check constraint`

Note: A CHECK whose condition evaluates to NULL passes on both engines.

### Not null · `m12.constraints.not-null`

Reject a missing value in a required column.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [NOT NULL and DEFAULT](../../modules/m06/not-null-default/README.md)

**Standard SQL** · `standard`: `name VARCHAR(100) NOT NULL`

**SQLite** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (9, NULL);
```

Expected error containing: `NOT NULL constraint failed: categories.name`

**PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (9, NULL);
```

Expected error containing: `violates not-null constraint`

### Default value · `m12.constraints.default-value`

Fill an omitted column with its declared default.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [NOT NULL and DEFAULT](../../modules/m06/not-null-default/README.md)

**Standard SQL** · `standard`: `active INTEGER DEFAULT 1 NOT NULL`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'STO-004', 'Bin lid', 4, 1, 390);
SELECT active FROM products WHERE product_id = 13;
```

Result:

```text
1
```

## Navigation

[Guide](../../README.md) · [Previous: Data Definition](../data-definition/README.md) · [Next: Modification & Transactions](../modification-transactions/README.md)
