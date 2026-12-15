# Indexes & Performance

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

Related lessons: [B-tree indexes](../../modules/m09/btree-indexes/README.md) · [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md) · [Composite and covering indexes](../../modules/m09/composite-indexes/README.md) · [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md) · [Reading execution plans](../../modules/m09/execution-plans/README.md) · [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Create an index · `m12.indexes-performance.create-index`

Speed up lookups on a column; results stay the same, only the access path changes.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [B-tree indexes](../../modules/m09/btree-indexes/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_orders_customer ON orders (customer_id);
SELECT count(*) FROM orders WHERE customer_id = 1;
```

Result:

```text
2
```

Note: The SQL standard does not define indexes; both engines use CREATE INDEX. Plans are checked in M09, not here.

### Unique index · `m12.indexes-performance.unique-index`

Index a column and reject duplicate values at the same time.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [B-tree indexes](../../modules/m09/btree-indexes/README.md) · [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `verified`

```sql
CREATE UNIQUE INDEX ref_idx_warehouse_name ON warehouses (name);
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-X', 'North Hub');
```

Expected error containing: `UNIQUE constraint failed: warehouses.name`

**PostgreSQL** · `verified`

```sql
CREATE UNIQUE INDEX ref_idx_warehouse_name ON warehouses (name);
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-X', 'North Hub');
```

Expected error containing: `duplicate key value violates unique constraint`

### Composite index · `m12.indexes-performance.composite-index`

Index several columns in a chosen order; the leading column matters most.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [Composite and covering indexes](../../modules/m09/composite-indexes/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_movements_product_day ON stock_movements (product_id, moved_on);
SELECT count(*) FROM stock_movements WHERE product_id = 1 AND moved_on >= '2026-01-03';
```

Result:

```text
1
```

### Partial index · `m12.indexes-performance.partial-index`

Index only the rows that match a WHERE condition.

Effect: Changes the schema; practice on a disposable database. · Related lessons: [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_pending_orders ON orders (ordered_on) WHERE status = 'pending';
SELECT order_id FROM orders WHERE status = 'pending' ORDER BY ordered_on;
```

Result:

```text
3
6
```

Note: A query can use a partial index only when its WHERE implies the index condition.

### Show the query plan · `m12.indexes-performance.explain-plan`

Ask the engine how it will run a query, without changing data.

Effect: Reads or refreshes planner information; query results do not change. · Related lessons: [Reading execution plans](../../modules/m09/execution-plans/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `documentary`

```sql
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;
```

Evidence: [Reading execution plans](../../modules/m09/execution-plans/README.md)

**PostgreSQL** · `documentary`

```sql
EXPLAIN SELECT * FROM orders WHERE customer_id = 1;
```

Evidence: [Reading execution plans](../../modules/m09/execution-plans/README.md)

Note: Plan text, costs and timings change between versions, so the M09 checks assert only stable fragments. PostgreSQL EXPLAIN ANALYZE runs the query.

### Update planner statistics · `m12.indexes-performance.update-statistics`

Refresh the statistics the planner uses to choose plans.

Effect: Reads or refreshes planner information; query results do not change. · Related lessons: [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `documentary`

```sql
ANALYZE;
```

Evidence: [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md)

**PostgreSQL** · `documentary`

```sql
ANALYZE products;
```

Evidence: [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md)

Note: SQLite stores statistics in sqlite_stat1; PostgreSQL also refreshes them in the background through autovacuum.

## Navigation

[Guide](../../README.md) · [Previous: Modification & Transactions](../modification-transactions/README.md) · [Next: Security & Administration](../security-administration/README.md)
