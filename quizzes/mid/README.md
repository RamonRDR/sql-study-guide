# Mid-level quizzes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Mid-level concepts with 64 deterministic quizzes

## Prerequisites

[The inventory practice dataset](../../modules/m00/inventory-dataset/README.md)

## Instructions

Answer each question before you open the answer key. A correct answer earns one point, anything else earns zero; report your score as x/64. Single-choice answers are option letters, true-or-false answers are true or false, and short-text answers must match an accepted value exactly, or ignoring letter case where the key says so. Queries refer to the fictional practice dataset on a disposable database. The score is self-assessment, not a certification.

[Canonical catalog](../../curriculum/assessment-catalog.json) · [Technical specification](../../docs/specs/quizzes-exercises/README.md)

## Questions

### QM01 · Scalar subquery with several rows

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Scalar subqueries](../../modules/m05/scalar-subqueries/README.md)

A scalar subquery returns two rows. What happens?

- A. Both engines return the first row
- B. PostgreSQL fails; SQLite uses the first row
- C. Both engines fail
- D. Both engines return NULL

### QM02 · Most expensive product

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Scalar subqueries](../../modules/m05/scalar-subqueries/README.md)

What sku does this query return?

```sql
SELECT sku FROM products WHERE unit_price_cents = (SELECT max(unit_price_cents) FROM products);
```

### QM03 · NOT IN with a NULL

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [IN and EXISTS subqueries](../../modules/m05/in-exists-subqueries/README.md)

The subquery of WHERE x NOT IN (SELECT y FROM t) returns 1 and NULL. How many rows pass for x = 2?

- A. `0`
- B. `1`
- C. `2`
- D. An error

### QM04 · Correlated subquery

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Correlated subqueries](../../modules/m05/correlated-subqueries/README.md)

What makes a subquery correlated?

- A. It uses GROUP BY
- B. It appears in FROM
- C. It references a column of the outer query
- D. It returns one row

### QM05 · Above the category average

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Correlated subqueries](../../modules/m05/correlated-subqueries/README.md) · [Semi-joins and anti-joins](../../modules/m04/semi-anti-joins/README.md)

Which query lists products priced above the average of their own category?

- A. `SELECT sku FROM products WHERE unit_price_cents > (SELECT avg(unit_price_cents) FROM products)`
- B. `SELECT sku FROM products p WHERE unit_price_cents > (SELECT avg(unit_price_cents) FROM products q WHERE q.category_id = p.category_id)`
- C. `SELECT sku FROM products WHERE EXISTS (SELECT avg(unit_price_cents) FROM products)`
- D. `SELECT sku FROM products WHERE unit_price_cents > avg(unit_price_cents) GROUP BY category_id`

### QM06 · Aggregate of aggregates

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Derived tables](../../modules/m05/derived-tables/README.md)

How do you get the largest order total when totals come from sum(quantity * unit_price_cents) per order?

- A. max(sum(quantity * unit_price_cents)) in one SELECT
- B. ORDER BY sum(...) without GROUP BY
- C. HAVING max(...)
- D. Group in a subquery, then max over it

### QM07 · Why use a CTE

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Common table expressions](../../modules/m05/common-table-expressions/README.md)

What is the main benefit of WITH totals AS (...) SELECT ... FROM totals?

- A. It names a step and makes the query readable
- B. It saves the result for later sessions
- C. It always runs faster than a subquery
- D. It creates an index

### QM08 · Recursive CTE count

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Recursive CTEs](../../modules/m05/recursive-ctes/README.md)

How many rows does this query return?

```sql
WITH RECURSIVE n(v) AS (SELECT 1 UNION ALL SELECT v + 1 FROM n WHERE v < 5) SELECT v FROM n;
```

### QM09 · Stopping a recursive CTE

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Recursive CTEs](../../modules/m05/recursive-ctes/README.md)

A recursive CTE without a terminating condition stops automatically after 100 rows on both engines.

### QM10 · Window versus GROUP BY

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Window function basics](../../modules/m05/window-basics/README.md)

