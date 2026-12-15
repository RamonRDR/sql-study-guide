# Junior mock interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

- Complete a 30-minute Junior mock interview with self-assessment
- Explain basic queries, joins and a safe single-row change in a 30-minute mock

## Prerequisites

[Junior quizzes](../../../quizzes/junior/README.md) · [Technical interview questions](../../../interviews/questions/README.md)

## Instructions

Run the mock alone or with a person as interviewer, and keep to the agenda. Answer aloud or in writing using only the scenario and the fictional practice dataset; if you try SQL, use a disposable database, never a real one. Read only the scenario and the rounds before answering; the interviewer notes below are for the interviewer, or for you after you answer. An interviewer asks each round's question and its follow-up within the round's time, clarifies without giving the answer or changing the facts, and records evidence for each score. When the time for a round ends, move on; anything unanswered scores 0.

[Canonical catalog](../../../curriculum/mock-catalog.json) · [Technical specification](../../../docs/specs/mock-interviews/README.md)

## Scenario

First week on a small shop's data team. The shop uses the fictional inventory dataset in SQLite, with a PostgreSQL copy for tests. Requests come from sales and support; explain your reasoning, not memorized syntax.

Difficulty: Foundational · Recommended seniority: Junior.

## Agenda

- Opening · 3 min
- MJ01-R1 · A recent-orders report · 7 min
- MJ01-R2 · Counting orders per customer · 8 min
- MJ01-R3 · Cancelling one order safely · 8 min
- Closing · 4 min

**Total: 30 min**

## Rounds

### MJ01-R1 · A recent-orders report (7 min)

Curriculum references: [Filtering with WHERE](../../../modules/m02/where-filters/README.md) · [Sorting with ORDER BY](../../../modules/m02/order-by/README.md) · [LIMIT and OFFSET](../../../modules/m02/limit-offset/README.md) · [INNER JOIN](../../../modules/m04/inner-join/README.md)

**Question:** Sales wants the most recent shipped orders, at most five, with the customer's name. Describe the query and how you would know the result is right.

**Follow-up:** Sales now also wants customers who have never had a shipped order, listed with no order. What changes?

### MJ01-R2 · Counting orders per customer (8 min)

Curriculum references: [LEFT JOIN and missing matches](../../../modules/m04/left-join/README.md) · [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../../../modules/m03/count-variants/README.md) · [NULL and three-valued logic](../../../modules/m01/null-semantics/README.md)

**Question:** A support report lists every customer with their number of orders. A customer who has never ordered shows 1. Explain the cause and the fix.

**Follow-up:** Support now wants only shipped orders counted. Where does WHERE o.status = 'shipped' go wrong?

### MJ01-R3 · Cancelling one order safely (8 min)

Curriculum references: [UPDATE](../../../modules/m07/update/README.md) · [Transactions and ACID](../../../modules/m07/transactions/README.md) · [UNIQUE and CHECK constraints](../../../modules/m06/unique-and-check/README.md)

**Question:** On a disposable copy of the database, a customer asks to cancel one pending order. Explain the steps you would take and what would make you stop.

**Follow-up:** The UPDATE reports 0 changed rows. What do you do?

## Interviewer notes

Read after answering. The model answer is one good answer, not the only one: accept technically equivalent reasoning that is justified.

### MJ01-R1 · A recent-orders report

**Model answer:** Join orders to customers on customer_id, filter WHERE o.status = 'shipped', and sort with ORDER BY o.ordered_on DESC, o.order_id DESC before LIMIT 5: the date carries the meaning and the unique order_id breaks ties, so the rows returned are deterministic. An inner join is safe here because customer_id is a required foreign key. To check it, count the shipped orders first (the practice dataset has three, so the report returns three rows, not five) and compare one row with the orders table by hand.

**Expected follow-up answer:** Start from customers with a LEFT JOIN and move the status test into the ON clause; in WHERE it would remove the customers without a match.

