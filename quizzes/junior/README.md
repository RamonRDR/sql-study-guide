# Junior quizzes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Junior-level concepts with 64 deterministic quizzes

## Prerequisites

[The inventory practice dataset](../../modules/m00/inventory-dataset/README.md)

## Instructions

Answer each question before you open the answer key. A correct answer earns one point, anything else earns zero; report your score as x/64. Single-choice answers are option letters, true-or-false answers are true or false, and short-text answers must match an accepted value exactly, or ignoring letter case where the key says so. Queries refer to the fictional practice dataset on a disposable database. The score is self-assessment, not a certification.

[Canonical catalog](../../curriculum/assessment-catalog.json) · [Technical specification](../../docs/specs/quizzes-exercises/README.md)

## Questions

### QJ01 · What a DBMS adds

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Databases and DBMSs](../../modules/m00/what-is-a-database/README.md)

Compared with a spreadsheet file, what does a database management system add?

- A. Automatic charts for every table
- B. Enforced rules, queries and safe concurrent changes
- C. Data that can never be lost
- D. No need to design tables

### QJ02 · Rows and columns

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Relational databases at a glance](../../modules/m00/relational-overview/README.md)

In the relational model, what does one row of the products table represent?

- A. One attribute shared by all products
- B. The list of all product names
- C. One product with its attributes
- D. A query saved in the database

### QJ03 · SQLite deployment model

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [SQLite and PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.md)

How does an application usually reach a SQLite database?

- A. Through a library that opens a local database file
- B. Through a network server on port 5432
- C. Only through a web browser
- D. Through a cloud account

### QJ04 · Check the SQLite version

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [Installing and opening SQLite](../../modules/m00/installing-sqlite/README.md)

Enter the SQL function that returns the SQLite library version inside a query, without parentheses.

### QJ05 · Leave psql

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [SQL clients and tools](../../modules/m00/sql-clients/README.md)

Which psql meta-command ends the session?

- A. `EXIT`
- B. `QUIT SESSION`
- C. `\dt`
- D. `\q`

### QJ06 · Count the categories

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [The inventory practice dataset](../../modules/m00/inventory-dataset/README.md)

How many rows does this query return on the practice dataset? Enter the number.

```sql
SELECT name FROM categories;
```

### QJ07 · Practice on a disposable copy

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [The inventory practice dataset](../../modules/m00/inventory-dataset/README.md)

It is safe to run the guide's UPDATE and DELETE examples on a production database if you plan to undo them.

### QJ08 · Column order in a relation

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Tables, rows and columns](../../modules/m01/tables-rows-columns/README.md)

Why should a query name its columns instead of relying on their position?

- A. Positions are random on every query
- B. The schema can change and positions shift
- C. Engines reject SELECT *
- D. Named columns run faster in all cases

### QJ09 · Purpose of a primary key

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Primary keys](../../modules/m01/primary-keys/README.md)

What does a primary key guarantee?

- A. Each row can be identified uniquely
- B. Rows are returned in key order
- C. Values are always consecutive
- D. The table cannot be joined

### QJ10 · Duplicate keys

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [Primary keys](../../modules/m01/primary-keys/README.md)

Two rows of the categories table can share the same category_id.

### QJ11 · What a foreign key prevents

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Foreign keys and relationships](../../modules/m01/foreign-keys/README.md)

products.category_id references categories. Which change does the foreign key reject?

- A. Renaming a product
- B. Adding a new category
- C. Inserting a product with category_id 99
- D. Changing a product price

### QJ12 · Money as integer cents

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Core data types](../../modules/m01/data-types/README.md)

Why does the dataset store prices in unit_price_cents as integers?

- A. Integers use less disk than any other type
- B. SQL cannot store decimals
- C. Prices are always whole numbers of currency units
- D. To avoid floating-point rounding errors

### QJ13 · SQLite type affinity

Difficulty: Intermediate · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [SQLite type affinity and STRICT tables](../../modules/m01/sqlite-type-affinity/README.md)

In an ordinary SQLite table (not STRICT), a column declared INTEGER receives the text '42'. What is stored?

- A. The text '42'
- B. The integer 42
- C. An error
- D. NULL

### QJ14 · A date column

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [PostgreSQL types](../../modules/m01/postgresql-types/README.md)

orders.ordered_on is declared DATE. What does PostgreSQL do with the value '2026-02-30'?

