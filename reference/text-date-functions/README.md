# Text & Date Functions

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

Related lessons: [Text functions](../../modules/m02/text-functions/README.md) · [Date and time functions](../../modules/m02/date-time-functions/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Concatenate text · `m12.text-date-functions.concatenate-text`

Join text values with the || operator.

Effect: Reads data only. · Related lessons: [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `standard`: `column_a || ' - ' || column_b`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku || ' - ' || name FROM products WHERE product_id = 1;
```

Result:

```text
CAB-001 - USB-C cable 1 m
```

Note: With ||, a NULL operand makes the whole result NULL on both engines.

### Change letter case · `m12.text-date-functions.change-case`

Convert text with upper and lower.

Effect: Reads data only. · Related lessons: [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `standard`: `UPPER(column_a), LOWER(column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT upper(code), lower(name) FROM warehouses WHERE warehouse_id = 1;
```

Result:

```text
WH-N | north hub
```

Note: SQLite upper and lower change only ASCII letters by default; PostgreSQL follows the database collation.

### Text length · `m12.text-date-functions.text-length`

Count the characters of a text value.

Effect: Reads data only. · Related lessons: [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `standard`: `CHAR_LENGTH(column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT length(name) FROM categories WHERE category_id = 3;
```

Result:

```text
15
```

Note: Both engines accept length; PostgreSQL also accepts the standard char_length, which SQLite does not provide.

### Extract a substring · `m12.text-date-functions.extract-substring`

Take part of a text value by start position and length, counting from 1.

Effect: Reads data only. · Related lessons: [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `standard`: `SUBSTRING(column_a FROM 1 FOR 3)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT substr(sku, 1, 3) FROM products WHERE product_id = 4;
```

Result:

```text
TOL
```

Note: substr works on both engines; PostgreSQL also accepts the standard SUBSTRING ... FROM ... FOR form.

### Trim spaces · `m12.text-date-functions.trim-spaces`

Remove leading and trailing spaces with trim.

Effect: Reads data only. · Related lessons: [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `standard`: `TRIM(column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT '[' || trim('  North  ') || ']';
```

Result:

```text
[North]
```

### Replace text · `m12.text-date-functions.replace-text`

Replace every occurrence of a substring.

Effect: Reads data only. · Related lessons: [Text functions](../../modules/m02/text-functions/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
SELECT replace(sku, '-', '') FROM products WHERE product_id = 1;
```

Result:

```text
CAB001
```

Note: replace has the same arguments on both engines; no standard form is claimed.

### Current date · `m12.text-date-functions.current-date`

Read today's date from the server clock; results change every day, so tests check only the shape.

Effect: Reads data only. · Related lessons: [Date and time functions](../../modules/m02/date-time-functions/README.md)

**Standard SQL** · `standard`: `CURRENT_DATE`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT length(CAST(CURRENT_DATE AS TEXT));
```

Result:

```text
10
```

Note: SQLite returns CURRENT_DATE in UTC as YYYY-MM-DD text; PostgreSQL returns a date in the session time zone.

### Extract a date part · `m12.text-date-functions.extract-date-part`

Read the year, month or day of a date.

Effect: Reads data only. · Related lessons: [Date and time functions](../../modules/m02/date-time-functions/README.md)

**Standard SQL** · `standard`: `EXTRACT(MONTH FROM column_a)`

**SQLite** · `verified`

```sql
SELECT strftime('%m', ordered_on) FROM orders WHERE order_id = 1;
```

Result:

```text
01
```

**PostgreSQL** · `verified`

```sql
SELECT EXTRACT(MONTH FROM ordered_on) FROM orders WHERE order_id = 1;
```

Result:

```text
1
```

Note: SQLite has no EXTRACT; strftime returns zero-padded text. PostgreSQL EXTRACT returns a number.

### Add days to a date · `m12.text-date-functions.add-days`

Compute a date a number of days later.

Effect: Reads data only. · Related lessons: [Date and time functions](../../modules/m02/date-time-functions/README.md)

**Standard SQL** · `standard`: `column_a + INTERVAL '7' DAY`

**SQLite** · `verified`

```sql
SELECT date(ordered_on, '+7 days') FROM orders WHERE order_id = 6;
```

Result:

```text
2026-02-04
```

**PostgreSQL** · `verified`

```sql
SELECT ordered_on + 7 FROM orders WHERE order_id = 6;
```

Result:

```text
2026-02-04
```

Note: SQLite uses date modifiers such as '+7 days'; PostgreSQL adds an integer to a date or an interval to a timestamp.

### Format a date · `m12.text-date-functions.format-date`

Render a date as text in a chosen layout.

Effect: Reads data only. · Related lessons: [Date and time functions](../../modules/m02/date-time-functions/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite** · `verified`

```sql
SELECT strftime('%d/%m/%Y', ordered_on) FROM orders WHERE order_id = 1;
```

Result:

```text
05/01/2026
```

**PostgreSQL** · `verified`

```sql
SELECT to_char(ordered_on, 'DD/MM/YYYY') FROM orders WHERE order_id = 1;
```

Result:

```text
05/01/2026
```

Note: Format codes differ: SQLite strftime uses %d, %m and %Y; PostgreSQL to_char uses DD, MM and YYYY.

## Navigation

[Guide](../../README.md) · [Previous: Filtering & Operators](../filtering-operators/README.md) · [Next: Aggregation](../aggregation/README.md)