How does sum(...) OVER (PARTITION BY category_id) differ from GROUP BY category_id?

- A. It returns one row per category
- B. It cannot use sum
- C. It keeps every row and repeats the category total
- D. It requires HAVING

### QM11 · rank versus dense_rank

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Ranking functions](../../modules/m05/ranking-functions/README.md)

Values 30, 20, 20, 10 are ranked in descending order. What does rank() return for 10?

- A. `1`
- B. `2`
- C. `3`
- D. `4`

### QM12 · Top product per category

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Ranking functions](../../modules/m05/ranking-functions/README.md)

You need exactly one most expensive product per category, even with ties. Which function fits?

- A. `row_number()`
- B. `rank()`
- C. `dense_rank()`
- D. `count(*)`

### QM13 · Default window frame

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Running totals and frames](../../modules/m05/running-totals/README.md)

With ORDER BY and no frame clause, which frame does sum(...) OVER use?

- A. `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW`
- B. `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`
- C. `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`
- D. The whole partition, unordered

### QM14 · Running stock

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Running totals and frames](../../modules/m05/running-totals/README.md)

What is the last value of the running total for product 7?

```sql
SELECT movement_id, sum(quantity) OVER (ORDER BY movement_id) FROM stock_movements WHERE product_id = 7 ORDER BY movement_id;
```

### QM15 · lag on the first row

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [LAG, LEAD and period comparisons](../../modules/m05/lag-lead/README.md)

What does lag(ordered_on) OVER (ORDER BY ordered_on) return on the first row?

- A. The same date
- B. The last date
- C. `NULL`
- D. An error

### QM16 · Filter on a window result

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Window function basics](../../modules/m05/window-basics/README.md)

Why does WHERE row_number() OVER (ORDER BY sku) = 1 fail?

- A. row_number needs PARTITION BY
- B. Windows are evaluated after WHERE
- C. SQLite has no row_number
- D. = cannot compare integers

### QM17 · ON DELETE behaviour

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md)

order_items references orders with ON DELETE CASCADE. What happens when an order is deleted?

- A. Its items are deleted too
- B. Its items keep a dangling order_id
- C. The items get order_id NULL
- D. The delete is always refused

### QM18 · Add a required column

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [ALTER TABLE](../../modules/m06/alter-table/README.md)

ALTER TABLE products ADD COLUMN weight_g INTEGER NOT NULL; fails on a table with rows. Why?

- A. INTEGER is not allowed in ALTER TABLE
- B. Columns cannot be added to tables with data
- C. Existing rows would hold NULL
- D. The name is too long

### QM19 · SQLite ALTER TABLE limits

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [ALTER TABLE](../../modules/m06/alter-table/README.md) · [Schema migration basics](../../modules/m06/schema-migrations/README.md)

SQLite can add a CHECK constraint to an existing table with ALTER TABLE ADD CONSTRAINT.

### QM20 · Dropping a referenced table

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Dropping objects safely](../../modules/m06/dropping-safely/README.md)

In PostgreSQL, DROP TABLE categories; while products references it. What happens?

- A. Both tables are dropped
- B. The drop is refused
- C. products.category_id becomes NULL
- D. Only the rows are deleted

### QM21 · What a view stores

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Views](../../modules/m06/views/README.md)

What does a regular view store?

- A. A copy of the rows at creation time
- B. An index
- C. Permissions only
- D. The query definition

### QM22 · Generated columns

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Generated columns](../../modules/m06/generated-columns/README.md)

A table has total GENERATED ALWAYS AS (qty * price) STORED. What happens on UPDATE t SET total = 0?

- A. An error: generated columns cannot be assigned
- B. total becomes 0 until the next insert
- C. qty becomes 0
- D. The statement is ignored

### QM23 · Order of migration steps

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Schema migration basics](../../modules/m06/schema-migrations/README.md)

You must rename a column used by an application. Which order is safest?

