# Technical interview questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Prepare answers to 60 technical questions with human rubrics

## Prerequisites

[The inventory practice dataset](../../modules/m00/inventory-dataset/README.md)

## Instructions and human rubric

Answer each question aloud or in writing before reading the model answer, which is one good answer, not the only one: accept technically equivalent reasoning. Questions refer to the fictional practice dataset; any SQL you try runs on a disposable database.

Human assessment only. Score four dimensions: C technical correctness, J justification and trade-offs, V verification and evidence, S safety and communication. For each, give 0 (absent or wrong), 1 (partly correct) or 2 (complete and supported), using the question's anchor. Total 0–8 per question: 7–8 satisfactory, 5–6 revise, 0–4 insufficient. An unsafe recommendation, such as running untested writes on production data or exposing a secret, makes the answer insufficient whatever the score. Maximum 192 Junior, 192 Mid-level and 96 Senior points. Follow-ups probe depth and add no points. This is self-assessment or interview practice, not an automatic grader, a certification or a hiring promise.

[Canonical catalog](../../curriculum/interview-catalog.json) · [Technical specification](../../docs/specs/technical-interviews/README.md)

## Junior

### TJ01 · Explain what a relational database adds over a spreadsheet

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Databases and DBMSs](../../modules/m00/what-is-a-database/README.md) · [Relational databases at a glance](../../modules/m00/relational-overview/README.md)

**Question:** A small shop keeps products and orders in one shared spreadsheet. Explain what moving to a relational database such as SQLite would change, and what it would not solve by itself.

**Model answer:** A relational database stores data in typed tables with keys and constraints that the DBMS enforces on every write, so duplicates, missing values and broken references are rejected instead of silently saved. SQL queries combine tables declaratively, and transactions keep related changes all-or-nothing. It does not fix a poor model, bad source data or missing backups: the schema still has to be designed, data cleaned and copies tested.

**Evaluation anchors (0–2 points each)**

- C: Names tables, keys, constraints enforced by the DBMS, declarative queries and transactions
- J: Separates what the engine guarantees from what still depends on design and process
- V: Proposes checking the migrated data, for example comparing row counts and rejected rows
- S: Mentions practising on a copy and keeping backups before migrating

**Common errors**

- Claim that a database makes data correct automatically

**Follow-up:** Which rule from the spreadsheet would you turn into a constraint first, and why?

### TJ02 · Choose between SQLite and PostgreSQL for a first project

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [SQLite and PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.md)

**Question:** You are building a single-user desktop inventory tool. A colleague insists on PostgreSQL. Explain how you would decide between SQLite and PostgreSQL.

**Model answer:** SQLite is an embedded library that stores the whole database in one file, needs no server and suits single-user or low-concurrency applications. PostgreSQL is a client-server system with users, roles, row-level locking and many concurrent writers over the network. For a single-user desktop tool SQLite is usually enough and simpler to ship; PostgreSQL becomes the better choice when several users or services write at once, or when you need roles and network access. Portable SQL keeps a later move possible, but type rules and some functions differ and must be tested.

**Evaluation anchors (0–2 points each)**

- C: Describes embedded single file versus client-server with concurrent writers and roles
- J: Bases the choice on users, concurrency and deployment, not on popularity
- V: Says engine differences must be tested on both engines before a migration
- S: Explains the choice to the colleague with concrete criteria instead of dismissing the suggestion

**Common errors**

- Call SQLite a toy that cannot be used in production
- Assume identical SQL behaves identically on both engines

**Follow-up:** What would make you migrate this tool to PostgreSQL later?

### TJ03 · Explain why every table needs a primary key

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Primary keys](../../modules/m01/primary-keys/README.md) · [Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md)

**Question:** A teammate created a customers table without a primary key because names are "unique enough". Explain the risk and what you would propose.

**Model answer:** Without a primary key nothing stops duplicate rows, and other tables cannot reference a customer reliably. Names change and repeat, so they are poor identifiers. Add a surrogate key such as customer_id INTEGER PRIMARY KEY, and enforce natural uniqueness that really holds, such as email, with UNIQUE. Before adding constraints to existing data, find duplicates with GROUP BY ... HAVING count(*) > 1 and decide how to merge them.

**Evaluation anchors (0–2 points each)**

- C: Explains that a primary key identifies each row and is what foreign keys reference
- J: Justifies a stable surrogate key plus UNIQUE on real natural keys
- V: Checks existing data for duplicates before adding the constraint
- S: Plans the change on a copy and does not delete duplicates blindly

**Common errors**

- Use the name as the primary key

**Follow-up:** How would you find the duplicates that already exist?

### TJ04 · Explain how foreign keys protect related rows

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Foreign keys and relationships](../../modules/m01/foreign-keys/README.md)

**Question:** An order points to customer_id 9, but no such customer exists. Explain how this happened and how foreign keys would prevent it on SQLite and PostgreSQL.

**Model answer:** Either the column had no REFERENCES constraint or it was not enforced, so an insert or a delete of the parent left an orphan. A foreign key makes the DBMS reject a child row whose parent is missing and, by default, block deleting a parent that still has children. PostgreSQL always enforces declared foreign keys; SQLite enforces them only when PRAGMA foreign_keys = ON is set on each connection. To repair, find orphans with a LEFT JOIN where the parent is NULL, fix or archive them, then enable the constraint.

**Evaluation anchors (0–2 points each)**

- C: Explains child rows rejected without a parent and parent deletes blocked by default
- J: States the SQLite pragma difference and why it matters for every connection
- V: Finds orphans with an anti-join before enabling the constraint
- S: Does not delete orphans without agreeing what they represent

**Common errors**

- Forget that SQLite needs PRAGMA foreign_keys = ON per connection

**Follow-up:** What should happen to orders when a customer is deleted, and who decides?

### TJ05 · Explain why WHERE column = NULL returns nothing

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [NULL and three-valued logic](../../modules/m01/null-semantics/README.md) · [Filtering NULL values](../../modules/m02/null-filters/README.md)

**Question:** A report filters WHERE discount = NULL and always returns zero rows, although some discounts are missing. Explain why and how to fix it.

**Model answer:** NULL means unknown, so any comparison with NULL, including NULL = NULL, yields UNKNOWN, and WHERE keeps only rows where the condition is TRUE. Use IS NULL or IS NOT NULL. The same logic explains why NOT IN with a NULL in the list returns nothing and why count(column) skips NULLs. When a default makes sense, coalesce(discount, 0) replaces NULL in the output without changing the stored data.

**Evaluation anchors (0–2 points each)**

- C: Explains three-valued logic and that WHERE keeps only TRUE
- J: Chooses IS NULL and explains when coalesce is appropriate
- V: Verifies with a count of IS NULL rows before and after the fix
- S: Does not rewrite stored data just to make a filter work

**Common errors**

- Store the text 'NULL' or 0 to make the comparison work

**Follow-up:** What does NOT IN return when the subquery contains a NULL?

### TJ06 · Explain SQLite type affinity versus PostgreSQL strict types

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [SQLite type affinity and STRICT tables](../../modules/m01/sqlite-type-affinity/README.md) · [PostgreSQL types](../../modules/m01/postgresql-types/README.md)

**Question:** A script inserts the text 'abc' into an INTEGER column. It works on SQLite and fails on PostgreSQL. Explain the difference and how to write portable schemas.

**Model answer:** SQLite uses type affinity: a declared type is a preference, and a value that cannot be converted is stored as it is, so 'abc' stays text in an INTEGER column. PostgreSQL enforces the declared type and rejects the insert. For portability, declare clear types, add CHECK constraints for the rules you rely on, or use SQLite STRICT tables where available, and test inserts on both engines. typeof() in SQLite shows what was really stored.

**Evaluation anchors (0–2 points each)**

- C: Describes affinity as conversion preference and PostgreSQL as strict enforcement
- J: Proposes CHECK constraints or STRICT tables instead of relying on declared types
- V: Uses typeof() and cross-engine inserts as evidence
- S: Flags silently stored bad data as a data-quality risk

**Common errors**

- Say SQLite has no types

**Follow-up:** How would you find rows in SQLite whose stored type differs from the declared one?

### TJ07 · Explain why results need ORDER BY

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Sorting with ORDER BY](../../modules/m02/order-by/README.md) · [LIMIT and OFFSET](../../modules/m02/limit-offset/README.md)

**Question:** A page shows "the latest 5 orders" with SELECT ... LIMIT 5 and no ORDER BY. It looked right in testing. Explain the risk and the fix.

