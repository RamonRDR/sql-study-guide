# Window Functions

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

Related lessons: [Window function basics](../../modules/m05/window-basics/README.md) · [Ranking functions](../../modules/m05/ranking-functions/README.md) · [Running totals and frames](../../modules/m05/running-totals/README.md) · [LAG, LEAD and period comparisons](../../modules/m05/lag-lead/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Number rows · `m12.window-functions.row-number`

Assign 1, 2, 3 ... in window order with row_number.

Effect: Reads data only. · Related lessons: [Window function basics](../../modules/m05/window-basics/README.md) · [Ranking functions](../../modules/m05/ranking-functions/README.md)

**Standard SQL** · `standard`: `ROW_NUMBER() OVER (ORDER BY column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, row_number() OVER (ORDER BY unit_price_cents DESC) AS position FROM products WHERE category_id = 1 ORDER BY position;
```

Result:

```text
CAB-003 | 1
CAB-002 | 2
CAB-001 | 3
```

### Rank with gaps · `m12.window-functions.rank`

Give ties the same rank and skip the following positions with rank.

Effect: Reads data only. · Related lessons: [Ranking functions](../../modules/m05/ranking-functions/README.md)

**Standard SQL** · `standard`: `RANK() OVER (ORDER BY column_a DESC)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, product_id, rank() OVER (ORDER BY quantity DESC) AS position FROM order_items WHERE order_id IN (1, 2, 5) ORDER BY position, order_id, product_id;
```

Result:

```text
1 | 7 | 1
5 | 8 | 2
1 | 1 | 3
2 | 9 | 3
5 | 5 | 3
2 | 4 | 6
5 | 3 | 6
```

### Rank without gaps · `m12.window-functions.dense-rank`

Give ties the same rank and continue with the next number with dense_rank.

Effect: Reads data only. · Related lessons: [Ranking functions](../../modules/m05/ranking-functions/README.md)

**Standard SQL** · `standard`: `DENSE_RANK() OVER (ORDER BY column_a DESC)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, product_id, dense_rank() OVER (ORDER BY quantity DESC) AS position FROM order_items WHERE order_id IN (1, 2, 5) ORDER BY position, order_id, product_id;
```

Result:

```text
1 | 7 | 1
5 | 8 | 2
1 | 1 | 3
2 | 9 | 3
5 | 5 | 3
2 | 4 | 4
5 | 3 | 4
```

### Aggregate per partition · `m12.window-functions.partition-aggregate`

Show a group aggregate on every row with PARTITION BY, without collapsing rows.

Effect: Reads data only. · Related lessons: [Window function basics](../../modules/m05/window-basics/README.md)

**Standard SQL** · `standard`: `MAX(column_a) OVER (PARTITION BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, unit_price_cents, max(unit_price_cents) OVER (PARTITION BY category_id) FROM products WHERE category_id IN (1, 4) ORDER BY sku;
```

Result:

```text
CAB-001 | 1290 | 2190
CAB-002 | 1690 | 2190
CAB-003 | 2190 | 2190
STO-001 | 1990 | 1990
STO-002 | 690 | 1990
STO-003 | 540 | 1990
```

### Running total · `m12.window-functions.running-total`

Accumulate a sum in window order.

Effect: Reads data only. · Related lessons: [Running totals and frames](../../modules/m05/running-totals/README.md)

**Standard SQL** · `standard`: `SUM(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT movement_id, quantity, sum(quantity) OVER (ORDER BY movement_id) FROM stock_movements WHERE product_id = 1 ORDER BY movement_id;
```

Result:

```text
1 | 50 | 50
12 | -2 | 48
```

### Sliding window frame · `m12.window-functions.sliding-frame`

Aggregate over a fixed number of neighbouring rows with ROWS BETWEEN.

Effect: Reads data only. · Related lessons: [Running totals and frames](../../modules/m05/running-totals/README.md)

**Standard SQL** · `standard`: `SUM(column_a) OVER (ORDER BY column_b ROWS BETWEEN 1 PRECEDING AND CURRENT ROW)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT movement_id, sum(quantity) OVER (ORDER BY movement_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) FROM stock_movements WHERE product_id IN (1, 7) ORDER BY movement_id;
```

Result:

```text
1 | 50
6 | 150
12 | 98
13 | -7
```

### Previous row value · `m12.window-functions.previous-row`

Read a value from the previous row in window order with lag.

Effect: Reads data only. · Related lessons: [LAG, LEAD and period comparisons](../../modules/m05/lag-lead/README.md)

**Standard SQL** · `standard`: `LAG(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, ordered_on, lag(ordered_on) OVER (ORDER BY ordered_on) FROM orders WHERE customer_id = 1 ORDER BY ordered_on;
```

Result:

```text
1 | 2026-01-05 | NULL
3 | 2026-01-12 | 2026-01-05
```

### Next row value · `m12.window-functions.next-row`

Read a value from the next row in window order with lead.

Effect: Reads data only. · Related lessons: [LAG, LEAD and period comparisons](../../modules/m05/lag-lead/README.md)

**Standard SQL** · `standard`: `LEAD(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, lead(order_id) OVER (ORDER BY order_id) FROM orders WHERE status = 'shipped' ORDER BY order_id;
```

Result:

```text
1 | 2
2 | 5
5 | NULL
```

## Navigation

[Guide](../../README.md) · [Previous: Subqueries & CTEs](../subqueries-ctes/README.md) · [Next: Data Definition](../data-definition/README.md)