- A. Rename, then deploy the code later
- B. Drop the column and recreate it
- C. Add the new column, backfill, switch the code, drop the old one
- D. Edit the table file directly

### QM24 · Name the constraint

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

Which constraint keyword makes the database reject a second customer with the same email? Enter one word.

### QM25 · CHECK and NULL

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

CHECK (quantity > 0) rejects a row whose quantity is NULL.

### QM26 · ON CONFLICT target

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [UPSERT with ON CONFLICT](../../modules/m07/upsert/README.md)

What does the column list in ON CONFLICT (sku) DO UPDATE refer to?

- A. Columns to update
- B. A unique constraint or index whose violation triggers the update
- C. Columns to return
- D. A foreign key

### QM27 · excluded in an upsert

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [UPSERT with ON CONFLICT](../../modules/m07/upsert/README.md)

In ON CONFLICT (category_id) DO UPDATE SET name = excluded.name, what is excluded.name?

- A. The name from the row you tried to insert
- B. The name currently stored
- C. A deleted name
- D. NULL

### QM28 · RETURNING the new key

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [RETURNING](../../modules/m07/returning/README.md)

What value does this statement return?

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub') RETURNING code;
```

### QM29 · Update from another table

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [UPDATE](../../modules/m07/update/README.md)

Which UPDATE sets active = 0 for products of supplier 3 in a way both engines accept?

- A. `UPDATE products JOIN suppliers USING (supplier_id) SET active = 0`
- B. `UPDATE products SET active = 0 FROM suppliers`
- C. `UPDATE products, suppliers SET active = 0 WHERE supplier_id = 3`
- D. `UPDATE products SET active = 0 WHERE supplier_id = 3`

### QM30 · Savepoints

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Savepoints and error recovery](../../modules/m07/savepoints/README.md)

Inside a transaction, ROLLBACK TO SAVEPOINT s1 runs. What is undone?

- A. The whole transaction
- B. Nothing; it only names a point
- C. Changes made after s1
- D. Changes made before s1

### QM31 · Default PostgreSQL isolation

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md)

Which isolation level does PostgreSQL use by default?

- A. `READ UNCOMMITTED`
- B. `READ COMMITTED`
- C. `REPEATABLE READ`
- D. `SERIALIZABLE`

### QM32 · A non-repeatable read

Difficulty: Advanced · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md)

In READ COMMITTED, a transaction reads a price twice and gets different values. Why?

- A. Another transaction committed a change between the reads
- B. The first read saw uncommitted data
- C. The index was rebuilt
- D. The query used a cache

### QM33 · Lost update

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

Two sessions read stock 10, each subtracts 1 in the application and writes 9. How do you prevent the lost update?

- A. Read the value twice
- B. Use a bigger integer type
- C. UPDATE ... SET qty = qty - 1 in the database
- D. Add an index on qty

### QM34 · SQLite writers

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

SQLite allows only one writer at a time per database file.

### QM35 · DELETE with a subquery

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [DELETE](../../modules/m07/delete/README.md)

Which statement deletes stock movements of inactive products?

- A. `DELETE stock_movements JOIN products USING (product_id) WHERE active = 0`
- B. `DELETE FROM stock_movements WHERE product_id IN (SELECT product_id FROM products WHERE active = 0)`
- C. `DELETE FROM stock_movements, products WHERE active = 0`
- D. `DELETE * FROM stock_movements WHERE active = 0`

### QM36 · Statement to finish a transaction

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Transactions and ACID](../../modules/m07/transactions/README.md)

Enter the statement that makes the changes of the current transaction permanent, without the semicolon.

### QM37 · Entity or attribute

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [From requirements to entities](../../modules/m08/requirements-to-entities/README.md)

Suppliers have a name, a country and many products. How should supplier be modelled?

- A. A table referenced by products
- B. A text column repeated in products
- C. A comma-separated list in products
- D. A view

### QM38 · Cardinality

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [ER diagrams and cardinality](../../modules/m08/er-diagrams/README.md)

One order has many order items and each item belongs to one order. Where does the foreign key go?

- A. orders.item_id
- B. order_items.order_id
- C. A separate table only
- D. Both tables

### QM39 · Many-to-many

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Many-to-many relationships](../../modules/m08/many-to-many/README.md)

Products can have many tags and tags apply to many products. What is the usual design?

- A. A tags column holding a list
- B. tag1, tag2, tag3 columns
- C. A product_tags table with (product_id, tag_id) as its key
- D. A foreign key from tags to products

### QM40 · First normal form

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [First normal form](../../modules/m08/first-normal-form/README.md)

Which column violates first normal form?

- A. `email = 'ana@example.com'`
- B. `unit_price_cents = 1290`
- C. `ordered_on = '2026-01-05'`
- D. `phones = '555-0100, 555-0101'`

### QM41 · Transitive dependency

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Second and third normal forms](../../modules/m08/second-third-normal-forms/README.md)

A products table stores supplier_id and supplier_country. Which normal form does this break?

- A. `1NF`
- B. `2NF`
- C. `3NF`
- D. None

### QM42 · Partial dependency

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Second and third normal forms](../../modules/m08/second-third-normal-forms/README.md)

order_items has the key (order_id, product_id) and also stores product_name. Which form is broken?

- A. `1NF`
- B. `2NF`
- C. `3NF`
- D. `BCNF`

### QM43 · Price at the time of sale

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Second and third normal forms](../../modules/m08/second-third-normal-forms/README.md)

Storing unit_price_cents in order_items breaks 3NF because products already has a price.

### QM44 · When to denormalize

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Denormalization trade-offs](../../modules/m08/denormalization/README.md)

What should come before denormalizing a table for speed?

- A. Measuring the query and trying indexes
- B. Removing all foreign keys
- C. Converting every column to text
- D. Nothing; it is always faster

### QM45 · BCNF

Difficulty: Advanced · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [BCNF and when to stop](../../modules/m08/bcnf-and-limits/README.md)

What does Boyce-Codd normal form require beyond 3NF?

- A. No NULLs
- B. A surrogate key
- C. Only two columns per table
- D. Every determinant is a superkey

### QM46 · Count the dataset tables

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Reviewing a data model](../../modules/m08/model-review/README.md)

How many tables does the practice dataset define? Enter the number.

### QM47 · Logical processing order

Difficulty: Foundational · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [How a query is executed](../../modules/m09/query-execution/README.md)

In which logical order are these clauses applied?

- A. `SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY`
- B. `FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY`
- C. `FROM, SELECT, WHERE, ORDER BY, GROUP BY, HAVING`
- D. `WHERE, FROM, SELECT, GROUP BY, ORDER BY, HAVING`

### QM48 · What an index costs

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [B-tree indexes](../../modules/m09/btree-indexes/README.md)

What is the main cost of adding an index?

- A. Queries return different rows
- B. Reads become slower
- C. Slower writes and extra storage
- D. Constraints stop working

### QM49 · Leading column of an index

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Composite and covering indexes](../../modules/m09/composite-indexes/README.md)

An index on (product_id, moved_on) exists. Which filter can use it most directly?

- A. `WHERE product_id = 1 AND moved_on >= '2026-01-03'`
- B. `WHERE moved_on >= '2026-01-03'`
- C. `WHERE quantity > 0`
- D. `WHERE reason = 'sale'`

### QM50 · Function on an indexed column

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md)

An index exists on customers.email. Why may WHERE lower(email) = 'ana@example.com' not use it?

- A. lower is not allowed in WHERE
- B. The index holds email, not lower(email)
- C. Emails cannot be indexed
- D. The table is too small

### QM51 · Plans on tiny tables

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Reading execution plans](../../modules/m09/execution-plans/README.md)

On a table with a few rows, a full scan in the plan always means an index is missing.

### QM52 · The N+1 pattern

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [N+1 queries and batching](../../modules/m09/n-plus-one/README.md)

An application loads 50 orders and then runs one query per order for its items. What is the usual fix?

- A. Add more connections
- B. Cache each query result forever
- C. Run the queries in random order
- D. Load the items with one joined or IN query

### QM53 · Keyset pagination

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Keyset pagination](../../modules/m09/keyset-pagination/README.md)

Why can WHERE order_id > :last ORDER BY order_id LIMIT 20 beat OFFSET for deep pages?

- A. It seeks past skipped rows instead of reading them
- B. It returns more rows
- C. It needs no index
- D. It allows jumping to any page number

### QM54 · Refresh planner statistics

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md)

Enter the SQL command that both engines use to refresh planner statistics.

### QM55 · Placeholders for values

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Parameterized queries](../../modules/m10/parameterized-queries/README.md)

What can a parameter placeholder replace in a statement?

- A. A table name
- B. A column name in ORDER BY
- C. A value such as an email
- D. A whole WHERE clause

### QM56 · Python sqlite3 parameters

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Python sqlite3 module (optional)](../../modules/m10/python-sqlite3/README.md)

Which call passes the email safely with Python's sqlite3 module?

- A. `cur.execute("SELECT name FROM customers WHERE email = '%s'" % email)`
- B. `cur.execute("SELECT name FROM customers WHERE email = ?", (email,))`
- C. `cur.execute("SELECT name FROM customers WHERE email = ?")`
- D. `cur.execute(f"SELECT name FROM customers WHERE email = '{email}'")`

### QM57 · Stop a psql script on error

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Scripting with psql](../../modules/m10/psql-scripting/README.md)

Which psql setting makes a script stop at the first error with a non-zero exit status?

- A. `\set ON_ERROR_STOP on`
- B. `\timing on`
- C. `\pset null NULL`
- D. `\x on`

### QM58 · Least privilege

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

A reporting application only reads products and orders. Which grant fits?

- A. `ALTER ROLE report_app SUPERUSER`
- B. `GRANT ALL ON ALL TABLES IN SCHEMA public TO report_app`
- C. `ALTER TABLE products OWNER TO report_app`
- D. `GRANT SELECT ON products, orders TO report_app`

### QM59 · Credentials in the repository

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: True or false.

Curriculum references: [Connection settings and secrets](../../modules/m10/connection-secrets/README.md)

Committing a database password is acceptable if the repository is private.

### QM60 · A backup you can trust

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Backup and restore](../../modules/m10/backup-restore/README.md)

What proves that a backup is usable?

- A. The file exists
- B. The file is large
- C. A test restore followed by checks
- D. The backup command printed no error

### QM61 · Data minimization

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Sensitive data and privacy](../../modules/m10/data-privacy/README.md)

A test database needs realistic customers. What is the safest source?

- A. A copy of production
- B. Generated fictional rows with reserved domains
- C. Production data with names shuffled
- D. A public data leak

### QM62 · Count injected rows

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Short text.

Curriculum references: [Parameterized queries](../../modules/m10/parameterized-queries/README.md)

A vulnerable query appends an input to WHERE email = '...'. The input is x' OR '1'='1. How many customers does the resulting query return?

```sql
SELECT name FROM customers WHERE email = 'x' OR '1'='1';
```

### QM63 · FULL JOIN support

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [RIGHT and FULL OUTER JOIN](../../modules/m04/right-full-join/README.md)

Which SQLite version is the first to accept RIGHT and FULL OUTER JOIN?

- A. `3.25.0`
- B. `3.35.0`
- C. `3.39.0`
- D. `3.44.0`

### QM64 · Join fan-out

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: Single choice.

Curriculum references: [Grouping pitfalls](../../modules/m03/grouping-pitfalls/README.md) · [Joins with aggregation](../../modules/m04/joins-with-aggregation/README.md)

Summing order totals after joining orders to order_items and to stock_movements on product_id gives too much. Why?

- A. The join multiplies item rows by movements
- B. sum ignores NULLs
- C. Integer overflow
- D. ORDER BY is missing

## Answer key

**QM01 · Answer:** B.

B: PostgreSQL raises an error; SQLite silently uses the first row, which hides the bug.

**QM02 · Answer:** `TOL-001`.

The screwdriver set, at 3490 cents, has the maximum price.

**QM03 · Answer:** A.

A: 2 <> NULL is unknown, so NOT IN is unknown and the row is filtered out. Prefer NOT EXISTS.

**QM04 · Answer:** C.

C: it references a column of the outer query, so it is evaluated per outer row.

**QM05 · Answer:** B.

B correlates the subquery on category_id. A compares with the global average, C has no condition, and D is not valid.

**QM06 · Answer:** D.

D: aggregate per order in a derived table or CTE, then take max of the result. Nesting max(sum(...)) is not allowed.

**QM07 · Answer:** A.

A: a CTE names an intermediate step so the query reads top to bottom. It does not store data between queries.

**QM08 · Answer:** `5`.

The anchor yields 1 and the recursive step adds 2 to 5, stopping when n reaches 5.

**QM09 · Answer:** false.

False: neither engine has such a default limit; the query keeps running until it fails or is cancelled. Always write a stopping condition.

**QM10 · Answer:** C.

C: a window function keeps every input row and adds the group value to each.

**QM11 · Answer:** D.

D: rank skips after ties (1, 2, 2, 4); dense_rank would return 3.

**QM12 · Answer:** A.

A: row_number gives distinct numbers, so filtering on 1 keeps one row; add a tie-breaker column to the ORDER BY to make it deterministic.

**QM13 · Answer:** B.

B: the default is RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, so peers with the same ORDER BY value are added together.

**QM14 · Answer:** `95`.

Product 7 received 100 units and sold 5, so the running total ends at 95.

**QM15 · Answer:** C.

C: there is no previous row, so lag returns NULL unless a default is given as its third argument.

**QM16 · Answer:** B.

B: window functions are computed after WHERE; compute them in a subquery or CTE and filter outside.

**QM17 · Answer:** A.

A: CASCADE deletes the dependent rows too. Without it, the default refuses the delete while items exist.

**QM18 · Answer:** C.

C: existing rows would get NULL, which violates NOT NULL. Add a DEFAULT, or add the column nullable, backfill, then tighten.

**QM19 · Answer:** false.

False: SQLite's ALTER TABLE supports renaming and adding or dropping columns only. To add a constraint, create a new table, copy the rows and swap names.

**QM20 · Answer:** B.

B: the default RESTRICT behaviour refuses the drop; CASCADE would also drop the foreign key constraint.

**QM21 · Answer:** D.

D: a view stores the query; its rows are computed from the base tables whenever it is read.

**QM22 · Answer:** A.

A: a generated column cannot be written directly; update qty or price instead.

**QM23 · Answer:** C.

C: expand and contract keeps both names working while code moves, then removes the old one.

**QM24 · Answer:** `unique` (letter case ignored).

UNIQUE rejects duplicate values in the column; the dataset declares customers.email UNIQUE.

**QM25 · Answer:** false.

False: NULL > 0 is unknown, and CHECK rejects only false. Add NOT NULL to require a value.

**QM26 · Answer:** B.

B: the conflict target must match a unique index or constraint; other violations still raise errors.

**QM27 · Answer:** A.

A: excluded is the row that was proposed for insertion; the existing row is referred to by the table name.

**QM28 · Answer:** `WH-E`.

RETURNING sends back the inserted row's columns, here the code.

**QM29 · Answer:** D.

D filters with a plain WHERE. B is valid syntax in both engines but updates every product, and A and C are forms that neither engine accepts.

**QM30 · Answer:** C.

C: only the work after the savepoint is undone; the transaction stays open and earlier work is kept.

**QM31 · Answer:** B.

B: READ COMMITTED; each statement sees data committed before it began.

**QM32 · Answer:** A.

A: each statement takes a new snapshot, so a change committed in between becomes visible. REPEATABLE READ keeps one snapshot.

**QM33 · Answer:** C.

C: an atomic UPDATE computes from the current row value, so both decrements apply.

**QM34 · Answer:** true.

True: SQLite serializes writes with a database-level lock; WAL mode lets readers continue during a write.

**QM35 · Answer:** B.

B filters with an IN subquery, which works on both engines. Product 6 is the only inactive product and has one movement.

**QM36 · Answer:** `commit` (letter case ignored).

COMMIT makes the changes durable and visible to other sessions.

**QM37 · Answer:** A.

A: it has its own attributes and relationships, so it is an entity referenced by products.

**QM38 · Answer:** B.

B: in a one-to-many relationship the many side holds the key of the one side.

**QM39 · Answer:** C.

C: a junction table with one row per pair, keyed on both IDs, resolves the many-to-many.

**QM40 · Answer:** D.

D: a list of values in one column is not atomic; split it into rows.

**QM41 · Answer:** C.

C: supplier_country depends on supplier_id, not on the product key, which is a transitive dependency.

**QM42 · Answer:** B.

B: product_name depends on only part of the composite key, which violates 2NF.

**QM43 · Answer:** false.

False: the line price is a fact about the sale at that moment and may differ from today's price; it is not derived from the product row.

**QM44 · Answer:** A.

A: measure the slow query and try indexes or query changes first; denormalization adds update work and inconsistency risk.

**QM45 · Answer:** D.

D: in BCNF the left side of every non-trivial functional dependency is a superkey.

**QM46 · Answer:** `8`.

categories, suppliers, warehouses, products, customers, orders, order_items and stock_movements.

**QM47 · Answer:** B.

B: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. That is why a select-list alias is not visible in WHERE.

**QM48 · Answer:** C.

C: every INSERT, UPDATE and DELETE must maintain the index, and it uses storage.

**QM49 · Answer:** A.

A: the index is ordered by product_id first, so equality on it plus a range on moved_on is a direct search.

**QM50 · Answer:** B.

B: the index stores email, not lower(email). Store normalized values or create an expression index.

**QM51 · Answer:** false.

False: for tiny tables a scan is often the cheapest plan. Judge plans on realistic data volumes.

**QM52 · Answer:** D.

D: fetch the items for all orders in one query with a join or IN list instead of 50 round trips.

**QM53 · Answer:** A.

A: the index jumps to the last seen key, while OFFSET still reads and discards all skipped rows.

**QM54 · Answer:** `analyze` (letter case ignored).

ANALYZE collects statistics the planner uses to estimate row counts.

**QM55 · Answer:** C.

C: placeholders carry values only. Table or column names must come from a fixed allow-list in code.

**QM56 · Answer:** B.

B binds the value through a ? placeholder and a tuple. A and D build SQL from the input, and C passes no parameters.

**QM57 · Answer:** A.

A: ON_ERROR_STOP stops at the first failed statement; without it psql continues and may still exit with 0.

**QM58 · Answer:** D.

D grants only the reads it needs; superuser or ownership would let a bug or a leaked password change anything.

**QM59 · Answer:** false.

False: history keeps the secret even after deletion and repositories change visibility. Use environment variables or a secret store, and rotate leaked secrets.

**QM60 · Answer:** C.

C: only a test restore with checks on the restored data shows the backup works.

**QM61 · Answer:** B.

B: generated fictional data with reserved domains such as example.com contains no real personal data.

**QM62 · Answer:** `5`.

The injected OR '1'='1' is true for every row, so all five customers leak. A parameter would have compared the whole input as one email.

**QM63 · Answer:** C.

C: 3.39.0. On older versions, swap tables for a LEFT JOIN, or combine two LEFT JOINs with UNION for a full join.

**QM64 · Answer:** A.

A: each item row is repeated once per matching movement, so the sum counts lines several times. Aggregate each table before joining.

## Navigation

[Guide](../../README.md) · [Previous: Junior quizzes](../../quizzes/junior/README.md) · [Next: Senior quizzes](../../quizzes/senior/README.md)
