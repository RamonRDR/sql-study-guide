# Subqueries & CTEs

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

Related lessons: [Scalar subqueries](../../modules/m05/scalar-subqueries/README.md) · [IN and EXISTS subqueries](../../modules/m05/in-exists-subqueries/README.md) · [Correlated subqueries](../../modules/m05/correlated-subqueries/README.md) · [Derived tables](../../modules/m05/derived-tables/README.md) · [Common table expressions](../../modules/m05/common-table-expressions/README.md) · [Recursive CTEs](../../modules/m05/recursive-ctes/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Scalar subquery · `m12.subqueries-ctes.scalar-subquery`

Use a subquery that returns one value inside an expression.

Effect: Reads data only. · Related lessons: [Scalar subqueries](../../modules/m05/scalar-subqueries/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE column_a = (SELECT MAX(column_a) FROM t)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE unit_price_cents = (SELECT max(unit_price_cents) FROM products);
```

Result:

```text
TOL-001
```

Note: If a scalar subquery returns more than one row, PostgreSQL raises an error and SQLite silently uses the first row.

### IN subquery · `m12.subqueries-ctes.in-subquery`

Keep rows whose value appears in the result of a subquery.

Effect: Reads data only. · Related lessons: [IN and EXISTS subqueries](../../modules/m05/in-exists-subqueries/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE key IN (SELECT key FROM t)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'pending') ORDER BY name;
```

Result:

```text
Ana Example
Bruno Sample
```

Note: NOT IN returns no rows when the subquery yields a NULL; prefer NOT EXISTS for anti-joins.

### EXISTS and NOT EXISTS · `m12.subqueries-ctes.exists-subquery`

Test whether a correlated subquery finds at least one row.

Effect: Reads data only. · Related lessons: [IN and EXISTS subqueries](../../modules/m05/in-exists-subqueries/README.md) · [Correlated subqueries](../../modules/m05/correlated-subqueries/README.md)

**Standard SQL** · `standard`: `SELECT ... WHERE NOT EXISTS (SELECT 1 FROM t WHERE t.key = outer.key)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

Result:

```text
Elena Mock
```

### Derived table · `m12.subqueries-ctes.derived-table`

Query the result of a subquery in FROM as if it were a table.

Effect: Reads data only. · Related lessons: [Derived tables](../../modules/m05/derived-tables/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM (SELECT ...) AS alias`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT max(total) FROM (SELECT order_id, sum(quantity * unit_price_cents) AS total FROM order_items GROUP BY order_id) AS t;
```

Result:

```text
8470
```

Note: PostgreSQL before version 16 requires an alias on a derived table; SQLite does not.

### Common table expression · `m12.subqueries-ctes.common-table-expression`

Name an intermediate result with WITH and query it below.

Effect: Reads data only. · Related lessons: [Common table expressions](../../modules/m05/common-table-expressions/README.md)

**Standard SQL** · `standard`: `WITH name AS (SELECT ...) SELECT ... FROM name`

**SQLite · PostgreSQL** · `verified`

```sql
WITH totals AS (SELECT order_id, sum(quantity * unit_price_cents) AS total FROM order_items GROUP BY order_id) SELECT order_id, total FROM totals WHERE total > 7000 ORDER BY order_id;
```

Result:

```text
2 | 8470
4 | 7960
```

### Recursive CTE · `m12.subqueries-ctes.recursive-cte`

Generate rows step by step with WITH RECURSIVE and a stopping condition.

Effect: Reads data only. · Related lessons: [Recursive CTEs](../../modules/m05/recursive-ctes/README.md)

**Standard SQL** · `standard`: `WITH RECURSIVE name (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM name WHERE n < 3) SELECT n FROM name`

**SQLite · PostgreSQL** · `verified`

```sql
WITH RECURSIVE days(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM days WHERE n < 3) SELECT n FROM days;
```

Result:

```text
1
2
3
```

## Navigation

[Guide](../../README.md) · [Previous: Joins & Set Operations](../joins-set-operations/README.md) · [Next: Window Functions](../window-functions/README.md)
