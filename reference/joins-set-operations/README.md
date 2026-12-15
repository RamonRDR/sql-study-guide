# Joins & Set Operations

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

Related lessons: [INNER JOIN](../../modules/m04/inner-join/README.md) · [LEFT JOIN and missing matches](../../modules/m04/left-join/README.md) · [RIGHT and FULL OUTER JOIN](../../modules/m04/right-full-join/README.md) · [CROSS JOIN and accidental Cartesian products](../../modules/m04/cross-join/README.md) · [Self joins](../../modules/m04/self-join/README.md) · [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md) · [Semi-joins and anti-joins](../../modules/m04/semi-anti-joins/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Inner join · `m12.joins-set-operations.inner-join`

Combine rows from two tables where the join condition matches.

Effect: Reads data only. · Related lessons: [INNER JOIN](../../modules/m04/inner-join/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM a JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT p.sku, c.name FROM products p JOIN categories c ON c.category_id = p.category_id WHERE p.product_id IN (1, 4) ORDER BY p.sku;
```

Result:

```text
CAB-001 | Cables
TOL-001 | Hand Tools
```

### Left join · `m12.joins-set-operations.left-join`

Keep every row of the left table and fill missing matches with NULLs.

Effect: Reads data only. · Related lessons: [LEFT JOIN and missing matches](../../modules/m04/left-join/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM a LEFT JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name, count(o.order_id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY c.customer_id;
```

Result:

```text
Ana Example | 2
Bruno Sample | 2
Carla Demo | 1
Diego Test | 1
Elena Mock | 0
```

### Right join · `m12.joins-set-operations.right-join`

Keep every row of the right table; usually rewritten as a left join with the tables swapped.

Effect: Reads data only. · Related lessons: [RIGHT and FULL OUTER JOIN](../../modules/m04/right-full-join/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM a RIGHT JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified` · SQLite 3.39.0+

```sql
SELECT c.name, o.order_id FROM orders o RIGHT JOIN customers c ON c.customer_id = o.customer_id WHERE o.order_id IS NULL;
```

Result:

```text
Elena Mock | NULL
```

Note: SQLite supports RIGHT JOIN since 3.39; on older versions, swap the tables and use LEFT JOIN.

### Full outer join · `m12.joins-set-operations.full-join`

Keep unmatched rows from both sides, with NULLs where the other side is missing.

Effect: Reads data only. · Related lessons: [RIGHT and FULL OUTER JOIN](../../modules/m04/right-full-join/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM a FULL JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified` · SQLite 3.39.0+

```sql
SELECT c.name, p.sku FROM (SELECT * FROM categories WHERE category_id <= 2) c FULL JOIN (SELECT * FROM products WHERE unit_price_cents > 2400) p ON p.category_id = c.category_id ORDER BY coalesce(p.sku, ''), coalesce(c.name, '');
```

Result:

```text
Cables | NULL
NULL | OFF-003
Hand Tools | TOL-001
```

Note: SQLite supports FULL JOIN since 3.39. The example sorts with coalesce because the engines place NULLs differently.

### Cross join · `m12.joins-set-operations.cross-join`

Pair every row of one table with every row of another; the row count multiplies.

Effect: Reads data only. · Related lessons: [CROSS JOIN and accidental Cartesian products](../../modules/m04/cross-join/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM a CROSS JOIN b`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT w.code, s.name FROM warehouses w CROSS JOIN (SELECT name FROM suppliers WHERE supplier_id <= 2) s ORDER BY w.code, s.name;
```

Result:

```text
WH-N | Atlas Parts Co.
WH-N | Blue Harbor Supply
WH-S | Atlas Parts Co.
WH-S | Blue Harbor Supply
```

### Self join · `m12.joins-set-operations.self-join`

Join a table to itself with two aliases to compare rows of the same table.

Effect: Reads data only. · Related lessons: [Self joins](../../modules/m04/self-join/README.md)

**Standard SQL** · `standard`: `SELECT ... FROM t AS a JOIN t AS b ON ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT a.sku, b.sku FROM products a JOIN products b ON b.category_id = a.category_id AND b.unit_price_cents < a.unit_price_cents WHERE a.category_id = 1 ORDER BY a.sku, b.sku;
```

Result:

```text
CAB-002 | CAB-001
CAB-003 | CAB-001
CAB-003 | CAB-002
```

### Union · `m12.joins-set-operations.union`

Stack two compatible results and remove duplicate rows.

Effect: Reads data only. · Related lessons: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md)

**Standard SQL** · `standard`: `SELECT ... UNION SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT country_code FROM suppliers UNION SELECT 'BR' ORDER BY 1;
```

Result:

```text
BR
ES
US
```

### Union all · `m12.joins-set-operations.union-all`

Stack two compatible results and keep every row, including duplicates.

Effect: Reads data only. · Related lessons: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md)

**Standard SQL** · `standard`: `SELECT ... UNION ALL SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT 'BR' UNION ALL SELECT country_code FROM suppliers ORDER BY 1;
```

Result:

```text
BR
BR
ES
US
```

### Intersect · `m12.joins-set-operations.intersect`

Return the distinct rows present in both results.

Effect: Reads data only. · Related lessons: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md)

**Standard SQL** · `standard`: `SELECT ... INTERSECT SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY 1;
```

Result:

```text
1
2
```

### Except · `m12.joins-set-operations.except`

Return the distinct rows of the first result that are absent from the second.

Effect: Reads data only. · Related lessons: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md) · [Semi-joins and anti-joins](../../modules/m04/semi-anti-joins/README.md)

**Standard SQL** · `standard`: `SELECT ... EXCEPT SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id FROM customers EXCEPT SELECT customer_id FROM orders ORDER BY 1;
```

Result:

```text
5
```

## Navigation

[Guide](../../README.md) · [Previous: Aggregation](../aggregation/README.md) · [Next: Subqueries & CTEs](../subqueries-ctes/README.md)
