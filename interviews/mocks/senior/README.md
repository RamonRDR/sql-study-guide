# Senior mock interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

- Complete a 60-minute Senior mock interview with self-assessment
- Lead decisions on concurrency, data access and incident recovery in a 60-minute mock

## Prerequisites

[Senior quizzes](../../../quizzes/senior/README.md) · [Technical interview questions](../../../interviews/questions/README.md)

## Instructions

Run the mock alone or with a person as interviewer, and keep to the agenda. Answer aloud or in writing using only the scenario and the fictional practice dataset; if you try SQL, use a disposable database, never a real one. Read only the scenario and the rounds before answering; the interviewer notes below are for the interviewer, or for you after you answer. An interviewer asks each round's question and its follow-up within the round's time, clarifies without giving the answer or changing the facts, and records evidence for each score. When the time for a round ends, move on; anything unanswered scores 0.

[Canonical catalog](../../../curriculum/mock-catalog.json) · [Technical specification](../../../docs/specs/mock-interviews/README.md)

## Scenario

You are the senior engineer responsible for the fictional shop's PostgreSQL production database, with continuous WAL archiving and base backups. Several services and an analytics team depend on it; explain decisions, risks and evidence as you would to your team.

Difficulty: Advanced · Recommended seniority: Senior.

## Agenda

- Opening · 5 min
- MS01-R1 · Selling the last unit · 15 min
- MS01-R2 · Direct SQL access for analysts · 15 min
- MS01-R3 · Recovering from a bad bulk update · 20 min
- Closing · 5 min

**Total: 60 min**

## Rounds

### MS01-R1 · Selling the last unit (15 min)

Curriculum references: [Isolation levels and anomalies](../../../modules/m07/isolation-levels/README.md) · [Locking and concurrency](../../../modules/m07/locking-concurrency/README.md) · [Order Processing with Transactions](../../../projects/order-processing-transactions/README.md) · [Denormalization trade-offs](../../../modules/m08/denormalization/README.md)

**Question:** Stock is the sum of stock_movements per product and warehouse. The shipping service checks that the sum is at least the quantity, then inserts a negative sale movement, at READ COMMITTED. Two orders for the last unit ship at the same moment and stock becomes -1. Explain why and how you would fix it.

**Follow-up:** You choose SERIALIZABLE. What must the shipping service now do?

### MS01-R2 · Direct SQL access for analysts (15 min)

Curriculum references: [Roles and privileges](../../../modules/m10/roles-privileges/README.md) · [Sensitive data and privacy](../../../modules/m10/data-privacy/README.md) · [Views](../../../modules/m06/views/README.md) · [How a query is executed](../../../modules/m09/query-execution/README.md)

**Question:** The analytics team asks for direct SQL access to production to build ad hoc reports, including customer emails. Explain what you would provide and what you would refuse.

**Follow-up:** Marketing needs the emails of customers who bought cables for a campaign. How do you handle it?

### MS01-R3 · Recovering from a bad bulk update (20 min)

Curriculum references: [Backup and restore](../../../modules/m10/backup-restore/README.md) · [Transactions and ACID](../../../modules/m07/transactions/README.md) · [Schema migration basics](../../../modules/m06/schema-migrations/README.md) · [Schema Migration & Refactoring](../../../projects/schema-migration-refactoring/README.md)

**Question:** A migration script set category_id = 1 on every product in production 40 minutes ago. Orders keep arriving and the product pages are wrong. Lead the response: what do you do first, how do you repair the data and what changes afterwards?

**Follow-up:** Suppose there is no WAL archive, only last night's pg_dump. What changes?

## Interviewer notes

Read after answering. The model answer is one good answer, not the only one: accept technically equivalent reasoning that is justified.

### MS01-R1 · Selling the last unit

**Model answer:** Both transactions read a sum of 1 before either commits, and each inserts a new row, so there is no row conflict for the database to detect; REPEATABLE READ does not help either, because each transaction keeps its own snapshot. The CHECK quantity <> 0 constrains single rows, not the total. Options: serialise the writers of one product by locking its products row with SELECT ... FROM products WHERE product_id = ? FOR UPDATE before reading the sum, which is coarser than per warehouse and works only if every writer of movements does the same; run the check and insert under SERIALIZABLE and retry on serialization failures; or keep a stock balance table per product and warehouse updated atomically with UPDATE ... SET quantity = quantity - ? WHERE ... AND quantity >= ?, checking the affected row count, with a CHECK (quantity >= 0) and a reconciliation against the movements. Choose by contention and how many code paths write stock, and prove the fix with two concurrent sessions.

