# Senior quizzes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Senior-level concepts with 32 deterministic quizzes

## Prerequisites

[The inventory practice dataset](../../modules/m00/inventory-dataset/README.md)

## Instructions

Answer each question before you open the answer key. A correct answer earns one point, anything else earns zero; report your score as x/32. Single-choice answers are option letters, true-or-false answers are true or false, and short-text answers must match an accepted value exactly, or ignoring letter case where the key says so. Queries refer to the fictional practice dataset on a disposable database. The score is self-assessment, not a certification.

[Canonical catalog](../../curriculum/assessment-catalog.json) · [Technical specification](../../docs/specs/quizzes-exercises/README.md)

## Questions

### QS01 · Write skew

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md)

Two REPEATABLE READ transactions each check that at least one warehouse stays open, then each closes a different one. Which level prevents both commits?

- A. `READ UNCOMMITTED`
- B. `READ COMMITTED`
- C. `REPEATABLE READ`
- D. `SERIALIZABLE`

### QS02 · Serialization failures

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

Under SERIALIZABLE, a transaction fails with a serialization error. What should the application do?

- A. Ignore the error and commit
- B. Retry the whole transaction
- C. Retry only the failed statement
- D. Switch to READ UNCOMMITTED

### QS03 · Queue processing with SKIP LOCKED

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

Several PostgreSQL workers take pending orders. What does SELECT ... FOR UPDATE SKIP LOCKED add?

- A. Workers skip rows locked by others
- B. Rows are read without any lock
- C. The table is locked for writes
- D. Deadlocks become impossible in every query

### QS04 · Deadlock prevention

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

Two transactions update products 1 and 2 in opposite orders and deadlock. What is the usual prevention?

- A. Use longer transactions
- B. Disable foreign keys
- C. Update rows in a consistent key order
- D. Use READ UNCOMMITTED

### QS05 · Long transactions

Difficulty: Advanced · Recommended seniority: Senior · Format: True or false.

Curriculum references: [Transactions and ACID](../../modules/m07/transactions/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

Keeping a PostgreSQL transaction open while waiting for user input is harmless if it only read data.

### QS06 · Estimated versus actual rows

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Reading execution plans](../../modules/m09/execution-plans/README.md)

EXPLAIN ANALYZE shows a node estimated at 10 rows that returned 50,000. What is the most likely first action?

- A. Add an index on every column
- B. Run ANALYZE and compare the plan again
- C. Increase the server memory
- D. Rewrite the query in another language

### QS07 · EXPLAIN ANALYZE side effects

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Reading execution plans](../../modules/m09/execution-plans/README.md)

What happens when you run EXPLAIN ANALYZE DELETE FROM stock_movements; in PostgreSQL?

- A. The rows are actually deleted
- B. Only the plan is shown
- C. It fails because DELETE cannot be explained
- D. The rows are deleted and then restored

### QS08 · Covering index

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Composite and covering indexes](../../modules/m09/composite-indexes/README.md) · [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md)

What makes an index covering for a query?

- A. It is unique
- B. It is on the primary key
- C. It includes every column the query reads
- D. It was created last

### QS09 · Leading wildcard

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md)

Why can a B-tree index on name not serve WHERE name LIKE '%cable'?

- A. LIKE never uses indexes
- B. The column is text
- C. The index is too small
- D. The index is ordered by the beginning of the value

### QS10 · Indexes behind constraints

Difficulty: Advanced · Recommended seniority: Senior · Format: Short text.

Curriculum references: [B-tree indexes](../../modules/m09/btree-indexes/README.md) · [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md)

Besides PRIMARY KEY, which constraint keyword makes both engines create an index automatically? Enter one word.

### QS11 · Foreign key indexes

Difficulty: Advanced · Recommended seniority: Senior · Format: True or false.

Curriculum references: [B-tree indexes](../../modules/m09/btree-indexes/README.md) · [Foreign keys and relationships](../../modules/m01/foreign-keys/README.md)

PostgreSQL automatically indexes order_items.order_id because it is a foreign key.

