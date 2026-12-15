# Mid-level mock interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

- Complete a 45-minute Mid-level mock interview with self-assessment
- Design analytical queries, an idempotent load and an index-backed page in a 45-minute mock

## Prerequisites

[Mid-level quizzes](../../../quizzes/mid/README.md) · [Technical interview questions](../../../interviews/questions/README.md)

## Instructions

Run the mock alone or with a person as interviewer, and keep to the agenda. Answer aloud or in writing using only the scenario and the fictional practice dataset; if you try SQL, use a disposable database, never a real one. Read only the scenario and the rounds before answering; the interviewer notes below are for the interviewer, or for you after you answer. An interviewer asks each round's question and its follow-up within the round's time, clarifies without giving the answer or changing the facts, and records evidence for each score. When the time for a round ends, move on; anything unanswered scores 0.

[Canonical catalog](../../../curriculum/mock-catalog.json) · [Technical specification](../../../docs/specs/mock-interviews/README.md)

## Scenario

You own the data layer of the fictional shop's back office. The application runs on PostgreSQL and developers test on SQLite; requests come from finance, purchasing and the product team.

Difficulty: Intermediate · Recommended seniority: Mid-level.

## Agenda

- Opening · 5 min
- MM01-R1 · Best seller per category · 10 min
- MM01-R2 · An idempotent price import · 12 min
- MM01-R3 · A slow order history page · 13 min
- Closing · 5 min

**Total: 45 min**

## Rounds

### MM01-R1 · Best seller per category (10 min)

Curriculum references: [Joins with aggregation](../../../modules/m04/joins-with-aggregation/README.md) · [Common table expressions](../../../modules/m05/common-table-expressions/README.md) · [Ranking functions](../../../modules/m05/ranking-functions/README.md) · [GROUP BY](../../../modules/m03/group-by/README.md)

**Question:** Finance wants, for each category, the product with the highest revenue from shipped orders. If two products tie, both must appear. Explain how you would build and check the query.

**Follow-up:** Categories with no shipped sales must also appear, with no product. How do you change the query?

### MM01-R2 · An idempotent price import (12 min)

Curriculum references: [UPDATE](../../../modules/m07/update/README.md) · [Transactions and ACID](../../../modules/m07/transactions/README.md) · [UNIQUE and CHECK constraints](../../../modules/m06/unique-and-check/README.md) · [Parameterized queries](../../../modules/m10/parameterized-queries/README.md)

**Question:** Purchasing sends a daily CSV of (sku, unit_price_cents). Some rows have an unknown SKU or a negative price, and the job sometimes runs twice. Explain how you would load it.

**Follow-up:** How do you show that the second run changed nothing?

### MM01-R3 · A slow order history page (13 min)

Curriculum references: [Reading execution plans](../../../modules/m09/execution-plans/README.md) · [Composite and covering indexes](../../../modules/m09/composite-indexes/README.md) · [Index-friendly predicates](../../../modules/m09/index-friendly-predicates/README.md) · [Keyset pagination](../../../modules/m09/keyset-pagination/README.md)

**Question:** The customer page lists a customer's orders for one year, newest first, 20 per page with OFFSET. The filter is written WHERE customer_id = ? AND strftime('%Y', ordered_on) = ?. Large customers wait seconds and see repeated rows while new orders arrive. Explain your diagnosis and fix.

**Follow-up:** Users insist on jumping straight to page 50. What do you answer?

## Interviewer notes

Read after answering. The model answer is one good answer, not the only one: accept technically equivalent reasoning that is justified.

### MM01-R1 · Best seller per category

**Model answer:** In a CTE, join order_items to orders, keep status = 'shipped' and compute sum(quantity * unit_price_cents) per product, using the price stored on the order line, which is the price at the time of sale, not the current products price. Join products for category_id, then apply rank() OVER (PARTITION BY category_id ORDER BY revenue DESC) in a second step and keep rank 1; rank keeps ties, and the window must not get a unique tie-breaker. Aggregate before joining anything else so rows are not multiplied, and use an outer ORDER BY category_id, product_id for a stable presentation. Check that the per-product revenues add up to the total shipped revenue and test a deliberate tie.

**Expected follow-up answer:** Start from categories and LEFT JOIN the ranked rows with the rank = 1 condition in the ON clause, so empty categories keep one row with NULLs.

**Evaluation anchors (0–2 points each)**

