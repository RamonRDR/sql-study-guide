# Filtering & Operators

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare intent, syntax, effect and dialect support for 8 logical operations

## Scope

One entry per logical operation, with a Standard SQL form and SQLite and PostgreSQL variants. Examples run on the fictional practice dataset; similar syntax is never taken as proof of equivalent behaviour, and each difference is stated in a note.

Statuses:

- `standard`: Form defined by the SQL standard, shown as the conceptual baseline; not executed.
- `extension`: No standard form is claimed; each engine uses its own syntax.
- `verified`: Example run by scripts/m12_smoke.py on a fresh copy of the practice dataset, with the result shown.
- `documentary`: Syntax shown but not run by the reference checks; the evidence line names the lesson whose checks cover it, or none.
- `unsupported`: The engine has no direct equivalent; see the note.

Related lessons: [Filtering with WHERE](../../modules/m02/where-filters/README.md) · [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md) · [Text functions](../../modules/m02/text-functions/README.md) · [Filtering NULL values](../../modules/m02/null-filters/README.md) · [NULL and three-valued logic](../../modules/m01/null-semantics/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Compare values · `m12.filtering-operators.compare-values`

Keep rows where a comparison with =, <>, <, <=, > or >= is true.

Effect: Reads data only. · Related lessons: [Filtering with WHERE](../../modules/m02/where-filters/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a < 600`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE unit_price_cents < 600 ORDER BY sku;
```

Result:

```text
OFF-001
STO-003
```

### Combine conditions · `m12.filtering-operators.combine-conditions`

Combine conditions with AND, OR and NOT; use parentheses to make precedence explicit.

Effect: Reads data only. · Related lessons: [Filtering with WHERE](../../modules/m02/where-filters/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE a AND (b OR NOT c)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE active = 1 AND (category_id = 2 OR unit_price_cents < 500) ORDER BY sku;
```

Result:

```text
OFF-001
TOL-001
TOL-002
```

### Match a list · `m12.filtering-operators.match-list`

Keep rows whose value equals one item of a list with IN.

Effect: Reads data only. · Related lessons: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a IN (value_1, value_2)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id FROM orders WHERE status IN ('pending', 'cancelled') ORDER BY order_id;
```

Result:

```text
3
4
6
```

### Match a range · `m12.filtering-operators.match-range`

Keep rows inside an inclusive range with BETWEEN.

Effect: Reads data only. · Related lessons: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a BETWEEN low AND high`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-10' AND '2026-01-20' ORDER BY order_id;
```

Result:

```text
3
4
5
```

### Match a pattern · `m12.filtering-operators.match-pattern`

Match text with LIKE, where % stands for any sequence and _ for one character.

Effect: Reads data only. · Related lessons: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a LIKE '%part%'`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE name LIKE '%cable%' ORDER BY sku;
```

Result:

```text
CAB-001
CAB-002
CAB-003
```

### Case-insensitive match · `m12.filtering-operators.case-insensitive-match`

Match text regardless of letter case; the portable form compares lower-case values.

Effect: Reads data only. · Related lessons: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md) · [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE LOWER(column_a) LIKE 'part%'`

**SQLite** · `verified`

```sql
SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku;
```

Result:

```text
CAB-001
CAB-002
```

**PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku;
```

Result:

```text
CAB-001
CAB-002
```

Note: SQLite LIKE ignores case for ASCII letters by default; PostgreSQL LIKE is case-sensitive and ILIKE is a PostgreSQL extension. lower(name) LIKE 'usb%' works on both.

### Test for NULL · `m12.filtering-operators.test-null`

Find missing values with IS NULL; a comparison such as = NULL is never true.

Effect: Reads data only. · Related lessons: [Filtering NULL values](../../modules/m02/null-filters/README.md) · [NULL and three-valued logic](../../modules/m01/null-semantics/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a IS NULL`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL;
```

Result:

```text
Elena Mock
```

### NULL-safe comparison · `m12.filtering-operators.null-safe-comparison`

Treat two NULLs as equal and a NULL and a value as different.

Effect: Reads data only. · Related lessons: [NULL and three-valued logic](../../modules/m01/null-semantics/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a IS DISTINCT FROM column_b`

**SQLite** · `verified`

```sql
SELECT count(*) FROM (SELECT 1 AS a, CAST(NULL AS INTEGER) AS b UNION ALL SELECT NULL, NULL UNION ALL SELECT 1, 1) AS t WHERE a IS NOT b;
```

Result:

```text
1
```

**PostgreSQL** · `verified`

```sql
SELECT count(*) FROM (SELECT 1 AS a, CAST(NULL AS INTEGER) AS b UNION ALL SELECT NULL, NULL UNION ALL SELECT 1, 1) AS t WHERE a IS DISTINCT FROM b;
```

Result:

```text
1
```

Note: SQLite has used IS and IS NOT for this comparison for a long time and accepts IS DISTINCT FROM only since 3.39; PostgreSQL uses IS DISTINCT FROM.

## Navigation

[Guide](../../README.md) · [Previous: Querying](../querying/README.md) · [Next: Text & Date Functions](../text-date-functions/README.md)