- A. Rejects it as an invalid date
- B. Stores it as text
- C. Rounds it to 2026-03-02
- D. Stores NULL

### QJ15 · NULL compared with NULL

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [NULL and three-valued logic](../../modules/m01/null-semantics/README.md)

What does this query return on both engines?

```sql
SELECT CASE WHEN NULL = NULL THEN 'yes' ELSE 'no' END;
```

- A. `yes`
- B. `NULL`
- C. `no`
- D. `an error`

### QJ16 · The missing-value marker

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [NULL and three-valued logic](../../modules/m01/null-semantics/README.md)

Enter the SQL keyword that represents a missing or unknown value.

### QJ17 · Quoted identifiers

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Naming and identifiers](../../modules/m01/naming-and-identifiers/README.md)

In PostgreSQL, a table was created as "Products" with double quotes. Which query finds it?

- A. `SELECT * FROM Products`
- B. `SELECT * FROM "Products"`
- C. `SELECT * FROM products`
- D. `SELECT * FROM 'Products'`

### QJ18 · Choose the columns

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [SELECT and column lists](../../modules/m02/select-columns/README.md)

Which query returns only the sku and name of every product?

- A. `SELECT sku, name FROM products`
- B. `SELECT * FROM products`
- C. `SELECT * FROM products WHERE sku AND name`
- D. `SELECT products(sku, name)`

### QJ19 · Filter with WHERE

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [Filtering with WHERE](../../modules/m02/where-filters/README.md)

How many rows does this query return? Enter the number.

```sql
SELECT order_id FROM orders WHERE status = 'shipped';
```

### QJ20 · Find missing values

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Filtering NULL values](../../modules/m02/null-filters/README.md)

Which condition finds rows whose discount column is missing?

- A. `WHERE discount = NULL`
- B. `WHERE discount = 0`
- C. `WHERE discount = ''`
- D. `WHERE discount IS NULL`

### QJ21 · BETWEEN is inclusive

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

How many products does this query count? Enter the number.

```sql
SELECT count(*) FROM products WHERE unit_price_cents BETWEEN 1290 AND 1990;
```

### QJ22 · LIKE wildcards

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

Which pattern matches every SKU that starts with CAB- followed by exactly three characters?

- A. `'CAB-%%%'`
- B. `'CAB-*'`
- C. `'CAB-___'`
- D. `'CAB-???'`

### QJ23 · Match a list of values

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

Which condition is equivalent to status = 'pending' OR status = 'cancelled'?

- A. `status BETWEEN 'pending' AND 'cancelled'`
- B. `status IN ('pending', 'cancelled')`
- C. `status LIKE 'pending, cancelled'`
- D. `status = ('pending', 'cancelled')`

### QJ24 · Default sort direction

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Sorting with ORDER BY](../../modules/m02/order-by/README.md)

ORDER BY unit_price_cents without ASC or DESC sorts how?

- A. Ascending, lowest first
- B. Descending, highest first
- C. In insertion order
- D. Randomly

### QJ25 · Order without ORDER BY

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [Sorting with ORDER BY](../../modules/m02/order-by/README.md)

Without ORDER BY, a query always returns rows in primary key order.

### QJ26 · Cheapest product

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [Sorting with ORDER BY](../../modules/m02/order-by/README.md)

What sku does this query return? Enter it exactly.

```sql
SELECT sku FROM products ORDER BY unit_price_cents LIMIT 1;
```

### QJ27 · Second page of results

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [LIMIT and OFFSET](../../modules/m02/limit-offset/README.md)

With pages of 5 rows, which clause returns the second page?

- A. `LIMIT 10 OFFSET 5`
- B. `LIMIT 5 OFFSET 5`
- C. `LIMIT 5 OFFSET 10`
- D. `LIMIT 2 OFFSET 5`

### QJ28 · Distinct statuses

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [DISTINCT and duplicates](../../modules/m02/distinct/README.md)

How many rows does this query return? Enter the number.

```sql
SELECT DISTINCT status FROM orders;
```

### QJ29 · CASE without ELSE

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [CASE expressions](../../modules/m02/case-expressions/README.md)

A CASE expression has no ELSE and no WHEN matches. What is the result?

- A. `0`
- B. `''`
- C. An error
- D. `NULL`

### QJ30 · Concatenate text

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Text functions](../../modules/m02/text-functions/README.md)

Which operator joins two text values on both SQLite and PostgreSQL?