### QS12 · Keyset with ties

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Keyset pagination](../../modules/m09/keyset-pagination/README.md)

Pages are ordered by ordered_on, then order_id as a unique tie-breaker, because dates can tie. Which condition continues after the row (2026-01-12, 3)?

- A. `WHERE ordered_on > '2026-01-12'`
- B. `WHERE (ordered_on, order_id) > ('2026-01-12', 3)`
- C. `WHERE order_id > 3`
- D. `WHERE ordered_on >= '2026-01-12'`

### QS13 · Dead tuples

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md)

Why does a PostgreSQL table that receives many UPDATEs need VACUUM?

- A. Updates leave old row versions behind
- B. Indexes are deleted on update
- C. Statistics are erased
- D. Constraints are disabled

### QS14 · Materialized results

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Denormalization trade-offs](../../modules/m08/denormalization/README.md) · [How a query is executed](../../modules/m09/query-execution/README.md)

A dashboard query over all order items is slow but may be minutes stale. What fits best?

- A. A regular view
- B. Removing ORDER BY
- C. A summary table or materialized view refreshed on a schedule
- D. Copying the data to a spreadsheet

### QS15 · Natural or surrogate key

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Reviewing a data model](../../modules/m08/model-review/README.md) · [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md)

Why does the dataset use product_id as the key and keep sku UNIQUE?

- A. SKUs cannot be indexed
- B. Integers are required for keys
- C. UNIQUE is faster than PRIMARY KEY
- D. References survive SKU changes while SKUs stay unique

### QS16 · Reversible migrations

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Schema migration basics](../../modules/m06/schema-migrations/README.md) · [Schema Migration & Refactoring](../../projects/schema-migration-refactoring/README.md)

A migration splits a column into a new table. What makes it safe to roll back?

- A. Keep the old data, verify, and test a rollback script
- B. Drop the old column first
- C. Run it twice
- D. Disable constraints during the migration

### QS17 · Transactional DDL

Difficulty: Advanced · Recommended seniority: Senior · Format: True or false.

Curriculum references: [Schema migration basics](../../modules/m06/schema-migrations/README.md)

In PostgreSQL, a failed CREATE TABLE inside BEGIN can be rolled back with the rest of the transaction.

### QS18 · Default privileges

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

A read-only role was granted SELECT on all current tables. A new table is created later. What can the role do with it?

- A. Read it automatically
- B. Nothing until a grant or default privileges cover it
- C. Write to it
- D. Drop it

### QS19 · Row-level security

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

Each customer portal session may read only its own orders in PostgreSQL. Which feature enforces this in the database?

- A. A UNIQUE constraint
- B. An index on customer_id
- C. Row-level security policies
- D. A CHECK constraint

### QS20 · Dynamic sort column

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [SQL injection](../../modules/m10/sql-injection/README.md) · [Parameterized queries](../../modules/m10/parameterized-queries/README.md)

Users choose the sort column of a report. How should the code build ORDER BY?

- A. Map the choice to an allow-list of column names
- B. Bind the column name as a parameter
- C. Escape quotes in the input and concatenate
- D. Sort in the browser only

### QS21 · Leaked credential

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Connection settings and secrets](../../modules/m10/connection-secrets/README.md)

A database password was pushed to a public repository and removed in the next commit. What must happen?

- A. Nothing, it was removed
- B. Make the repository private
- C. Add it to .gitignore
- D. Rotate the password and review access

### QS22 · SQLite online copy

Difficulty: Advanced · Recommended seniority: Senior · Format: Short text.

Curriculum references: [Backup and restore](../../modules/m10/backup-restore/README.md)

Enter the two-word SQLite statement that writes a consistent copy of the open database to a new file, without the file name.

### QS23 · Retention

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Sensitive data and privacy](../../modules/m10/data-privacy/README.md)

A rule says customer emails must be removed 30 days after an account closes. Which approach is most reliable?

- A. Delete manually when someone remembers
- B. A scheduled, logged job, with backups under the same policy
- C. Hide the column in the application
- D. Keep the data but encrypt the backups