**Model answer:** Without ORDER BY, SQL returns rows in any order the engine finds convenient; it often looks like insertion order on a small table but can change with indexes, updates or plans. LIMIT then keeps an arbitrary five. Write ORDER BY ordered_on DESC, order_id DESC LIMIT 5: the date expresses the meaning and the unique ID breaks ties so the result is deterministic.

**Evaluation anchors (0–2 points each)**

- C: States that row order is undefined without ORDER BY
- J: Explains the unique tie-breaker for deterministic pages
- V: Notes that a passing test on small data is not proof of order
- S: Communicates the user-facing impact of a wrong "latest" list

**Common errors**

- Rely on insertion order or on the primary key order without ORDER BY

**Follow-up:** Why add order_id when ordered_on already sorts by date?

### TJ08 · Explain operator precedence with AND and OR

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Filtering with WHERE](../../modules/m02/where-filters/README.md) · [IN, BETWEEN and LIKE](../../modules/m02/in-between-like/README.md)

**Question:** A query meant to list active cables or active tools is written WHERE active = 1 AND category_id = 1 OR category_id = 2. It returns an inactive tool. Explain why and fix it.

**Model answer:** AND binds tighter than OR, so the condition reads (active = 1 AND category_id = 1) OR category_id = 2, and every tool passes regardless of active. Add parentheses, active = 1 AND (category_id = 1 OR category_id = 2), or use active = 1 AND category_id IN (1, 2). Verify with a row that should be excluded, such as the inactive utility knife.

**Evaluation anchors (0–2 points each)**

- C: Explains that AND binds before OR
- J: Offers parentheses or IN and says why IN is clearer
- V: Verifies with a row that must be excluded
- S: Mentions reviewing other reports that may share the bug

**Common errors**

- Assume conditions are evaluated left to right as written

**Follow-up:** Which test row proves the fix?

### TJ09 · Explain WHERE versus HAVING

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [GROUP BY](../../modules/m03/group-by/README.md) · [Filtering groups with HAVING](../../modules/m03/having/README.md)

**Question:** Explain the difference between WHERE and HAVING using the question "customers with more than one shipped order".

**Model answer:** WHERE filters rows before grouping; HAVING filters groups after aggregation. Here WHERE status = 'shipped' keeps shipped orders, GROUP BY customer_id forms one group per customer, and HAVING count(*) > 1 keeps groups with more than one. Putting count(*) in WHERE is an error, and putting the status test in HAVING would be invalid or would filter the wrong thing. Filtering in WHERE first also reduces the work.

**Evaluation anchors (0–2 points each)**

- C: Places WHERE before grouping and HAVING after aggregation
- J: Explains why each condition belongs where it is
- V: Checks the result against a manual count for one customer
- S: States the business rule (which statuses count) before writing SQL

**Common errors**

- Use HAVING for every filter

**Follow-up:** How would the result change if cancelled orders counted too?

### TJ10 · Explain count(*), count(column) and count(DISTINCT column)

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../modules/m03/count-variants/README.md) · [Aggregate functions](../../modules/m03/aggregate-functions/README.md)

**Question:** Three dashboards show different "customer" numbers from the orders table: 6, 6 and 4. Explain which count each likely used and which one answers "how many customers ordered".

**Model answer:** count(*) counts rows, so 6 orders; count(customer_id) counts non-NULL values, also 6 because the column is NOT NULL; count(DISTINCT customer_id) counts different customers, 4. The question asks for distinct customers, so count(DISTINCT customer_id) is right. The labels should name what is counted, and NULL-able columns would make count(column) differ from count(*).

**Evaluation anchors (0–2 points each)**

- C: Distinguishes rows, non-NULL values and distinct values
- J: Matches the count to the business question
- V: Reconciles the numbers with a quick query of each variant
- S: Recommends clear labels so dashboards are not misread

**Common errors**

- Treat count(column) and count(*) as always equal

**Follow-up:** When would count(column) be smaller than count(*)?

### TJ11 · Explain INNER JOIN versus LEFT JOIN

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [INNER JOIN](../../modules/m04/inner-join/README.md) · [LEFT JOIN and missing matches](../../modules/m04/left-join/README.md)

**Question:** A customer report built with INNER JOIN orders misses one customer. Explain why and how to include everyone.

**Model answer:** An inner join keeps only pairs that match, so a customer without orders disappears. LEFT JOIN keeps every customer and fills order columns with NULL when there is no match. Count with count(o.order_id), not count(*), so the customer without orders shows 0. Any filter on the orders side belongs in the ON clause; in WHERE it would turn the left join back into an inner join.

**Evaluation anchors (0–2 points each)**

- C: Explains matching rows versus preserved left rows with NULLs
- J: Justifies count(o.order_id) and filters in ON
- V: Checks the total number of customers before and after
- S: Explains to the report owner why a customer was missing

**Common errors**

- Filter the right table in WHERE after a LEFT JOIN

**Follow-up:** Where would you put a filter for shipped orders only?

### TJ12 · Explain why a join can inflate a sum

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Joins with aggregation](../../modules/m04/joins-with-aggregation/README.md)

**Question:** Revenue per customer doubled after someone joined stock_movements to the order report. Explain the cause and a safe fix.

**Model answer:** Joining two one-to-many tables multiplies rows: each order item is repeated once per matching movement, so sum() counts it several times. Aggregate each side separately in a subquery or CTE to one row per key, then join the summaries. Check the grain before summing: count rows per key before and after the join, and compare the total with a query on order_items alone.

**Evaluation anchors (0–2 points each)**

- C: Identifies row multiplication from two one-to-many joins
- J: Proposes aggregating before joining and explains why
- V: Compares totals with a single-table baseline
- S: Warns stakeholders about reports already published with the wrong total

**Common errors**

- Fix it with DISTINCT inside sum

**Follow-up:** Why is sum(DISTINCT ...) not a reliable fix?

### TJ13 · Explain IN, EXISTS and the NOT IN trap

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Scalar subqueries](../../modules/m05/scalar-subqueries/README.md) · [IN and EXISTS subqueries](../../modules/m05/in-exists-subqueries/README.md)

**Question:** Explain when you would use IN, EXISTS or NOT EXISTS to find customers with and without orders, and why NOT IN can surprise you.

**Model answer:** IN compares a value with a list or subquery result; EXISTS tests whether a correlated subquery returns any row. Both answer "customers with orders" and modern planners often run them alike. For "without orders", prefer NOT EXISTS: NOT IN returns no rows at all if the subquery yields a NULL, because x NOT IN (..., NULL) is never TRUE. NOT EXISTS has no such trap and reads as an anti-join.

**Evaluation anchors (0–2 points each)**

- C: Explains IN, EXISTS and the NULL effect on NOT IN
- J: Prefers NOT EXISTS for anti-joins with a reason
- V: Proposes a minimal test with a NULL in the subquery
- S: Avoids performance claims without a plan or measurement

**Common errors**

- Say EXISTS is always faster than IN

**Follow-up:** How would you prove the NOT IN behaviour with a tiny example?

### TJ14 · Design constraints for a new table

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [CREATE TABLE](../../modules/m06/create-table/README.md) · [NOT NULL and DEFAULT](../../modules/m06/not-null-default/README.md) · [UNIQUE and CHECK constraints](../../modules/m06/unique-and-check/README.md)

**Question:** You must create a warehouses table with a code, a name and a capacity. Explain which constraints you would add and why.

**Model answer:** A primary key warehouse_id to identify rows; code NOT NULL UNIQUE because it is the business identifier; name NOT NULL; capacity INTEGER NOT NULL CHECK (capacity >= 0), perhaps with a DEFAULT if one is sensible. Constraints keep rules in the database, so every application and manual edit obeys them. Test them with inserts that must fail, such as a duplicate code or a negative capacity, on both engines.

**Evaluation anchors (0–2 points each)**

- C: Chooses PRIMARY KEY, NOT NULL, UNIQUE and CHECK appropriately
- J: Explains why rules belong in the database as well as the application
- V: Tests each constraint with an insert that must fail
- S: Creates and tests the table on a disposable database

**Common errors**

- Validate only in the application

**Follow-up:** Which insert would you run to prove each constraint works?

### TJ15 · Run an UPDATE safely

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [INSERT](../../modules/m07/insert/README.md) · [UPDATE](../../modules/m07/update/README.md) · [DELETE](../../modules/m07/delete/README.md)

**Question:** You must raise the price of the three cable products by 10%. Explain how you would do it safely.

**Model answer:** First run a SELECT with the same WHERE (category_id = 1) and confirm it returns exactly the three products. Then, inside a transaction, run UPDATE products SET unit_price_cents = round(unit_price_cents * 1.1) WHERE category_id = 1, check the affected row count and the new values, and COMMIT only if they match; otherwise ROLLBACK. Decide the rounding rule beforehand, because integer cents need an explicit rounding.