- A. `+`
- B. `&`
- C. `||`
- D. `.`

### QJ31 · Text length

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [Text functions](../../modules/m02/text-functions/README.md)

What number does this query return?

```sql
SELECT length('CAB-001');
```

### QJ32 · ISO dates sort correctly

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Date and time functions](../../modules/m02/date-time-functions/README.md)

Why does the dataset write dates as YYYY-MM-DD?

- A. Text comparison then matches date order
- B. It is shorter than other formats
- C. It is the only format SQL accepts
- D. It hides the time zone

### QJ33 · Arithmetic in the select list

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [SELECT and column lists](../../modules/m02/select-columns/README.md)

What does this query return for order 1, product 1?

```sql
SELECT quantity * unit_price_cents FROM order_items WHERE order_id = 1 AND product_id = 1;
```

- A. `1290`
- B. `2580`
- C. `1292`
- D. `3870`

### QJ34 · AND before OR

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Filtering with WHERE](../../modules/m02/where-filters/README.md)

Without parentheses, how is a OR b AND c evaluated?

- A. `(a OR b) AND c`
- B. Left to right with equal precedence
- C. `a OR (b AND c)`
- D. It is a syntax error

### QJ35 · Not equal

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Filtering with WHERE](../../modules/m02/where-filters/README.md)

Which operator means not equal in standard SQL?

- A. `<>`
- B. `=/=`
- C. `NOT=`
- D. `~=`

### QJ36 · count(*) versus count(column)

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../modules/m03/count-variants/README.md)

What is the difference between count(*) and count(email)?

- A. None; they always match
- B. count(email) skips rows where email is NULL
- C. count(*) skips duplicate rows
- D. count(email) counts distinct emails

### QJ37 · Total quantity

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [Aggregate functions](../../modules/m03/aggregate-functions/README.md)

What value does this query return?

```sql
SELECT sum(quantity) FROM order_items;
```

### QJ38 · One row per group

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [GROUP BY](../../modules/m03/group-by/README.md)

How many rows does this query return?

```sql
SELECT category_id, count(*) FROM products GROUP BY category_id;
```

- A. `1`
- B. `12`
- C. `4`
- D. `3`

### QJ39 · WHERE or HAVING

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Filtering groups with HAVING](../../modules/m03/having/README.md)

Which clause filters groups by an aggregate such as count(*) > 1?

- A. `WHERE`
- B. `ORDER BY`
- C. `GROUP BY`
- D. `HAVING`

### QJ40 · avg ignores NULLs

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [Aggregate functions](../../modules/m03/aggregate-functions/README.md)

avg(column) treats NULL values as zero.

### QJ41 · Customers who ordered

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../modules/m03/count-variants/README.md)

What number does this query return?

```sql
SELECT count(DISTINCT customer_id) FROM orders;
```

### QJ42 · A column outside GROUP BY

Difficulty: Intermediate · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Grouping pitfalls](../../modules/m03/grouping-pitfalls/README.md)

SELECT category_id, name, count(*) FROM products GROUP BY category_id; What happens?

- A. PostgreSQL rejects it; SQLite returns an arbitrary name per group
- B. Both engines return the first name alphabetically
- C. Both engines reject it
- D. Both engines list every name

### QJ43 · Count with a condition

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Conditional aggregation](../../modules/m03/conditional-aggregation/README.md)

Which expression counts only shipped orders inside one aggregate query?

- A. `count(status = 'shipped')`
- B. `sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END)`
- C. `count(*) WHERE status = 'shipped'`
- D. `max(status = 'shipped')`

### QJ44 · Round a report value

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Building summary reports](../../modules/m03/summary-reports/README.md)

Why should a report divide money in cents only at the end, after summing?

- A. Division is not allowed in GROUP BY
- B. Integers cannot be divided
- C. Rounding errors do not accumulate row by row
- D. It is required by the SQL standard

### QJ45 · Customers with several orders

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [Filtering groups with HAVING](../../modules/m03/having/README.md)

How many rows does this query return? Enter the number.

```sql
SELECT customer_id FROM orders GROUP BY customer_id HAVING count(*) > 1;
```

### QJ46 · Inner join result

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [INNER JOIN](../../modules/m04/inner-join/README.md)

customers JOIN orders ON orders.customer_id = customers.customer_id. Which customers appear?

- A. Only customers with at least one order
- B. Every customer, with NULL for missing orders
- C. Only customers without orders
- D. Every customer combined with every order