**Evaluation anchors (0–2 points each)**

- C: Filters, joins and orders correctly with a unique tie-breaker
- J: Explains why the inner join is safe and why the tie-breaker matters
- V: Checks the expected row count and one row by hand
- S: States assumptions about "recent" and confirms them with sales

**Common errors**

- Use LIMIT without ORDER BY, or order by date alone so ties make the result change between runs

### MJ01-R2 · Counting orders per customer

**Model answer:** The report uses a LEFT JOIN from customers to orders, which is right because it keeps every customer, but counts with count(*). For a customer without orders the join produces one row whose order columns are NULL, and count(*) counts that row. count(o.order_id) counts only non-NULL values, so that customer shows 0. Keep the LEFT JOIN, group by the customer's key, and check with the customer who has no orders (customer 5 in the practice dataset) and with one who has two.

**Expected follow-up answer:** In WHERE it removes the NULL rows and the customers without shipped orders disappear; put the condition in the ON clause or count conditionally.

**Evaluation anchors (0–2 points each)**

- C: Identifies count(*) on the preserved row as the cause and uses count(o.order_id)
- J: Explains why the LEFT JOIN stays and how NULL affects counting
- V: Tests with a customer with no orders and one with several
- S: Explains the bug to support without blaming the report's author

**Common errors**

- Switch to an inner join, which hides the customer instead of showing 0

### MJ01-R3 · Cancelling one order safely

**Model answer:** First run SELECT order_id, status FROM orders WHERE order_id = ? AND status = 'pending' with the order's ID as a parameter and confirm exactly one row. Then BEGIN, run UPDATE orders SET status = 'cancelled' WHERE order_id = ? AND status = 'pending', check that exactly one row changed and COMMIT; otherwise ROLLBACK. Keeping status = 'pending' in the WHERE makes a second attempt change nothing, and the CHECK on status rejects a mistyped value. Updating the status keeps the order's history; deleting the row would lose it and, with foreign keys enforced, would fail anyway while order_items reference it.

**Expected follow-up answer:** Roll back and investigate: the order is no longer pending or the ID is wrong; never retry with a broader WHERE.

**Evaluation anchors (0–2 points each)**

- C: Uses a guarded UPDATE in a transaction with a parameter
- J: Explains why the status guard and the transaction make the change safe to repeat
- V: Previews with SELECT and checks the changed-row count before COMMIT
- S: Stops and asks when the result is unexpected and works only on the copy

**Common errors**

- Run the UPDATE without a WHERE clause or delete the order instead of changing its status

## Human evaluation

Human assessment only. For each round, score C technical correctness, J justification and trade-offs, V verification and evidence, and S safety and communication with 0 (absent or wrong), 1 (partly correct, with a material gap) or 2 (complete and supported), using the round's anchors. Each round scores 0–8 and the session 0–24: 21–24 satisfactory, 15–20 revise, 0–14 insufficient. A critically unsafe proposal, such as an untested or unguarded write on production data, restoring over production and losing data, exposing personal data or a secret, granting ownership or superuser rights, or presenting evidence that was not gathered, makes the session insufficient whatever the score; record the reason and the safe alternative and keep the raw score. Opening, closing and follow-ups add no points. This is practice, not an automatic grader, a certification or a hiring promise.

### Score sheet

| Round | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MJ01-R1 |  |  |  |  | /8 |
| MJ01-R2 |  |  |  |  | /8 |
| MJ01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Feedback

In the closing minutes, record one strength and one gap, each with the round and anchor as evidence; one concrete improvement linked to a curriculum reference above; the C/J/V/S scores, the total and any veto with its safe alternative; and a date to repeat the mock with the same rubric to check progress.

## Navigation

[Guide](../../../README.md) · [Previous: Technical interview questions](../../../interviews/questions/README.md) · [Next: Mid-level mock interview](../../../interviews/mocks/mid/README.md)