**Evaluation anchors (0–2 points each)**

- C: Uses a matching SELECT, a transaction and an explicit rounding rule
- J: Explains why preview and transaction reduce risk
- V: Checks the affected row count before COMMIT
- S: Mentions a backup or recorded old values before writing

**Common errors**

- Run UPDATE without previewing the WHERE

**Follow-up:** How would you undo the change if you noticed a mistake after COMMIT?

### TJ16 · Explain what a transaction guarantees

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Transactions and ACID](../../modules/m07/transactions/README.md)

**Question:** Recording a sale inserts an order, its items and a stock movement. Explain why these statements should run in one transaction and what happens if the second insert fails.

**Model answer:** A transaction makes the group atomic: either all statements are committed or none are. If the items insert fails, the application rolls back and the order and movement disappear too, so the data never shows a sale without items or stock. Committed changes are durable, and isolation keeps other sessions from seeing the half-done sale. Without a transaction each statement commits alone and a failure leaves partial data.

**Evaluation anchors (0–2 points each)**

- C: Explains atomicity, durability and isolation in this scenario
- J: Justifies grouping by the business rule that a sale is all or nothing
- V: Tests a forced failure and checks that no partial rows remain
- S: Keeps transactions short and handles the error explicitly

**Common errors**

- Assume an error automatically undoes earlier statements without a transaction

**Follow-up:** What does a PostgreSQL transaction look like after one statement fails?

### TJ17 · Explain why a comma-separated column is a problem

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [First normal form](../../modules/m08/first-normal-form/README.md) · [From requirements to entities](../../modules/m08/requirements-to-entities/README.md)

**Question:** An orders table has a column products = 'CAB-001,OFF-001'. Explain the problems and a better model.

**Model answer:** The column breaks first normal form: one field holds a list. You cannot enforce that each SKU exists, store a quantity or price per product, index the products or query "orders containing CAB-001" without fragile string matching. Model a separate order_items table with order_id and product_id as foreign keys, quantity and unit price, and a composite primary key. Migrate by splitting the strings in a tested script and comparing counts.

**Evaluation anchors (0–2 points each)**

- C: Identifies the 1NF violation and its consequences
- J: Proposes a junction table with keys, quantity and price
- V: Plans to verify the migration by comparing counts
- S: Migrates on a copy and keeps the old column until verified

**Common errors**

- Keep the list and search it with LIKE '%CAB-001%'

**Follow-up:** What would the primary key of order_items be, and why?

### TJ18 · Model a many-to-many relationship

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Many-to-many relationships](../../modules/m08/many-to-many/README.md) · [ER diagrams and cardinality](../../modules/m08/er-diagrams/README.md)

**Question:** A product can come from several suppliers and a supplier sells many products, each pair with its own price. Explain how you would model it.

**Model answer:** Create a junction table, for example supplier_products, with product_id and supplier_id as foreign keys and a composite primary key (product_id, supplier_id) so each pair appears once. Attributes of the pair, such as the supplier's price or lead time, live in that table, not in products or suppliers. In an ER diagram the junction appears as the many side of two one-to-many relationships.

**Evaluation anchors (0–2 points each)**

- C: Designs a junction table with two foreign keys and a composite key
- J: Places pair attributes in the junction table and explains why
- V: Checks that duplicate pairs are rejected
- S: Confirms the business rule (one price per pair?) with stakeholders

**Common errors**

- Store the price in products, losing per-supplier prices

**Follow-up:** How would you find the cheapest supplier for each product?

### TJ19 · Explain what an index does and costs

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [B-tree indexes](../../modules/m09/btree-indexes/README.md) · [How a query is executed](../../modules/m09/query-execution/README.md)

**Question:** A teammate suggests adding an index on every column "to make queries fast". Explain what an index does and why that is a bad idea.

**Model answer:** A B-tree index keeps a sorted copy of some columns with pointers to rows, so the engine can find matching rows without scanning the whole table. Every index costs disk space and must be updated on each INSERT, UPDATE and DELETE, and unused indexes only add cost. Index the columns that real, frequent queries filter, join or sort by, then confirm with EXPLAIN that the plan uses the index.

**Evaluation anchors (0–2 points each)**

- C: Explains sorted structure, faster lookups and write cost
- J: Chooses indexes from real query patterns
- V: Uses EXPLAIN to confirm the index is used
- S: Disagrees constructively with evidence rather than opinion

**Common errors**

- Believe indexes have no cost

**Follow-up:** How would you check whether a query uses a new index?

### TJ20 · Explain SQL injection and parameters

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [SQL injection](../../modules/m10/sql-injection/README.md) · [Parameterized queries](../../modules/m10/parameterized-queries/README.md)

**Question:** A search form builds SQL as "SELECT * FROM products WHERE name = '" + text + "'". Explain the risk and the fix.

**Model answer:** Concatenating input lets a user change the statement itself: a quote in the text ends the string and the rest becomes SQL, which can read or modify other data. Use parameterized queries, such as ? placeholders in Python sqlite3 or %s in psycopg, so the value is sent separately and never parsed as SQL. Also run the application with a role that has only the privileges it needs, and test with input containing quotes.

**Evaluation anchors (0–2 points each)**

- C: Explains how concatenation changes the statement and how parameters prevent it
- J: Adds least privilege as defence in depth
- V: Tests with harmless input containing quotes on a disposable database
- S: Does not demonstrate attacks against real systems

**Common errors**

- Rely on escaping quotes by hand

**Follow-up:** Why can a table or column name not be passed as a parameter, and what do you do instead?

### TJ21 · Handle a database password in a project

Difficulty: Intermediate · Recommended seniority: Junior.

Curriculum references: [Connection settings and secrets](../../modules/m10/connection-secrets/README.md) · [Sensitive data and privacy](../../modules/m10/data-privacy/README.md)

**Question:** A new project stores the PostgreSQL password in config.py, which is committed to Git. Explain what you would change.

**Model answer:** Secrets must not live in the repository: anyone with access, and every clone and backup, now has the password. Move it to an environment variable or a local secrets file that Git ignores, such as a pgpass file with strict permissions, and document only the variable name. Because the password is already in history, rotate it; deleting the file in a new commit does not remove it from history. Never print the secret in logs or errors.

**Evaluation anchors (0–2 points each)**

- C: Moves the secret out of code into environment or an ignored file
- J: Explains why rotation is needed after a commit
- V: Checks for a clear error without printing the secret
- S: Reports the leak instead of hiding it

**Common errors**

- Think deleting the file fixes the leak

**Follow-up:** How would you check that the application fails clearly when the variable is missing?

### TJ22 · Explain what makes a backup trustworthy

Difficulty: Intermediate · Recommended seniority: Junior.

Curriculum references: [Backup and restore](../../modules/m10/backup-restore/README.md)

**Question:** A team copies the SQLite file every night while the app is running and has never restored it. Explain the risks and a better routine.

**Model answer:** Copying the file during writes can capture an inconsistent state, and an untested backup is only a hope. Use a consistent method: VACUUM INTO 'backup.db' or the SQLite backup API, and pg_dump for PostgreSQL. Store copies away from the original, keep several generations, and restore regularly to a disposable location, then check integrity (PRAGMA integrity_check) and row counts. Protect backups like the live data, since they contain the same personal data.

**Evaluation anchors (0–2 points each)**

- C: Names consistent backup methods for both engines
- J: Explains generations, off-site storage and protection
- V: Restores to a disposable location and checks integrity and counts
- S: Never tests a restore over the live database

**Common errors**

- Count the backup as successful because the copy command ended without error

**Follow-up:** How often would you test a restore, and what would you check?

### TJ23 · Describe a SQL project you would show in an interview

Difficulty: Intermediate · Recommended seniority: Junior.

Curriculum references: [Inventory Catalog Database](../../projects/inventory-catalog-database/README.md) · [Data Cleanup & Validation](../../projects/data-cleanup-validation/README.md)

**Question:** Using the inventory catalog or data cleanup project, explain what you built, one decision you made and how you checked that it worked.

**Model answer:** A strong answer is specific: it names the tables and the question the project answers, one decision and the alternative considered, for example a CHECK constraint versus validating in a script, and the evidence, such as fixed queries with expected results, rejected invalid rows and counts before and after a cleanup. It also states a limitation honestly, such as that the data is fictional or that only SQLite was tested.

**Evaluation anchors (0–2 points each)**