### QS24 · ROWS versus RANGE

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Window function basics](../../modules/m05/window-basics/README.md) · [Running totals and frames](../../modules/m05/running-totals/README.md)

Two rows share the same ORDER BY value. Why can the running total differ between ROWS and RANGE frames?

- A. ROWS ignores ORDER BY
- B. RANGE skips NULLs
- C. RANGE adds peers together; ROWS goes row by row
- D. They never differ

### QS25 · Cycles in a hierarchy

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Recursive CTEs](../../modules/m05/recursive-ctes/README.md)

A recursive CTE walks parent_id links, and the data contains a cycle. How do you keep it finite?

- A. Track the path or depth and stop on revisits
- B. Add ORDER BY
- C. Use a LEFT JOIN
- D. Nothing; engines detect cycles

### QS26 · Reconcile two lists

Difficulty: Advanced · Recommended seniority: Senior · Format: Short text.

Curriculum references: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md) · [IN and EXISTS subqueries](../../modules/m05/in-exists-subqueries/README.md)

How many product IDs appear in stock_movements but in no order item? Enter the number.

```sql
SELECT product_id FROM stock_movements EXCEPT SELECT product_id FROM order_items;
```

### QS27 · Reconciling totals

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Grouping pitfalls](../../modules/m03/grouping-pitfalls/README.md) · [Sales & Stock Reports](../../projects/sales-stock-reports/README.md)

A revenue report by category and a revenue report by customer give different grand totals. What is the first check?

- A. Round both totals
- B. Trust the larger total
- C. Add an index
- D. Compare filters and join row counts with a base total

### QS28 · Choosing the engine

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [SQLite and PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

A web service will have many concurrent writers on several servers. Which engine fits better and why?

- A. SQLite, because it has no server
- B. PostgreSQL, a server with row-level locking
- C. Either, they behave the same
- D. Neither can handle writes

### QS29 · Portable sorting of text

Difficulty: Advanced · Recommended seniority: Senior · Format: True or false.

Curriculum references: [Sorting with ORDER BY](../../modules/m02/order-by/README.md) · [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md)

ORDER BY name returns text in the same order on SQLite and on any PostgreSQL database.

### QS30 · Stock never below zero

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Order Processing with Transactions](../../projects/order-processing-transactions/README.md)

Order processing must never drive stock below zero under concurrency. Which design enforces it most reliably?

- A. Check the stock in the application before updating
- B. Run a nightly report
- C. A CHECK (quantity >= 0) on the stock table plus a transaction
- D. A larger integer type

### QS31 · Evidence of an improvement

Difficulty: Advanced · Recommended seniority: Senior · Format: Single choice.

Curriculum references: [Query Performance Tuning](../../projects/query-performance-tuning/README.md)

What evidence should accompany an index added to speed up a query?

- A. Same results, plus before and after plans on realistic data
- B. A single fast run
- C. The index name
- D. Fewer columns in the table

### QS32 · Sum of no rows

Difficulty: Advanced · Recommended seniority: Senior · Format: Short text.

Curriculum references: [NULL and three-valued logic](../../modules/m01/null-semantics/README.md) · [Aggregate functions](../../modules/m03/aggregate-functions/README.md)

What does sum() return when no rows match? Enter the SQL keyword.

```sql
SELECT sum(quantity) FROM order_items WHERE order_id = 99;
```

## Answer key

**QS01 · Answer:** D.

D: PostgreSQL SERIALIZABLE detects the dangerous read-write dependency and aborts one transaction, which must be retried.

**QS02 · Answer:** B.

B: serialization failures are expected under this level; retry the whole transaction from the start, with a bounded number of attempts.

**QS03 · Answer:** A.

A: each worker locks rows it takes and skips rows already locked, so workers do not block each other or process the same order. SQLite has no row locks.

**QS04 · Answer:** C.

C: acquiring locks in one consistent order, such as ascending product_id, removes the cycle.

**QS05 · Answer:** false.

