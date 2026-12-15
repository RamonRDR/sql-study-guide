# Querying

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare intent, syntax, effect and dialect support for 12 logical operations

## Scope

One entry per logical operation, with a Standard SQL form and SQLite and PostgreSQL variants. Examples run on the fictional practice dataset; similar syntax is never taken as proof of equivalent behaviour, and each difference is stated in a note.

Statuses:

- `standard`: Form defined by the SQL standard, shown as the conceptual baseline; not executed.
- `extension`: No standard form is claimed; each engine uses its own syntax.
- `verified`: Example run by scripts/m12_smoke.py on a fresh copy of the practice dataset, with the result shown.
- `documentary`: Syntax shown but not run by the reference checks; the evidence line names the lesson whose checks cover it, or none.
- `unsupported`: The engine has no direct equivalent; see the note.

Related lessons: [SELECT and column lists](../../modules/m02/select-columns/README.md) · [Sorting with ORDER BY](../../modules/m02/order-by/README.md) · [NULL and three-valued logic](../../modules/m01/null-semantics/README.md) · [LIMIT and OFFSET](../../modules/m02/limit-offset/README.md) · [Keyset pagination](../../modules/m09/keyset-pagination/README.md) · [DISTINCT and duplicates](../../modules/m02/distinct/README.md) · [CASE expressions](../../modules/m02/case-expressions/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Select columns · `m12.querying.select-columns`

Return only the columns you name, in the order you list them.

Effect: Reads data only. · Related lessons: [SELECT and column lists](../../modules/m02/select-columns/README.md)

**Standard SQL** · `standard`: `SELECT column_a, column_b FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT code, name FROM warehouses ORDER BY code;
```

Result:

```text
WH-N | North Hub
WH-S | South Hub
```

### Select all columns · `m12.querying.select-all-columns`

Return every column with *, useful for exploring but fragile in application code.

Effect: Reads data only. · Related lessons: [SELECT and column lists](../../modules/m02/select-columns/README.md)

**Standard SQL** · `standard`: `SELECT * FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT * FROM warehouses ORDER BY warehouse_id;
```

Result:

```text
1 | WH-N | North Hub
2 | WH-S | South Hub
```

### Column alias · `m12.querying.column-alias`

Rename an output column with AS; the alias names the result, not the stored column.

Effect: Reads data only. · Related lessons: [SELECT and column lists](../../modules/m02/select-columns/README.md)

**Standard SQL** · `standard`: `SELECT column_a AS alias_name FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name AS category_name FROM categories ORDER BY category_name;
```

Result:

```text
Cables
Hand Tools
Office Supplies
Storage
```

### Computed column · `m12.querying.computed-column`

Compute a value per row from other columns in the select list.

Effect: Reads data only. · Related lessons: [SELECT and column lists](../../modules/m02/select-columns/README.md)

**Standard SQL** · `standard`: `SELECT column_a * column_b AS result FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT product_id, quantity * unit_price_cents AS line_total_cents FROM order_items WHERE order_id = 1 ORDER BY product_id;
```

Result:

```text
1 | 2580
7 | 2250
```

### Sort descending · `m12.querying.order-descending`

Sort rows from highest to lowest with DESC; without ORDER BY, row order is not guaranteed.

Effect: Reads data only. · Related lessons: [Sorting with ORDER BY](../../modules/m02/order-by/README.md)

**Standard SQL** · `standard`: `SELECT column_a FROM table_name ORDER BY column_a DESC`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT code FROM warehouses ORDER BY code DESC;
```

Result:

```text
WH-S
WH-N
```

### Sort by several columns · `m12.querying.order-multiple-columns`

Break ties with additional sort keys, each with its own direction.

Effect: Reads data only. · Related lessons: [Sorting with ORDER BY](../../modules/m02/order-by/README.md)

**Standard SQL** · `standard`: `SELECT ... ORDER BY column_a ASC, column_b DESC`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT category_id, sku FROM products WHERE category_id <= 2 ORDER BY category_id, unit_price_cents DESC;
```

Result:

```text
1 | CAB-003
1 | CAB-002
1 | CAB-001
2 | TOL-001
2 | TOL-002
2 | TOL-003
```

### Place NULLs first or last · `m12.querying.nulls-ordering`

Choose where NULLs sort with NULLS FIRST or NULLS LAST instead of relying on the engine default.

Effect: Reads data only. · Related lessons: [Sorting with ORDER BY](../../modules/m02/order-by/README.md) · [NULL and three-valued logic](../../modules/m01/null-semantics/README.md)

**Standard SQL** · `standard`: `SELECT ... ORDER BY column_a NULLS FIRST`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY o.order_id NULLS FIRST, c.name;
```

Result:

```text
Carla Demo | NULL
Diego Test | NULL
Elena Mock | NULL
Ana Example | 3
Bruno Sample | 6
```

Note: Defaults differ: in ascending order SQLite puts NULLs first and PostgreSQL puts them last. SQLite accepts NULLS FIRST and NULLS LAST since version 3.30.

### Limit rows · `m12.querying.limit-rows`

Return at most N rows; combine with ORDER BY so the selection is deterministic.

Effect: Reads data only. · Related lessons: [LIMIT and OFFSET](../../modules/m02/limit-offset/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC LIMIT 3;
```

Result:

```text
TOL-001
OFF-003
CAB-003
```

Note: LIMIT is a common extension; the standard form is FETCH FIRST, shown in the next operation.

### Fetch first rows · `m12.querying.fetch-first`

Limit rows with the standard FETCH FIRST clause.

Effect: Reads data only. · Related lessons: [LIMIT and OFFSET](../../modules/m02/limit-offset/README.md)

**Standard SQL** · `standard`: `SELECT ... ORDER BY column_a FETCH FIRST 3 ROWS ONLY`

**SQLite** · `unsupported`. The engine has no direct equivalent; see the note.

**PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC FETCH FIRST 3 ROWS ONLY;
```

Result:

```text
TOL-001
OFF-003
CAB-003
```

Note: SQLite does not accept FETCH FIRST; use LIMIT there.

### Skip rows · `m12.querying.skip-rows`

Skip the first rows with OFFSET to read a page; large offsets still scan the skipped rows.

Effect: Reads data only. · Related lessons: [LIMIT and OFFSET](../../modules/m02/limit-offset/README.md) · [Keyset pagination](../../modules/m09/keyset-pagination/README.md)

**Standard SQL** · `standard`: `SELECT ... ORDER BY column_a OFFSET 3 ROWS FETCH NEXT 3 ROWS ONLY`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC LIMIT 3 OFFSET 3;
```

Result:

```text
STO-001
CAB-002
CAB-001
```

### Remove duplicate rows · `m12.querying.distinct-rows`

Return each distinct combination of the selected columns once.

Effect: Reads data only. · Related lessons: [DISTINCT and duplicates](../../modules/m02/distinct/README.md)

**Standard SQL** · `standard`: `SELECT DISTINCT column_a FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT DISTINCT status FROM orders ORDER BY status;
```

Result:

```text
cancelled
pending
shipped
```

### Conditional expression · `m12.querying.case-expression`

Choose a value per row with CASE WHEN ... THEN ... ELSE ... END.

Effect: Reads data only. · Related lessons: [CASE expressions](../../modules/m02/case-expressions/README.md)

**Standard SQL** · `standard`: `CASE WHEN condition THEN value_a ELSE value_b END`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'high' ELSE 'standard' END AS price_band FROM products WHERE category_id = 1 ORDER BY sku;
```

Result:

```text
CAB-001 | standard
CAB-002 | standard
CAB-003 | high
```

## Navigation

[Guide](../../README.md) · [Next: Filtering & Operators](../filtering-operators/README.md)