- C: Describes the schema and the questions it answers accurately
- J: Explains one decision with its alternative and trade-off
- V: Shows concrete evidence of correctness
- S: States limitations honestly and uses only fictional data

**Common errors**

- Describe the project only in general terms, with no decision or evidence

**Follow-up:** What would you change if you started the project again?

### TJ24 · Explain how to store and compare dates portably

Difficulty: Foundational · Recommended seniority: Junior.

Curriculum references: [Date and time functions](../../modules/m02/date-time-functions/README.md) · [Core data types](../../modules/m01/data-types/README.md)

**Question:** A report filters orders from January with WHERE ordered_on LIKE '2026-01%'. Explain how dates are stored on SQLite and PostgreSQL and how you would write the filter.

**Model answer:** SQLite has no date type: dates are usually ISO 8601 text such as '2026-01-05', which sorts and compares correctly as text, and date functions work on that format. PostgreSQL has a real DATE type with validation. LIKE works only by accident on SQLite text and is not valid on a PostgreSQL DATE without a cast. Use a half-open range that works on both: ordered_on >= '2026-01-01' AND ordered_on < '2026-02-01'. It is index-friendly and handles any month length.

**Evaluation anchors (0–2 points each)**

- C: Explains ISO text in SQLite and the DATE type in PostgreSQL
- J: Prefers a portable, index-friendly half-open range
- V: Tests the filter on both engines including the month boundaries
- S: Mentions validating date formats when data comes from outside

**Common errors**

- Store dates as text in a local format such as 05/01/2026

**Follow-up:** Why is a half-open range safer than BETWEEN for timestamps?

## Mid-level

### TM01 · Explain when to use a CTE

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Common table expressions](../../modules/m05/common-table-expressions/README.md) · [Derived tables](../../modules/m05/derived-tables/README.md)

**Question:** A report query has three nested subqueries and nobody can review it. Explain how CTEs could help and what they do not change.

**Model answer:** A CTE names each step with WITH, so the query reads top to bottom, each step can be run and checked alone, and a step can be referenced more than once. It does not make the query correct or necessarily faster: both engines may inline a CTE or materialize it, and PostgreSQL lets you choose with MATERIALIZED or NOT MATERIALIZED. Refactor step by step and compare the final result with the original before replacing it.

**Evaluation anchors (0–2 points each)**

- C: Explains named steps, reuse and that semantics do not change
- J: Separates readability from performance and mentions materialization choices
- V: Compares old and new results keeping duplicates, for example EXCEPT ALL both ways on PostgreSQL or grouped counts with EXCEPT on either engine
- S: Proposes the refactor in a reviewable change rather than rewriting in place

**Common errors**

- Claim CTEs always improve performance

**Follow-up:** How would you prove the refactored query returns the same rows?

### TM02 · Explain window functions versus GROUP BY

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Window function basics](../../modules/m05/window-basics/README.md) · [Ranking functions](../../modules/m05/ranking-functions/README.md)

**Question:** Explain the difference between GROUP BY and a window function using "each product with its category's average price".

**Model answer:** GROUP BY collapses rows into one per group, so product details are lost unless you join the summary back. A window function such as avg(unit_price_cents) OVER (PARTITION BY category_id) computes the group value and keeps every row, so each product shows its own price and its category average. Windows run after WHERE and GROUP BY, so to filter on their result you wrap the query in a subquery or CTE.

**Evaluation anchors (0–2 points each)**

- C: Contrasts collapsing groups with keeping rows plus a group value
- J: Explains evaluation order and the need for a wrapper to filter
- V: Checks one category's average by hand
- S: Chooses the clearer form for the reader, not the cleverest

**Common errors**

- Try to use a window function inside WHERE

**Follow-up:** How would you keep only products above their category average?

### TM03 · Choose between row_number, rank and dense_rank

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Ranking functions](../../modules/m05/ranking-functions/README.md)

**Question:** Product managers want "the top 2 products per category by revenue". Two products tie. Explain which ranking function you would use and why.

**Model answer:** row_number gives unique positions, so exactly two rows per category, with ties broken by the ORDER BY tie-breaker you add; rank gives equal values the same rank and skips the next, so a tie can return three rows; dense_rank does not skip. The choice is a business rule: ask whether ties should all appear. With row_number, add a unique tie-breaker such as product_id to the window ORDER BY so reruns pick the same rows; with rank or dense_rank, keep the window ordered by revenue alone, because a unique tie-breaker there would break the ties you wanted to keep, and add product_id only to the outer ORDER BY for a stable presentation.

**Evaluation anchors (0–2 points each)**

- C: Describes the tie behaviour of the three functions correctly
- J: Treats the choice as a business rule and confirms it
- V: Tests with a deliberate tie
- S: Documents the tie rule in the report

**Common errors**

- Pick a function without asking how ties should be handled
- Add a unique tie-breaker to the window ORDER BY of rank or dense_rank, which removes the ties

**Follow-up:** What result would each function give for prices 30, 20, 20, 10?

### TM04 · Explain running totals and period comparisons

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Running totals and frames](../../modules/m05/running-totals/README.md) · [LAG, LEAD and period comparisons](../../modules/m05/lag-lead/README.md)

**Question:** Finance wants daily revenue, a running total and the change from the previous day. Explain how you would build it and what can go wrong.

**Model answer:** Aggregate to one row per day first, then apply sum(revenue) OVER (ORDER BY day ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) and revenue - lag(revenue) OVER (ORDER BY day). Pitfalls: the default RANGE frame groups peers with equal keys, days without sales are missing so lag compares with the last day that had sales, and cancelled orders must be excluded consistently. A calendar CTE with a LEFT JOIN fills the gaps when the previous calendar day is required.

**Evaluation anchors (0–2 points each)**

- C: Uses aggregation, a ROWS frame and lag correctly
- J: Explains frame choice and the meaning of gaps
- V: Checks that the last running total equals the overall sum
- S: Clarifies with finance which orders count and how gaps are shown

**Common errors**

- Apply the window before aggregating to one row per day

**Follow-up:** How would you include days with no sales?

### TM05 · Explain a recursive CTE for a hierarchy

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Recursive CTEs](../../modules/m05/recursive-ctes/README.md)

**Question:** Categories now have a parent_id. Explain how you would list a category and all its descendants, and how you would protect the query from bad data.

**Model answer:** Use WITH RECURSIVE: the anchor selects the starting category, the recursive part joins categories whose parent_id is in the previous step, and UNION ALL combines them, adding a depth column. A cycle in parent_id would loop forever, and UNION alone does not stop it here: it removes only identical rows, and the changing depth column makes each revisit a new row. Stop it with a depth limit or a visited-path check (the path column or array must not already contain the next id); PostgreSQL also offers a CYCLE clause. Add a foreign key on parent_id and a CHECK that a category is not its own parent, but these still allow a two-category cycle, so the query needs its own protection anyway.

**Evaluation anchors (0–2 points each)**

- C: Describes anchor, recursive step and termination
- J: Justifies cycle protection and constraints on parent_id
- V: Tests with a small tree and a deliberate cycle
- S: Keeps a depth limit as a safety net on shared servers

**Common errors**

- Ignore the possibility of cycles
- Rely on UNION to stop a cycle while carrying a depth or path column

**Follow-up:** How would you show the full path from the root to each category?

### TM06 · Add a NOT NULL column to a table with data

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Schema migration basics](../../modules/m06/schema-migrations/README.md) · [ALTER TABLE](../../modules/m06/alter-table/README.md)

**Question:** Products need a new required column weight_grams. The table already has rows. Explain a safe migration on both engines.

**Model answer:** Adding a NOT NULL column without a default fails on existing rows. Either add it with a sensible DEFAULT, or add it nullable, backfill real values, and then enforce NOT NULL: PostgreSQL can ALTER COLUMN ... SET NOT NULL, while SQLite cannot add that constraint later and needs the documented table rebuild (create new table, copy, drop, rename) inside a transaction with foreign keys checked. Run it on a copy, verify counts and NULLs, and keep a rollback script.

**Evaluation anchors (0–2 points each)**

- C: Explains why the direct change fails and the expand-backfill-enforce sequence
- J: States the SQLite rebuild limitation and the PostgreSQL alternative
- V: Verifies no NULLs remain and row counts match
- S: Tests on a copy and keeps a rollback path

**Common errors**

- Use a fake default like 0 that hides missing weights

**Follow-up:** Why might a default of 0 be worse than a temporary NULL?

### TM07 · Decide between a view and a generated column

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Views](../../modules/m06/views/README.md) · [Generated columns](../../modules/m06/generated-columns/README.md)