False: an old snapshot keeps VACUUM from removing dead rows, and any locks taken stay held. Keep transactions short.

**QS06 · Answer:** B.

B: a large misestimate usually points to stale or missing statistics; refresh them and compare the plan again before changing the schema.

**QS07 · Answer:** A.

A: ANALYZE executes the statement for real. Wrap it in BEGIN and ROLLBACK when measuring writes.

**QS08 · Answer:** C.

C: when the index contains every column the query needs, the engine can answer from the index without reading the table rows.

**QS09 · Answer:** D.

D: a B-tree is ordered by the start of the value; an unknown prefix forces a scan. PostgreSQL trigram indexes are one alternative.

**QS10 · Answer:** `unique` (letter case ignored).

UNIQUE constraints are enforced with an index. Foreign keys do not get an index on the referencing column automatically.

**QS11 · Answer:** false.

False: only the referenced side needs a unique index. Index the referencing column yourself when you join on it or delete parent rows.

**QS12 · Answer:** B.

B: with every page ordered by (ordered_on, order_id), comparing that same pair neither skips nor repeats rows. Both engines accept row values.

**QS13 · Answer:** A.

A: MVCC leaves old row versions behind; VACUUM makes their space reusable. Autovacuum normally does this in the background.

**QS14 · Answer:** C.

C: a summary table or a PostgreSQL materialized view refreshed on a schedule trades freshness for speed explicitly.

**QS15 · Answer:** D.

D: a surrogate key stays stable if the business code changes, while UNIQUE still enforces the natural key.

**QS16 · Answer:** A.

A: keep the old data until the new path is verified, run each step in a transaction where the engine allows it, and test the rollback script.

**QS17 · Answer:** true.

True: PostgreSQL DDL is transactional, so a migration can run in one transaction. SQLite DDL is transactional too.

**QS18 · Answer:** B.

B: grants apply to existing objects. Use ALTER DEFAULT PRIVILEGES to cover tables created later.

**QS19 · Answer:** C.

C: row-level security policies filter rows per role or session setting, even when the query forgets a WHERE.

**QS20 · Answer:** A.

A: identifiers cannot be bound as parameters, so map the user choice to a fixed set of known column names.

**QS21 · Answer:** D.

D: the secret stays in history and may already be copied; rotate it and review access logs.

**QS22 · Answer:** `vacuum into` (letter case ignored).

VACUUM INTO 'file.db' writes a compacted, consistent copy; copying the file while it is being written can capture a torn state.

**QS23 · Answer:** B.

B: a scheduled, logged job with a tested query and backups covered by the same policy makes the rule verifiable.

**QS24 · Answer:** C.

C: RANGE includes all peers with the same value, while ROWS counts physical rows one by one, in an order that is arbitrary among ties.

**QS25 · Answer:** A.

A: tracking the visited path or a depth limit stops revisiting nodes. UNION instead of UNION ALL also stops exact repeated rows.

**QS26 · Answer:** `1`.

Only product 6, the inactive utility knife, has movements but no order line.

**QS27 · Answer:** D.

D: compare each report's row set with the base total; a filter such as excluding cancelled orders, or a join that drops or duplicates rows, explains most gaps.

**QS28 · Answer:** B.

B: PostgreSQL is a network server with row-level locking for concurrent writers; SQLite is excellent for embedded and single-writer workloads.

**QS29 · Answer:** false.

False: SQLite compares bytes by default, while PostgreSQL follows the database collation, so case and accents can sort differently.

**QS30 · Answer:** C.

C: a CHECK in the database rejects any violating write, whatever the application does, and the transaction then rolls back.

**QS31 · Answer:** A.

A: identical results plus before and after plans, measured on realistic data, show the change is both correct and useful.

**QS32 · Answer:** `null` (letter case ignored).

sum over zero rows is NULL, not 0. Wrap it in coalesce(sum(...), 0) when a report needs zero.

## Navigation

[Guide](../../README.md) · [Previous: Mid-level quizzes](../../quizzes/mid/README.md) · [Next: SQL exercises](../../exercises/README.md)