### QJ47 · Left join keeps every customer

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [LEFT JOIN and missing matches](../../modules/m04/left-join/README.md)

How many rows does this query return? Enter the number.

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id;
```

### QJ48 · Filter placement in a left join

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [LEFT JOIN and missing matches](../../modules/m04/left-join/README.md)

A LEFT JOIN from customers to orders adds WHERE o.status = 'pending'. What happens to customers without orders?

- A. They stay with NULLs
- B. They appear twice
- C. They are removed by the WHERE
- D. The query fails

### QJ49 · Missing join condition

Difficulty: Foundational · Recommended seniority: Junior · Format: Short text.

Curriculum references: [CROSS JOIN and accidental Cartesian products](../../modules/m04/cross-join/README.md)

How many rows does this query return? Enter the number.

```sql
SELECT p.sku, c.name FROM products p, categories c;
```

### QJ50 · Join a table to itself

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Self joins](../../modules/m04/self-join/README.md)

What is required to join products to itself?

- A. A special SELF JOIN keyword
- B. Two different aliases for the same table
- C. A temporary copy of the table
- D. A foreign key to itself

### QJ51 · UNION or UNION ALL

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md)

Which statement about UNION and UNION ALL is correct?

- A. UNION ALL removes duplicates
- B. They differ only in speed
- C. UNION requires the same table on both sides
- D. UNION removes duplicates and UNION ALL keeps them

### QJ52 · Compatible columns

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md)

The two queries of a UNION must return the same number of columns.

### QJ53 · Customers without orders

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Semi-joins and anti-joins](../../modules/m04/semi-anti-joins/README.md)

Which query lists customers who never ordered?

- A. `SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL`
- B. `SELECT c.name FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL`
- C. `SELECT c.name FROM customers c JOIN orders o ON o.customer_id <> c.customer_id`
- D. `SELECT name FROM customers WHERE customer_id = NULL`

### QJ54 · Count after a join

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Joins with aggregation](../../modules/m04/joins-with-aggregation/README.md)

customers LEFT JOIN orders, grouped by customer. Which aggregate shows 0 for a customer without orders?

- A. `count(*)`
- B. `sum(1)`
- C. `count(o.order_id)`
- D. `count(c.customer_id)`

### QJ55 · Create a table

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [CREATE TABLE](../../modules/m06/create-table/README.md)

Which statement creates a table with a primary key and a required name?

- A. `ALTER TABLE tags ADD COLUMN name TEXT`
- B. `CREATE TABLE tags (tag_id INTEGER PRIMARY KEY, name TEXT NOT NULL)`
- C. `CREATE INDEX tags ON products (name)`
- D. `INSERT INTO tags (tag_id, name) VALUES (1, 'new')`

### QJ56 · Default values

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [NOT NULL and DEFAULT](../../modules/m06/not-null-default/README.md)

products.active is declared NOT NULL DEFAULT 1. An INSERT omits active. What is stored?

- A. `1`
- B. `NULL`
- C. `0`
- D. An error

### QJ57 · A CHECK constraint

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

Which constraint rejects a negative price?

- A. `UNIQUE (unit_price_cents)`
- B. `NOT NULL`
- C. `DEFAULT 0`
- D. `CHECK (unit_price_cents >= 0)`

### QJ58 · UNIQUE and NULL

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

A UNIQUE column accepts several rows with NULL on both SQLite and PostgreSQL by default.

### QJ59 · Insert with explicit columns

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [INSERT](../../modules/m07/insert/README.md)

Why list the columns in INSERT INTO warehouses (warehouse_id, code, name) VALUES (...)?

- A. It is required by SQLite
- B. It makes the insert faster
- C. It survives column reordering and allows defaults
- D. It skips constraint checks

### QJ60 · UPDATE without WHERE

Difficulty: Foundational · Recommended seniority: Junior · Format: True or false.

Curriculum references: [UPDATE](../../modules/m07/update/README.md)

UPDATE products SET active = 0; changes only the first product.

### QJ61 · Check before deleting

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [DELETE](../../modules/m07/delete/README.md)

What is the safest first step before DELETE FROM stock_movements WHERE reason = 'adjustment'?

- A. Drop the foreign keys
- B. Run SELECT with the same WHERE
- C. Delete without WHERE and reload
- D. Disable constraints

### QJ62 · Undo a transaction

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Transactions and ACID](../../modules/m07/transactions/README.md)

Inside BEGIN, an UPDATE changed the wrong rows. Which statement discards it?

- A. `COMMIT`
- B. `END`
- C. `UNDO`
- D. `ROLLBACK`

### QJ63 · Atomicity

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [Transactions and ACID](../../modules/m07/transactions/README.md)

An order insert and a stock update run in one transaction, and the second fails. What does atomicity guarantee?

- A. Either both changes persist or neither does
- B. The first change is always kept
- C. The failed statement is retried
- D. Other users see the first change

### QJ64 · Spot an injection risk

Difficulty: Foundational · Recommended seniority: Junior · Format: Single choice.

Curriculum references: [SQL injection](../../modules/m10/sql-injection/README.md)

An application builds "SELECT * FROM customers WHERE email = '" + input + "'". What is the risk?

- A. Slow queries only
- B. None if the input is short
- C. Input can rewrite the query
- D. The database file grows

## Answer key

**QJ01 · Answer:** B.

B is correct: the DBMS enforces rules, answers queries and coordinates concurrent changes. A, C and D describe things a DBMS does not guarantee.

**QJ02 · Answer:** C.

C: a row is one fact about one product, and each column holds one attribute of it.

**QJ03 · Answer:** A.

A: SQLite is an embedded library that reads and writes a local file; PostgreSQL is a server reached over a connection.

**QJ04 · Answer:** `sqlite_version` (letter case ignored).

SELECT sqlite_version(); returns the version of the library that runs the query, which may differ from the command-line tool you installed separately.

**QJ05 · Answer:** D.

D: backslash commands are handled by psql itself, not sent to the server; \q quits.

**QJ06 · Answer:** `4`.

The dataset has four categories: Cables, Hand Tools, Office Supplies and Storage.

**QJ07 · Answer:** false.

False: practice only on a disposable database with the fictional dataset; an undo plan is not a substitute for isolation.

**QJ08 · Answer:** B.

B: naming columns keeps the query correct when columns are added or reordered.

**QJ09 · Answer:** A.

A: the key identifies each row uniquely; it says nothing about sort order or meaning.

**QJ10 · Answer:** false.

False: category_id is the primary key, so inserting a duplicate fails on both engines.

**QJ11 · Answer:** C.

C: a product cannot point to a category that does not exist. SQLite enforces this only with PRAGMA foreign_keys = ON.

**QJ12 · Answer:** D.

D: binary floating point cannot represent most decimal fractions exactly; integer cents stay exact on both engines.

**QJ13 · Answer:** B.

B: INTEGER affinity converts text that looks like an integer. Text such as 'abc' would be stored as text; STRICT tables reject it.

**QJ14 · Answer:** A.

A: PostgreSQL validates dates and rejects February 30. SQLite has no date type and would store the text unless a CHECK rejects it.

**QJ15 · Answer:** C.

C: NULL = NULL is unknown, not true, so CASE takes the ELSE branch.

**QJ16 · Answer:** `null` (letter case ignored).

NULL marks a missing or unknown value; it is not zero and not an empty string.

**QJ17 · Answer:** B.

B: quoted identifiers keep their exact case; unquoted names fold to lower case. Prefer unquoted snake_case names.

**QJ18 · Answer:** A.

A lists the two columns in the select list. B returns every column, C filters rows instead, and D is not valid SQL.

**QJ19 · Answer:** `3`.

Orders 1, 2 and 5 are shipped.

**QJ20 · Answer:** D.

D: only IS NULL tests for NULL; = NULL is never true and the other options compare with real values.

**QJ21 · Answer:** `3`.

BETWEEN includes both limits: 1290, 1690 and 1990 are inside, and 2190 is above the range.

**QJ22 · Answer:** C.

C: _ matches exactly one character, so three underscores match three. % would match any length.

**QJ23 · Answer:** B.

B: IN tests membership in the list. BETWEEN compares a range of text values, which is not the same.

**QJ24 · Answer:** A.

A: ascending is the default. Use DESC for highest first.

**QJ25 · Answer:** false.

False: without ORDER BY the order is not guaranteed and can change with plans, indexes or versions.

**QJ26 · Answer:** `OFF-001`.

OFF-001, the sticky notes pack at 450 cents, is the cheapest product.

**QJ27 · Answer:** B.

B: OFFSET skips the first 5 rows and LIMIT takes the next 5. Keep an ORDER BY so pages are stable.

**QJ28 · Answer:** `3`.

Six orders use three different statuses: shipped, pending and cancelled.

**QJ29 · Answer:** D.

D: a CASE without ELSE yields NULL when nothing matches.

**QJ30 · Answer:** C.

C: || is the standard concatenation operator. + is arithmetic, and & is a bitwise operator in PostgreSQL.

**QJ31 · Answer:** `7`.

length counts characters: CAB-001 has seven.

**QJ32 · Answer:** A.

A: in SQLite dates are text, and ISO 8601 text sorts and compares in date order; PostgreSQL also reads it unambiguously.

**QJ33 · Answer:** B.

B: quantity 2 times 1290 cents is 2580.

**QJ34 · Answer:** C.

C: AND binds more tightly than OR. Write the parentheses to make intent explicit.

**QJ35 · Answer:** A.

A: <> is standard; both engines also accept !=.

**QJ36 · Answer:** B.

B: count(*) counts rows; count(column) counts only rows where the column is not NULL.

**QJ37 · Answer:** `31`.

The twelve order lines add up to 31 units.

**QJ38 · Answer:** C.

C: GROUP BY returns one row per distinct category_id, and there are four.

**QJ39 · Answer:** D.

D: WHERE filters rows before grouping and cannot use aggregates; HAVING filters groups after.

**QJ40 · Answer:** false.

False: aggregate functions other than count(*) skip NULLs, so the average uses only the known values.

**QJ41 · Answer:** `4`.

Customers 1, 2, 3 and 4 placed orders; Elena (5) did not.

**QJ42 · Answer:** A.

A: PostgreSQL requires name to be grouped or aggregated; SQLite accepts it and returns a name from some row of each group.

**QJ43 · Answer:** B.

B adds 1 for each shipped order and 0 otherwise. count(status = 'shipped') would count true and false alike, because neither is NULL.

**QJ44 · Answer:** C.

C: summing exact integers and converting once avoids accumulating rounding on every row.

**QJ45 · Answer:** `2`.

Ana and Bruno have two orders each; the others have one or none.

**QJ46 · Answer:** A.

A: an inner join keeps only matching pairs, so customers without orders disappear.

**QJ47 · Answer:** `7`.

Six orders give six rows, and Elena, who has no order, adds one row with NULLs.

**QJ48 · Answer:** C.

C: their o.status is NULL, so the WHERE removes them. Put the condition in ON to keep every customer.

**QJ49 · Answer:** `48`.

Without a join condition every one of the 12 products pairs with each of the 4 categories: 48 rows.

**QJ50 · Answer:** B.

B: two aliases let the query refer to each copy of the table separately.

**QJ51 · Answer:** D.

D: UNION removes duplicate rows, which costs extra work; UNION ALL keeps every row.

**QJ52 · Answer:** true.

True: set operations combine rows column by column, so the column counts must match and the types must be compatible.

**QJ53 · Answer:** A.

A: the LEFT JOIN keeps every customer and IS NULL keeps those without a match. Elena Mock is the only one.

**QJ54 · Answer:** C.

C: count(o.order_id) skips the NULL produced by the left join; count(*) would count that row as 1.

**QJ55 · Answer:** B.

B declares the key and NOT NULL. A adds a column to an existing table, C creates an index, and D inserts a row.

**QJ56 · Answer:** A.

A: the default fills the omitted column, so the NOT NULL constraint is satisfied.

**QJ57 · Answer:** D.

D: CHECK rejects rows for which the condition is false.

**QJ58 · Answer:** true.

True: NULLs are not equal to each other, so they do not collide. PostgreSQL 15 added UNIQUE NULLS NOT DISTINCT to change this.

**QJ59 · Answer:** C.

C: naming columns makes the statement independent of column order and lets omitted columns take defaults.

**QJ60 · Answer:** false.

False: without WHERE every row changes. Run the WHERE as a SELECT first.

**QJ61 · Answer:** B.

B: running the same WHERE as a SELECT shows exactly which rows would be deleted.

**QJ62 · Answer:** D.

D: ROLLBACK discards every change since BEGIN; COMMIT would make them permanent.

**QJ63 · Answer:** A.

A: after a rollback neither change remains, so the data is never half updated.

**QJ64 · Answer:** C.

C: concatenated input can change the meaning of the SQL. Use parameters instead.

## Navigation

[Guide](../../README.md) · [Next: Mid-level quizzes](../../quizzes/mid/README.md)