**Question:** Several reports repeat quantity * unit_price_cents and the same filters. Explain when you would use a view and when a generated column.

**Model answer:** A generated column computes a value from other columns of the same row, such as line_total_cents, and keeps it consistent automatically; it suits a simple per-row formula and can be indexed (SQLite indexes virtual or stored generated columns; PostgreSQL indexes only stored ones). A view stores a query, so it can join tables and apply shared filters like excluding cancelled orders, giving reports one definition. Neither stores extra truth: a view is recomputed when queried, and changing it can affect every report that depends on it.

**Evaluation anchors (0–2 points each)**

- C: Distinguishes per-row computed values from stored queries
- J: Chooses each by scope and maintenance cost
- V: Compares report outputs before and after introducing the view
- S: Communicates a view change to the owners of dependent reports

**Common errors**

- Think a view stores a copy of the data

**Follow-up:** What checks would you run before changing a view used by several reports?

### TM08 · Explain an idempotent upsert

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [UPSERT with ON CONFLICT](../../modules/m07/upsert/README.md) · [RETURNING](../../modules/m07/returning/README.md)

**Question:** A nightly import of supplier prices sometimes runs twice. Explain how you would load it so a second run causes no duplicates or errors.

**Model answer:** Give the target a key that identifies a row, for example UNIQUE (supplier_id, sku), and use INSERT ... ON CONFLICT (supplier_id, sku) DO UPDATE SET price = excluded.price, which both engines support. Running it again updates rows to the same values instead of inserting duplicates. Wrap the batch in a transaction, use RETURNING or a count of changes to log how many rows were inserted or updated, and add a WHERE on the update if unchanged rows should not be touched.

**Evaluation anchors (0–2 points each)**

- C: Uses a unique key with ON CONFLICT DO UPDATE and excluded
- J: Explains idempotence and the race in check-then-insert
- V: Runs the import twice in a test and compares row counts
- S: Logs inserted and updated counts for operators

**Common errors**

- Check existence with a SELECT and then INSERT, which races under concurrency

**Follow-up:** Why is SELECT-then-INSERT unsafe with two importers running at once?

### TM09 · Explain savepoints for partial recovery

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Savepoints and error recovery](../../modules/m07/savepoints/README.md) · [Transactions and ACID](../../modules/m07/transactions/README.md)

**Question:** An import of 1,000 rows should skip invalid rows but keep the valid ones in one transaction. Explain how savepoints help and their limits.

**Model answer:** Within the outer transaction, set SAVEPOINT before each row or small batch; on an error, ROLLBACK TO SAVEPOINT undoes only that part and the transaction can continue, which PostgreSQL otherwise refuses after an error. Record each rejected row with its reason. The whole import still commits or rolls back as one unit. Savepoints add overhead, so validating data before inserting, or loading into a staging table, is often simpler for large batches.

**Evaluation anchors (0–2 points each)**

- C: Explains savepoint, rollback to savepoint and continuing the transaction
- J: Weighs savepoints against validation or staging
- V: Counts accepted plus rejected rows against the input
- S: Reports rejected rows with reasons instead of dropping them silently

**Common errors**

- Think ROLLBACK TO SAVEPOINT ends the transaction

**Follow-up:** When would a staging table be the better design?

### TM10 · Explain a lost update and how to prevent it

Difficulty: Advanced · Recommended seniority: Mid-level.

Curriculum references: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

**Question:** Two clerks read stock = 10, each sells 3 units and writes stock = 7. Explain what went wrong and two ways to prevent it in PostgreSQL.

**Model answer:** This is a lost update: both read the same value and the second write overwrote the first, so 6 units left but stock shows 7. Prevent it by updating relative to the current value in one statement, UPDATE stock SET quantity = quantity - 3 WHERE ... AND quantity >= 3, checking the affected row count; or by locking the row with SELECT ... FOR UPDATE before computing; or by optimistic checks with a version column. A CHECK (quantity >= 0) backs every approach.

**Evaluation anchors (0–2 points each)**

- C: Names the lost update and explains the interleaving
- J: Compares atomic update, row locks and optimistic checks
- V: Reproduces it with two sessions on a disposable database
- S: Adds a database constraint so errors fail loudly

**Common errors**

- Rely on READ COMMITTED to prevent the overwrite

**Follow-up:** How would you reproduce the problem with two psql sessions?

### TM11 · Explain normalization with a concrete anomaly

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Second and third normal forms](../../modules/m08/second-third-normal-forms/README.md) · [BCNF and when to stop](../../modules/m08/bcnf-and-limits/README.md)

**Question:** An order_items table also stores customer_name and category_name. Explain the anomalies this causes and how normalization fixes them.

**Model answer:** customer_name is determined by the customer (order_id → customer_id → customer_name) and category_name by the product's category (product_id → category_id → category_name): neither depends on the order line itself, so these are partial and transitive dependencies. Renaming a customer requires updating many rows (update anomaly), a category without products cannot be stored (insert anomaly), and deleting the last line loses information (delete anomaly). Moving each fact to the table whose key determines it removes them: the name to customers, with orders keeping only customer_id, and the category name to categories, with products keeping only category_id. Moving customer_name to orders would not be enough, because a customer with several orders would still repeat the name. Joins rebuild the report.

**Evaluation anchors (0–2 points each)**

- C: Identifies the dependencies and the three anomalies
- J: Moves each fact to the table whose key determines it
- V: Checks that the joined report matches the old one
- S: Distinguishes historical values that should be copied, such as the sale price

**Common errors**

- Recite normal form definitions without an example
- Move customer_name to orders, which still repeats it for every order of the same customer

**Follow-up:** When would you keep a copied value on purpose?

### TM12 · Justify a denormalization

Difficulty: Advanced · Recommended seniority: Mid-level.

Curriculum references: [Denormalization trade-offs](../../modules/m08/denormalization/README.md) · [Reviewing a data model](../../modules/m08/model-review/README.md)

**Question:** A dashboard reads total stock per product thousands of times a minute and summing stock_movements is slow. Explain when a denormalized stock column is justified and how you keep it correct.

**Model answer:** First measure: an index on stock_movements(product_id) or a summary query may be enough. If not, store current stock in a column or summary table and update it in the same transaction as each movement, so both change together; a trigger can enforce this. The movements remain the source of truth, so schedule a reconciliation that compares the stored value with sum(quantity) and alerts on differences. Document the duplicated fact and who maintains it.

**Evaluation anchors (0–2 points each)**

- C: Keeps movements as source of truth and updates the copy transactionally
- J: Justifies the change with measured cost versus alternatives
- V: Adds a reconciliation check with alerts
- S: Documents ownership of the duplicated value

**Common errors**

- Denormalize before measuring

**Follow-up:** What would your reconciliation query look like?

### TM13 · Read an execution plan

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Reading execution plans](../../modules/m09/execution-plans/README.md) · [How a query is executed](../../modules/m09/query-execution/README.md)

**Question:** A query filtering orders by customer_id is slow. Explain how you would use EXPLAIN on SQLite and PostgreSQL to understand why.

**Model answer:** In SQLite, EXPLAIN QUERY PLAN shows SCAN orders when the whole table is read and SEARCH orders USING INDEX when an index is used. In PostgreSQL, EXPLAIN shows nodes such as Seq Scan or Index Scan with estimated rows and cost, and EXPLAIN ANALYZE runs the query and adds actual rows and time. A full scan on a selective filter suggests a missing index on customer_id; a large gap between estimated and actual rows suggests stale statistics. Read the plan from the innermost nodes outwards.

**Evaluation anchors (0–2 points each)**

- C: Reads scan versus index nodes on both engines
- J: Connects plan evidence to a hypothesis such as a missing index or stale statistics
- V: Compares estimated and actual rows with EXPLAIN ANALYZE on a copy
- S: Knows EXPLAIN ANALYZE executes the statement and wraps writes in a rollback

**Common errors**

- Run EXPLAIN ANALYZE on a DELETE in production to measure it

**Follow-up:** Why might the planner still choose a full scan on a tiny table?

### TM14 · Design a composite index

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Composite and covering indexes](../../modules/m09/composite-indexes/README.md) · [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md)

**Question:** The most frequent query is WHERE customer_id = ? AND ordered_on >= ? ORDER BY ordered_on. Explain the index you would create and which queries it would not help.

**Model answer:** Create an index on (customer_id, ordered_on): equality columns first, then the range or sort column, so the engine seeks one customer and reads dates already in order. It does not help a filter on ordered_on alone, because the leading column is missing, nor predicates that wrap the column in a function, such as date(ordered_on) = ?, unless an expression index matches. Confirm with EXPLAIN and remove a single-column index on customer_id that becomes redundant.

