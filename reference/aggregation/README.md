# Aggregation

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

Related lessons: [Aggregate functions](../../modules/m03/aggregate-functions/README.md) · [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../modules/m03/count-variants/README.md) · [GROUP BY](../../modules/m03/group-by/README.md) · [Grouping pitfalls](../../modules/m03/grouping-pitfalls/README.md) · [Filtering groups with HAVING](../../modules/m03/having/README.md) · [Conditional aggregation](../../modules/m03/conditional-aggregation/README.md) · [Building summary reports](../../modules/m03/summary-reports/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Count rows · `m12.aggregation.count-rows`

Count rows with count(*); count(column) skips NULLs.

Effect: Reads data only. · Related lessons: [Aggregate functions](../../modules/m03/aggregate-functions/README.md) · [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../modules/m03/count-variants/README.md)

**Standard SQL** · `standard`: `SELECT COUNT(*) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(*) FROM orders;
```

Result:

```text
6
```

### Count distinct values · `m12.aggregation.count-distinct`

Count how many different non-NULL values a column holds.

Effect: Reads data only. · Related lessons: [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../modules/m03/count-variants/README.md)

**Standard SQL** · `standard`: `SELECT COUNT(DISTINCT column_a) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(DISTINCT customer_id) FROM orders;
```

Result:

```text
4
```

### Sum and average · `m12.aggregation.sum-average`

Add values with sum and average them with avg; both ignore NULLs.

Effect: Reads data only. · Related lessons: [Aggregate functions](../../modules/m03/aggregate-functions/README.md)

**Standard SQL** · `standard`: `SELECT SUM(column_a), AVG(column_a) FROM table_name`

**SQLite** · `verified`

```sql
SELECT sum(quantity), avg(quantity) FROM order_items WHERE order_id = 5;
```

Result:

```text
6 | 2.0
```

**PostgreSQL** · `verified`

```sql
SELECT sum(quantity), avg(quantity) FROM order_items WHERE order_id = 5;
```

Result:

```text
6 | 2.0000000000000000
```

Note: Result types differ: SQLite avg returns a floating-point value, PostgreSQL avg of integers returns numeric with many decimal places. Round or cast before comparing.

### Minimum and maximum · `m12.aggregation.min-max`

Find the smallest and largest values of a column.

Effect: Reads data only. · Related lessons: [Aggregate functions](../../modules/m03/aggregate-functions/README.md)

**Standard SQL** · `standard`: `SELECT MIN(column_a), MAX(column_a) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT min(unit_price_cents), max(unit_price_cents) FROM products;
```

Result:

```text
450 | 3490
```

### Group rows · `m12.aggregation.group-rows`

Aggregate per group with GROUP BY; every selected column is grouped or aggregated.

Effect: Reads data only. · Related lessons: [GROUP BY](../../modules/m03/group-by/README.md) · [Grouping pitfalls](../../modules/m03/grouping-pitfalls/README.md)

**Standard SQL** · `standard`: `SELECT column_a, COUNT(*) FROM table_name GROUP BY column_a`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT status, count(*) FROM orders GROUP BY status ORDER BY status;
```

Result:

```text
cancelled | 1
pending | 2
shipped | 3
```

Note: SQLite accepts bare columns that are neither grouped nor aggregated and returns a value from some row; PostgreSQL rejects them. Write queries that PostgreSQL accepts.

### Filter groups · `m12.aggregation.filter-groups`

Keep only groups whose aggregate meets a condition with HAVING.

Effect: Reads data only. · Related lessons: [Filtering groups with HAVING](../../modules/m03/having/README.md)

**Standard SQL** · `standard`: `SELECT ... GROUP BY column_a HAVING COUNT(*) > 1`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id, count(*) FROM orders GROUP BY customer_id HAVING count(*) > 1 ORDER BY customer_id;
```

Result:

```text
1 | 2
2 | 2
```

### Conditional aggregate · `m12.aggregation.conditional-aggregate`

Aggregate only the rows that match a condition with FILTER (WHERE ...).

Effect: Reads data only. · Related lessons: [Conditional aggregation](../../modules/m03/conditional-aggregation/README.md)

**Standard SQL** · `standard`: `COUNT(*) FILTER (WHERE condition)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(*) FILTER (WHERE status = 'shipped'), count(*) FROM orders;
```

Result:

```text
3 | 6
```

Note: SQLite accepts FILTER on aggregates since 3.30. The portable alternative is sum(CASE WHEN condition THEN 1 ELSE 0 END).

### Concatenate a group · `m12.aggregation.concatenate-group`

Join the values of a group into one text value.

Effect: Reads data only. · Related lessons: [Building summary reports](../../modules/m03/summary-reports/README.md)

**Standard SQL** · `standard`: `LISTAGG(column_a, ',') WITHIN GROUP (ORDER BY column_a)`

**SQLite** · `verified`

```sql
SELECT group_concat(code, ',') IN ('WH-N,WH-S', 'WH-S,WH-N') FROM warehouses;
```

Result:

```text
1
```

**PostgreSQL** · `verified`

```sql
SELECT string_agg(code, ',' ORDER BY code) FROM warehouses;
```

Result:

```text
WH-N,WH-S
```

Note: Before 3.44, SQLite group_concat does not guarantee the order of the values, so the example only checks that both codes are present. PostgreSQL string_agg accepts ORDER BY inside the call.

## Navigation

[Guide](../../README.md) · [Previous: Text & Date Functions](../text-date-functions/README.md) · [Next: Joins & Set Operations](../joins-set-operations/README.md)