**Expected follow-up answer:** Retry the whole transaction on SQLSTATE 40001 a bounded number of times, keep the transaction short and free of external side effects such as emails until commit, and monitor the retry rate.

**Evaluation anchors (0–2 points each)**

- C: Explains the race as a read-then-insert with no row conflict
- J: Compares locking, SERIALIZABLE and a balance table by contention and code paths
- V: Reproduces the race with two sessions and adds an invariant check on stock
- S: Plans retries and monitoring and keeps side effects out of the transaction

**Common errors**

- Raise the isolation level to REPEATABLE READ, or rely on a CHECK on stock_movements, and assume the race is gone

### MS01-R2 · Direct SQL access for analysts

**Model answer:** Refuse shared application credentials, ownership and write privileges. Provide a dedicated read-only role, one login per analyst, granted through a group role, ideally on a read replica or reporting copy so heavy queries do not slow the shop; a replica is fine here because the goal is load isolation, not backup. Grant SELECT on reporting views rather than base tables, and leave email out of those views, exposing customer_id as a pseudonymous key, so personal data stays in the source. Set a statement_timeout for the role, log access, and agree shared definitions, such as which statuses count as revenue, in the views. Verify by logging in as the role and showing that writes, base-table reads and email access fail.

**Expected follow-up answer:** Confirm the purpose, approval and consent rules, deliver only the needed columns through a reviewed, time-bound extract or access, log it and agree when it is deleted.

**Evaluation anchors (0–2 points each)**

- C: Designs a read-only role, reporting views and load isolation
- J: Justifies least privilege, data minimization and why a replica fits this need
- V: Proves denied actions fail when logged in as the role
- S: Keeps personal data out of reach and explains the limits to the analysts

**Common errors**

- Share the application's credentials or grant SELECT on every table, including customer emails

### MS01-R3 · Recovering from a bad bulk update

**Model answer:** First stop further damage: halt the deployment and any job that might rerun the script, and tell the people affected, without improvising more writes. Assess scope: only products.category_id changed, while new orders are correct and must be kept. Restoring the whole database to before the script would lose 40 minutes of orders, so do not restore over production. Instead, use point-in-time recovery to restore the archive to a separate server at a moment just before the bad statement, extract (product_id, category_id), and compare it with production: only category_id should differ, and products created or legitimately changed since then need a decision. Load the extract into a staging table and apply a reviewed UPDATE ... FROM it in one transaction, check that the affected row count matches the expected number and that counts per category match a report from before the incident, then commit. Afterwards, hold a blameless review: migrations tested on a copy, run in a transaction with an expected row-count check, reviewed, and restore drills kept current.

**Expected follow-up answer:** Restore the dump to a separate server and use it the same way, but products created or recategorised since last night are not in it; reconcile them from application logs, the migration history or the product team, and state the remaining uncertainty openly.

**Evaluation anchors (0–2 points each)**

- C: Contains the damage, scopes it and repairs only the affected column
- J: Explains why a separate point-in-time restore beats restoring over production
- V: Checks affected rows and per-category counts before committing the repair
- S: Communicates during the incident and leads a blameless review with concrete changes

**Common errors**

- Restore the whole database over production, losing the orders taken since the script ran

## Human evaluation

Human assessment only. For each round, score C technical correctness, J justification and trade-offs, V verification and evidence, and S safety and communication with 0 (absent or wrong), 1 (partly correct, with a material gap) or 2 (complete and supported), using the round's anchors. Each round scores 0–8 and the session 0–24: 21–24 satisfactory, 15–20 revise, 0–14 insufficient. A critically unsafe proposal, such as an untested or unguarded write on production data, restoring over production and losing data, exposing personal data or a secret, granting ownership or superuser rights, or presenting evidence that was not gathered, makes the session insufficient whatever the score; record the reason and the safe alternative and keep the raw score. Opening, closing and follow-ups add no points. This is practice, not an automatic grader, a certification or a hiring promise.

### Score sheet

| Round | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MS01-R1 |  |  |  |  | /8 |
| MS01-R2 |  |  |  |  | /8 |
| MS01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Feedback

In the closing minutes, record one strength and one gap, each with the round and anchor as evidence; one concrete improvement linked to a curriculum reference above; the C/J/V/S scores, the total and any veto with its safe alternative; and a date to repeat the mock with the same rubric to check progress.

## Navigation

[Guide](../../../README.md) · [Previous: Mid-level mock interview](../../../interviews/mocks/mid/README.md)