**Evaluation anchors (0–2 points each)**

- C: Orders columns equality first, then range or sort
- J: Explains the leftmost-prefix rule and function-wrapped predicates
- V: Confirms with EXPLAIN on representative data
- S: Considers the write cost and removes redundant indexes

**Common errors**

- Put the range column first

**Follow-up:** Would (ordered_on, customer_id) serve this query as well? Why?

### TM15 · Diagnose an N+1 query problem

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [N+1 queries and batching](../../modules/m09/n-plus-one/README.md)

**Question:** An order list page runs one query for the orders and then one query per order for its items. It is slow with 500 orders. Explain the problem and the fix.

**Model answer:** This is the N+1 pattern: 501 round trips whose per-query overhead dominates, even if each query is fast. Fetch the items in one query, with a JOIN or WHERE order_id IN (...) over the page's IDs, and group them in the application, or aggregate in SQL. Measure by counting queries per request before and after, and keep pagination so the single query stays bounded.

**Evaluation anchors (0–2 points each)**

- C: Explains round-trip overhead and the N+1 shape
- J: Chooses a set-based fetch and explains the trade-off with payload size
- V: Measures queries per request before and after
- S: Keeps results bounded with pagination

**Common errors**

- Add an index and keep 501 queries

**Follow-up:** How would you detect N+1 patterns before users notice?

### TM16 · Explain OFFSET versus keyset pagination

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Keyset pagination](../../modules/m09/keyset-pagination/README.md)

**Question:** An activity feed uses LIMIT 20 OFFSET n and page 500 is slow; users also see repeated rows when new orders arrive. Explain why and propose a better approach.

**Model answer:** OFFSET still reads and discards all earlier rows, so cost grows with the page number, and inserts shift positions so rows repeat or are skipped. Keyset pagination remembers the last row's sort key and asks for rows after it, for example WHERE (ordered_on, order_id) < (?, ?) ORDER BY ordered_on DESC, order_id DESC LIMIT 20, backed by an index on those columns. It cannot jump to an arbitrary page number, which is usually acceptable for feeds.

**Evaluation anchors (0–2 points each)**

- C: Explains the cost and instability of OFFSET
- J: Designs a keyset condition with a unique tie-breaker and index
- V: Checks that consecutive pages neither overlap nor skip rows
- S: Explains the lost random access to the product team

**Common errors**

- Use keyset on a non-unique key without a tie-breaker

**Follow-up:** What changes if users sort by price instead of date?

### TM17 · Design least-privilege roles

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Roles and privileges](../../modules/m10/roles-privileges/README.md)

**Question:** An application and a reporting tool both connect to PostgreSQL as the database owner. Explain the risk and the roles you would create instead.

**Model answer:** The owner can drop or alter every table, so a bug, a leaked password or an injection in either tool can destroy the schema. Create an owner role used only for migrations, an application role with SELECT, INSERT, UPDATE and DELETE on the tables it needs, and a read-only reporting role with SELECT only. Grant through group roles, use ALTER DEFAULT PRIVILEGES so new tables are covered, and verify each role by trying an action it must not perform.

**Evaluation anchors (0–2 points each)**

- C: Separates owner, application and read-only roles with fitting grants
- J: Explains blast radius and default privileges
- V: Verifies with a denied action on a disposable database
- S: Keeps role passwords out of code and rotates the old shared credential

**Common errors**

- Give the reporting tool write access "just in case"

**Follow-up:** How would you prove the reporting role cannot write?

### TM18 · Run SQL safely from a script

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Python sqlite3 module (optional)](../../modules/m10/python-sqlite3/README.md) · [Scripting with psql](../../modules/m10/psql-scripting/README.md)

**Question:** A cron job runs a psql script and a Python sqlite3 script. Both sometimes fail halfway and still report success. Explain how you would make them reliable.

**Model answer:** For psql, set ON_ERROR_STOP so the first error stops the script with a non-zero exit status, use -X to ignore personal settings, and wrap the changes in a single transaction (BEGIN/COMMIT or --single-transaction). For Python, use parameters, commit explicitly or use the connection as a context manager so errors roll back, enable foreign keys, and let exceptions exit non-zero. The scheduler should alert on a non-zero status, and logs should record row counts without secrets.

**Evaluation anchors (0–2 points each)**

- C: Names ON_ERROR_STOP, transactions and Python commit or rollback behaviour
- J: Explains why exit status matters to the scheduler
- V: Forces an error in a test and checks the status and data
- S: Logs counts and errors without exposing credentials

**Common errors**

- Catch every exception and print "done"

**Follow-up:** How would you test the failure path?

### TM19 · Share production-like data for testing

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Sensitive data and privacy](../../modules/m10/data-privacy/README.md) · [Backup and restore](../../modules/m10/backup-restore/README.md)

**Question:** A developer asks for a copy of the customer table to debug locally. Explain what you would provide and why.

**Model answer:** Real personal data should not leave the controlled environment without need and approval. Prefer fictional data like the practice dataset, or a reduced extract with names and emails replaced by synthetic values (for example customer_id || '@example.com') and only the columns needed. Check the result for remaining personal data, record who received it and when it must be deleted, and follow the organisation's retention rules.

**Evaluation anchors (0–2 points each)**

- C: Proposes fictional or masked data limited to needed columns
- J: Balances debugging needs against privacy and retention
- V: Scans the extract for remaining personal data
- S: Records the handover and deletion date

**Common errors**

- Send a full production dump because it is the fastest

**Follow-up:** How would you check that the masked copy still reproduces the bug?

### TM20 · Design order processing as one transaction

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Order Processing with Transactions](../../projects/order-processing-transactions/README.md)

**Question:** Explain how you would ship an order: mark it shipped, record sale movements and reduce stock, so that it never ships twice or drives stock negative.

**Model answer:** In one transaction: UPDATE orders SET status = 'shipped' WHERE order_id = ? AND status = 'pending' and require exactly one affected row, which makes a second attempt a no-op; insert one sale movement per item; decrement stock with an atomic UPDATE guarded by a CHECK (quantity >= 0). Any failure rolls everything back. Test the double-ship and the insufficient-stock paths, and confirm movements and stock match after each run.

**Evaluation anchors (0–2 points each)**

- C: Uses a guarded status update, movements and atomic stock change in one transaction
- J: Explains idempotence and why constraints back the logic
- V: Tests double-ship and insufficient stock
- S: Returns a clear error instead of a partial shipment

**Common errors**

- Check the status in the application and then update without a condition

**Follow-up:** What should the caller see when stock is insufficient?

### TM21 · Explain a revenue report to a non-technical stakeholder

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Analytics with Window Functions](../../projects/window-analytics/README.md) · [Sales & Stock Reports](../../projects/sales-stock-reports/README.md)

**Question:** Your revenue-share report says Office Supplies is 33.2% of revenue. A manager asks why the shares add up to 99.9%. Explain your answer.

**Model answer:** Each share is rounded to one decimal place separately, so the rounded parts need not add up to exactly 100%; the unrounded values do. State the rule used (non-cancelled orders, prices at the time of sale), offer exact values or a rounding method that preserves the total if the report requires it, and show the base total so the manager can reconcile it. Avoid jargon such as window functions in the explanation.

**Evaluation anchors (0–2 points each)**

- C: Explains independent rounding correctly
- J: States the business rules behind the numbers
- V: Provides the base total for reconciliation
- S: Communicates clearly without jargon or manual adjustments

**Common errors**

- Adjust one category by hand so the total reaches 100%

**Follow-up:** How would you check the report against the raw data?

### TM22 · Reconcile two data sources with set operations

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [UNION, INTERSECT and EXCEPT](../../modules/m04/set-operations/README.md) · [Semi-joins and anti-joins](../../modules/m04/semi-anti-joins/README.md)

**Question:** Warehouse and sales systems each export a list of product IDs sold yesterday. Explain how you would find the differences in SQL.

**Model answer:** Load both into tables and run EXCEPT in both directions: sales EXCEPT warehouse shows products sold but not moved, and warehouse EXCEPT sales shows the reverse; INTERSECT shows the matches. EXCEPT removes duplicates, so compare quantities with a FULL JOIN or with aggregated counts per product when duplicates matter. NOT EXISTS gives the same anti-join and lets you return extra columns.

**Evaluation anchors (0–2 points each)**

- C: Uses EXCEPT both ways and INTERSECT correctly
- J: Explains duplicate removal and when to compare counts instead
- V: Validates with a known difference planted in test data
- S: Reports differences to both system owners rather than fixing one side silently

**Common errors**