- C: Aggregates at the right grain, ranks with rank and filters in a later step
- J: Justifies the sale price, the tie rule and the order of steps
- V: Reconciles with the total revenue and tests a tie
- S: Confirms with finance which statuses count as revenue

**Common errors**

- Use the current products price, or row_number, which silently drops one of the tied products

### MM01-R2 · An idempotent price import

**Model answer:** Load the file into a staging table with parameterized inserts, never by building SQL from file content. Validate there: join to products on sku to find unknown SKUs, reject negative or missing prices and duplicate SKUs in the file, and write each rejected row with its reason to a report. Then, in one transaction, update products from the valid staging rows with UPDATE ... FROM (PostgreSQL, and SQLite 3.33+) or a correlated subquery, adding WHERE products.unit_price_cents <> staging price so unchanged rows are not touched. Unknown SKUs are reported, not inserted as new products. Running the job again applies the same values and changes nothing. Log the counts of loaded, updated and rejected rows; the CHECK on unit_price_cents remains the last line of defence. Prices already stored on order lines do not change.

**Expected follow-up answer:** The second run's updated-row count is 0 thanks to the <> guard, and a checksum or sorted export of (sku, unit_price_cents) is identical before and after.

**Evaluation anchors (0–2 points each)**

- C: Stages, validates and applies the valid rows in one transaction
- J: Explains idempotency and why unknown SKUs are rejected, not inserted
- V: Logs loaded, updated and rejected counts and proves a rerun is a no-op
- S: Uses parameters for file data and reports rejects to purchasing

**Common errors**

- Apply the file row by row in autocommit mode, so a failure halfway leaves some prices updated and others not

### MM01-R3 · A slow order history page

**Model answer:** Read the plan first: EXPLAIN QUERY PLAN on SQLite and EXPLAIN (ANALYZE) on a safe copy in PostgreSQL. The function on ordered_on hides the column from an index (and strftime is SQLite-only; PostgreSQL would need extract), so rewrite the year as a half-open range, ordered_on >= ? AND ordered_on < ?. Create an index on (customer_id, ordered_on, order_id): equality first, then the sort keys, so the engine seeks one customer and reads rows already in order. Replace OFFSET with keyset pagination: remember the last row's (ordered_on, order_id) and ask for WHERE (ordered_on, order_id) < (?, ?) ORDER BY ordered_on DESC, order_id DESC LIMIT 20, which reads only one page and does not repeat rows when new orders arrive. Compare plans, timings and results before and after, and weigh the extra write cost of the index.

**Expected follow-up answer:** Keyset pagination cannot jump to a page number; offer filters such as a date picker, or keep a bounded OFFSET for shallow pages and accept its cost, explaining the trade-off.

**Evaluation anchors (0–2 points each)**

- C: Rewrites the predicate, designs the composite index and uses keyset pagination
- J: Explains column order in the index and why OFFSET repeats rows
- V: Compares plans, timings and results before and after on both engines
- S: Measures on a copy and explains the page-jump trade-off to the product team

**Common errors**

- Add an index on ordered_on alone and keep the function in the WHERE clause

## Human evaluation

Human assessment only. For each round, score C technical correctness, J justification and trade-offs, V verification and evidence, and S safety and communication with 0 (absent or wrong), 1 (partly correct, with a material gap) or 2 (complete and supported), using the round's anchors. Each round scores 0–8 and the session 0–24: 21–24 satisfactory, 15–20 revise, 0–14 insufficient. A critically unsafe proposal, such as an untested or unguarded write on production data, restoring over production and losing data, exposing personal data or a secret, granting ownership or superuser rights, or presenting evidence that was not gathered, makes the session insufficient whatever the score; record the reason and the safe alternative and keep the raw score. Opening, closing and follow-ups add no points. This is practice, not an automatic grader, a certification or a hiring promise.

### Score sheet

| Round | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MM01-R1 |  |  |  |  | /8 |
| MM01-R2 |  |  |  |  | /8 |
| MM01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Feedback

In the closing minutes, record one strength and one gap, each with the round and anchor as evidence; one concrete improvement linked to a curriculum reference above; the C/J/V/S scores, the total and any veto with its safe alternative; and a date to repeat the mock with the same rubric to check progress.

## Navigation

[Guide](../../../README.md) · [Previous: Junior mock interview](../../../interviews/mocks/junior/README.md) · [Next: Senior mock interview](../../../interviews/mocks/senior/README.md)