- Check only one direction of the difference

**Follow-up:** What would you do if the same product appears twice in one export?

### TM23 · Build a pivot-style summary

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Conditional aggregation](../../modules/m03/conditional-aggregation/README.md) · [Building summary reports](../../modules/m03/summary-reports/README.md)

**Question:** A manager wants one row per customer with columns for shipped, pending and cancelled order counts. Explain how you would write it portably.

**Model answer:** Group by customer and use conditional aggregation: sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END) AS shipped, and the same for the other statuses. This works on both engines; PostgreSQL and SQLite 3.30+ also accept count(*) FILTER (WHERE status = 'shipped'). Start from customers with a LEFT JOIN so customers without orders show zeros, and check that the three columns add up to the order count per customer.

**Evaluation anchors (0–2 points each)**

- C: Writes conditional aggregation correctly and mentions FILTER
- J: Chooses the portable form and includes customers without orders
- V: Checks that the columns sum to the total per customer
- S: Flags that new statuses need a report change

**Common errors**

- Run three separate queries and merge them by hand

**Follow-up:** What happens to the report if a new status is added?

### TM24 · Compare a correlated subquery with a join

Difficulty: Intermediate · Recommended seniority: Mid-level.

Curriculum references: [Correlated subqueries](../../modules/m05/correlated-subqueries/README.md) · [Joins with aggregation](../../modules/m04/joins-with-aggregation/README.md)

**Question:** A query lists each customer with SELECT name, (SELECT max(ordered_on) FROM orders o WHERE o.customer_id = c.customer_id) FROM customers c. Explain how it works and when you would rewrite it.

**Model answer:** The subquery is correlated: logically it runs once per customer using that row's customer_id, and returns NULL for customers without orders. It is clear and correct, and with an index on orders(customer_id, ordered_on) each lookup is cheap. When several values per customer are needed, or the plan shows repeated scans, a LEFT JOIN to an aggregated derived table (one row per customer) computes everything in one pass. Rewrite only with evidence from the plan, and check the results match, including customers without orders.

**Evaluation anchors (0–2 points each)**

- C: Explains per-row evaluation and the NULL for customers without orders
- J: Compares readability, indexing and a single-pass rewrite
- V: Uses the plan and a result comparison as evidence
- S: Avoids premature rewrites of clear, correct queries

**Common errors**

- Rewrite with an INNER JOIN and lose customers without orders

**Follow-up:** Which index would make the correlated version efficient?

## Senior

### TS01 · Choose an isolation strategy for a booking rule

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

**Question:** A rule says at least one warehouse must stay open. Two managers close different warehouses at the same moment and both succeed. Explain the anomaly and how you would enforce the rule in PostgreSQL.

**Model answer:** This is write skew: each transaction reads a snapshot where two warehouses are open, writes a different row, and no row conflict is detected under READ COMMITTED or REPEATABLE READ. Options: run the check and the update under SERIALIZABLE and retry on serialization failure; lock the rows that the check depends on with SELECT ... FOR UPDATE on all open warehouses; or serialise the operation with an advisory lock or a single guard row. Choose by contention and complexity, and test with two concurrent sessions.

**Evaluation anchors (0–2 points each)**

- C: Names write skew and why snapshot isolation misses it
- J: Compares SERIALIZABLE with retries, explicit locks and a guard row
- V: Reproduces the race with two sessions before and after the fix
- S: Bounds retries and reports a clear conflict to the user

**Common errors**

- Assume REPEATABLE READ prevents every anomaly

**Follow-up:** What does the application need to do when SERIALIZABLE aborts a transaction?

### TS02 · Investigate a query that became slow overnight

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Statistics and maintenance](../../modules/m09/statistics-maintenance/README.md) · [Reading execution plans](../../modules/m09/execution-plans/README.md)

**Question:** A PostgreSQL report that took 200 ms now takes 20 s after a large data load. Nothing in the code changed. Explain how you would investigate and fix it.

**Model answer:** Compare the current plan with a known good one using EXPLAIN (ANALYZE, BUFFERS) on a copy or a safe read-only query. After a bulk load, statistics are often stale, so estimates are far from actual rows and the planner picks a bad join or scan; running ANALYZE on the affected tables usually restores the plan. Also check table bloat and autovacuum activity, new data skew, and missing indexes. Change one thing at a time, measure again, and add ANALYZE to the load procedure so it does not recur.

**Evaluation anchors (0–2 points each)**

- C: Links estimate errors to stale statistics and plan changes
- J: Prioritises hypotheses and changes one variable at a time
- V: Measures before and after with the same query and data
- S: Fixes the process, not just the incident, and communicates the cause

**Common errors**

- Add indexes at random until it gets faster

**Follow-up:** How would you prevent the same regression after the next load?

### TS03 · Plan a zero-downtime schema change

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Schema Migration & Refactoring](../../projects/schema-migration-refactoring/README.md) · [Schema migration basics](../../modules/m06/schema-migrations/README.md)

**Question:** You must rename customers.name to full_name in PostgreSQL while two application versions run during a rolling deploy. Explain your plan.

**Model answer:** A direct rename breaks the old version immediately. Use expand and contract: add full_name and keep it in sync with name for every writer, including old instances that know nothing about full_name: a trigger that copies name on insert and update does that, whereas dual writes from the new version alone leave old-version inserts and updates unsynchronized. Backfill existing rows in batches, reconcile any rows that still differ, then switch reads to full_name, and once no old version runs, stop writing name and drop it in a later release. Each step is backward compatible and reversible, takes short locks, and is verified by comparing the two columns before the contract step.

**Evaluation anchors (0–2 points each)**

- C: Describes expand, migrate, switch and contract steps
- J: Explains compatibility between versions and lock duration
- V: Verifies the columns match before dropping the old one
- S: Keeps each step reversible and coordinated with the deploy

**Common errors**

- Rename and deploy at the same time, accepting errors during the rollout
- Dual-write only from the new version and switch reads while old instances still write

**Follow-up:** How would you backfill a large table without long locks?

### TS04 · Prove a performance improvement

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Query Performance Tuning](../../projects/query-performance-tuning/README.md) · [Composite and covering indexes](../../modules/m09/composite-indexes/README.md)

**Question:** A pull request rewrites a report query and adds two indexes, claiming it is 10× faster. As reviewer, explain what evidence you would ask for before approving.

**Model answer:** First, correctness: the new query must return exactly the same rows on representative data, checked in a way that keeps duplicates, because plain EXCEPT removes them and would accept a rewrite that changes how many times a row appears: use EXCEPT ALL in both directions on PostgreSQL, or on either engine group each result by all its columns with count(*) and compare those grouped rows with EXCEPT in both directions, or compare complete sorted outputs. Include edge cases such as NULLs and ties. Then performance: before and after plans and timings on realistic data volumes, repeated runs with a warm and a cold cache, and the write cost of the new indexes on inserts. Ask which index actually helps, drop the other, and record the measurement method so it can be repeated.

**Evaluation anchors (0–2 points each)**

- C: Requires result equivalence plus plans and timings
- J: Weighs read gains against write and maintenance cost
- V: Asks for repeatable measurements on realistic data
- S: Gives actionable review feedback rather than a blanket rejection

**Common errors**

- Approve based on one timing on the developer's laptop
- Prove equivalence with plain EXCEPT, which hides a change in duplicate counts

**Follow-up:** How would you check that the new indexes do not slow down the import job?

### TS05 · Design a secure data access layer

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Secure Data Access Layer](../../projects/secure-data-access-layer/README.md) · [Roles and privileges](../../modules/m10/roles-privileges/README.md)

**Question:** You are designing how three services access one PostgreSQL database holding customer data. Explain the controls you would put in place.

**Model answer:** One role per service with only the grants it needs, owned objects managed by a separate migration role, and no shared superuser. Applications use parameterized queries only; dynamic identifiers come from allow-lists. Credentials come from a secret store, are rotated, and never appear in logs. Sensitive tables can use views or row-level security to limit columns and rows. Connections use TLS, access is logged, backups are protected and tested, and each control is checked with a test that a denied action really fails.

**Evaluation anchors (0–2 points each)**

- C: Covers roles, parameters, secrets, row or column limits and transport
- J: Explains defence in depth and least privilege
- V: Tests each control with an action that must be denied
- S: Includes audit, rotation and incident response

**Common errors**

- Rely on the network perimeter and share one powerful role

**Follow-up:** How would you limit which columns the support service can read?

### TS06 · Define a backup and recovery strategy

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Backup and restore](../../modules/m10/backup-restore/README.md) · [Sensitive data and privacy](../../modules/m10/data-privacy/README.md)

**Question:** The business says losing more than one hour of orders is unacceptable and the system must be back within four hours. Explain the backup and recovery strategy you would propose for PostgreSQL.

**Model answer:** Translate the requirements into targets: recovery point objective of one hour and recovery time objective of four hours. Nightly pg_dump alone cannot meet a one-hour RPO, so add retained base backups with continuous WAL archiving for point-in-time recovery, stored separately from the server and encrypted; this lets you restore to just before an accidental DELETE. A streaming replica helps the four-hour RTO as an availability measure, but it is not a backup: it replays the same mistake within seconds, so it complements the archive and never replaces it. Document the restore runbook, rehearse it regularly on a disposable server and time it, monitor backup jobs, and apply retention and privacy rules to the copies.

**Evaluation anchors (0–2 points each)**

- C: Maps requirements to RPO and RTO and to fitting techniques
- J: Explains why dumps, WAL archiving and replicas serve different goals
- V: Rehearses and times restores to prove the RTO
- S: Protects and retains copies according to policy

**Common errors**

- Treat a replica as a backup that protects against accidental deletes

**Follow-up:** Why does a replica not protect you from a mistaken DELETE?

### TS07 · Review a data model for a new feature

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Reviewing a data model](../../modules/m08/model-review/README.md) · [From requirements to entities](../../modules/m08/requirements-to-entities/README.md)

**Question:** A team proposes adding returns: a returns table with order_id, a free-text items column and a refund amount. Explain how you would review this model.

**Model answer:** Start from the questions the business must answer: which units of which order lines were returned, why, when, and how much was refunded. Free-text items cannot be validated or reported on, so model return_items referencing the order line (order_id, product_id) with quantity, plus constraints that returned quantity does not exceed the sold quantity and refunds are non-negative. Decide how returns affect stock movements, record reasons as a controlled list, and test the model with sample queries before approving.

**Evaluation anchors (0–2 points each)**

- C: Proposes line-level return items with keys and constraints
- J: Derives the model from business questions and stock impact
- V: Tests the model with sample queries and invalid inserts
- S: Gives the team constructive, prioritised feedback

**Common errors**

- Review only naming and types, not the questions the model must answer

**Follow-up:** Which rule here cannot be expressed as a simple CHECK, and how would you enforce it?

### TS08 · Plan a migration from SQLite to PostgreSQL

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [SQLite and PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.md) · [Python sqlite3 module (optional)](../../modules/m10/python-sqlite3/README.md)

**Question:** An application outgrew SQLite and must move to PostgreSQL. Explain the risks you would look for and how you would validate the move.

**Model answer:** Look for values SQLite accepted that PostgreSQL rejects (type affinity, text in numeric columns, invalid dates), constraints that were declared but not enforced, such as foreign keys without the pragma, differences in functions and date handling, case-sensitive LIKE and collation, integer division, and AUTOINCREMENT versus identity columns. Profile the data first, convert with an explicit script, run the application's queries on both engines and compare results, reconcile row counts and checksums per table, and plan a rehearsal and a rollback window.

**Evaluation anchors (0–2 points each)**

- C: Lists concrete engine differences that affect data and queries
- J: Plans profiling, explicit conversion and a rehearsal
- V: Validates with result comparison and per-table reconciliation
- S: Keeps a rollback path and communicates the cutover plan

**Common errors**

- Assume a dump from one engine loads unchanged into the other

**Follow-up:** Which query would you run first to find data PostgreSQL will reject?

### TS09 · Handle deadlocks in production

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Locking and concurrency](../../modules/m07/locking-concurrency/README.md) · [Order Processing with Transactions](../../projects/order-processing-transactions/README.md)

**Question:** PostgreSQL logs show occasional deadlocks between the order shipping job and a price update job. Explain how you would diagnose and reduce them.

**Model answer:** The deadlock log entry names both processes, the statements and the locked rows; use it to find which rows each job locks and in what order. Deadlocks come from acquiring the same locks in opposite orders, so make both jobs lock rows in one consistent order, such as ascending product_id, keep transactions short, and batch large updates. PostgreSQL aborts one transaction, so the application must retry it a bounded number of times. Monitor the deadlock count to confirm the fix.

**Evaluation anchors (0–2 points each)**

- C: Explains lock ordering as the cause and reads the deadlock log
- J: Proposes consistent ordering, short transactions and batching
- V: Monitors the deadlock rate before and after the change
- S: Adds bounded retries and avoids masking the problem

**Common errors**

- Raise lock timeouts and hope the deadlocks disappear

**Follow-up:** How would you reproduce the deadlock in a test?

### TS10 · Resolve conflicting numbers between two reports

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Grouping pitfalls](../../modules/m03/grouping-pitfalls/README.md) · [Sales & Stock Reports](../../projects/sales-stock-reports/README.md)

**Question:** Finance and Sales present different revenue totals for January from the same database. Explain how you would find the cause and settle on one number.

**Model answer:** Get both queries and compare their definitions: which statuses count, whether dates use order or shipping date, price at sale versus current price, time zone and period boundaries, and joins that drop or duplicate rows. Reconcile step by step from a shared base total, for example by computing both totals per order and listing orders where they differ. Agree a documented definition with both teams, implement it once, for example as a view, and keep a reconciliation check.

**Evaluation anchors (0–2 points each)**

- C: Lists the definition differences that usually explain gaps
- J: Reconciles per order from a common base
- V: Keeps an automated reconciliation check after agreement
- S: Facilitates agreement and documents the definition neutrally

**Common errors**

- Pick the number from the more senior team

**Follow-up:** How would you prevent the definitions from drifting apart again?

### TS11 · Remove an unused table safely

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Dropping objects safely](../../modules/m06/dropping-safely/README.md) · [Schema migration basics](../../modules/m06/schema-migrations/README.md)

**Question:** A legacy table looks unused and the team wants to drop it today. Explain the process you would follow.

**Model answer:** Prove it is unused before deleting anything: search the code and scripts, check dependent views, foreign keys and functions (PostgreSQL refuses DROP without CASCADE when objects depend on it), and look at access statistics or logs over a full business cycle. Then take a backup of the table, revoke access or rename it for a grace period so any hidden user fails loudly, and drop it in a reviewed migration after the period. Never use CASCADE without reading what it would remove.

**Evaluation anchors (0–2 points each)**

- C: Checks code, dependencies and access evidence before dropping
- J: Uses a reversible grace period instead of an immediate drop
- V: Keeps a backup and verifies nothing breaks during the grace period
- S: Pushes back on the deadline with a clear, low-risk plan

**Common errors**

- Drop with CASCADE to get past the dependency error

**Follow-up:** What evidence would convince you the table is really unused?

### TS12 · Make a slow search scale

Difficulty: Advanced · Recommended seniority: Senior.

Curriculum references: [Index-friendly predicates](../../modules/m09/index-friendly-predicates/README.md) · [B-tree indexes](../../modules/m09/btree-indexes/README.md)

**Question:** Customer support searches products with WHERE lower(name) LIKE '%' || ? || '%' and it gets slower as the catalogue grows. Explain your options on SQLite and PostgreSQL.

**Model answer:** A leading wildcard and a function on the column prevent a normal B-tree index from narrowing the search, so every row is scanned. If prefix search is acceptable, index the expression lower(name): PostgreSQL can use it for lower(name) LIKE 'abc%' when the index uses text_pattern_ops or a C collation, while SQLite uses it for the range lower(name) >= 'abc' AND lower(name) < 'abd' but not for LIKE. To keep today's arbitrary-substring behaviour, use trigram indexing: pg_trgm with a GIN index in PostgreSQL, and an FTS5 table with tokenize='trigram' in SQLite (3.34+, patterns of at least three characters). Token-based full-text search (tsvector, or FTS5 with its default tokenizer) is a different behaviour: it matches words, so 'abl' does not find 'cable'; offer it only if support agrees that word search is what they need. Choose by the search behaviour users really need, and compare plans and timings at realistic size.

**Evaluation anchors (0–2 points each)**

- C: Explains why the predicate defeats a B-tree index
- J: Compares expression, trigram and token-based options per engine and their behaviour
- V: Measures plans and timings at realistic size
- S: Clarifies user needs and keeps the query parameterized

**Common errors**

- Add a plain index on name and expect the substring search to use it
- Replace substring search with token-based full-text search without telling users the behaviour changes

**Follow-up:** What would you ask support before choosing between prefix and substring search?

## Navigation

[Guide](../../README.md) · [Previous: SQL exercises](../../exercises/README.md) · [Next: Junior mock interview](../../interviews/mocks/junior/README.md)
