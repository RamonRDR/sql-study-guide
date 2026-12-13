# BCNF and when to stop

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain BCNF and the practical limits of normalization

## Prerequisites

[Second and third normal forms](../second-third-normal-forms/README.md).

## Concepts

Boyce-Codd normal form (BCNF) is a stricter 3NF: for every functional dependency A → B, A must be a key of the table. A table can be in 3NF and still violate BCNF when a non-key column determines part of a key. In a shift plan keyed by warehouse and shift, if each supervisor works in exactly one warehouse, then supervisor → warehouse, yet supervisor is not a key. Nothing stops a row that sends a supervisor to a second warehouse.

The BCNF decomposition replaces the shift plan with two tables: supervisors, keyed by supervisor, stores each supervisor's warehouse once, and shift_assignments stores which supervisor covers which shift. Because the warehouse now comes from the supervisor, a second warehouse for Rita cannot even be written, and joining the two tables rebuilds the original rows. The price is a lost dependency: the old key (warehouse, shift) → supervisor is no longer enforced by any single table, so two supervisors can cover the same shift in the same warehouse unless a check across tables prevents it. Higher normal forms, such as 4NF and 5NF, handle multivalued and join dependencies and are rare in practice.

Know when to stop. Normalize until each fact is stored once and the rules the business cares about are enforced by keys. Stop when further splitting adds joins without removing a real anomaly, and record the dependencies you chose not to enforce.

## Examples

The shift plan, and the dependency check:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1;
```

A row that breaks the rule is accepted:

```sql
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-S', 'evening', 'Rita');
SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1;
```

Rebuild the shift plan, replace it with the decomposed tables and join them back:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
DROP TABLE IF EXISTS shift_assignments;
DROP TABLE IF EXISTS supervisors;
CREATE TEMP TABLE supervisors (supervisor TEXT PRIMARY KEY, warehouse_code TEXT NOT NULL);
INSERT INTO supervisors (supervisor, warehouse_code) SELECT DISTINCT supervisor, warehouse_code FROM shift_plan;
CREATE TEMP TABLE shift_assignments (shift TEXT NOT NULL, supervisor TEXT NOT NULL REFERENCES supervisors (supervisor), PRIMARY KEY (shift, supervisor));
INSERT INTO shift_assignments (shift, supervisor) SELECT DISTINCT shift, supervisor FROM shift_plan;
DROP TABLE shift_plan;
SELECT s.warehouse_code, a.shift, a.supervisor FROM shift_assignments AS a JOIN supervisors AS s ON s.supervisor = a.supervisor ORDER BY s.warehouse_code, a.shift;
```

Try to send Rita to a second warehouse:

```sql
INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Rita', 'WH-S');
```

The dependency the decomposition lost:

```sql
INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Lena', 'WH-N');
INSERT INTO shift_assignments (shift, supervisor) VALUES ('morning', 'Lena');
SELECT s.warehouse_code, a.shift, COUNT(*) AS supervisors FROM shift_assignments AS a JOIN supervisors AS s ON s.supervisor = a.supervisor GROUP BY s.warehouse_code, a.shift HAVING COUNT(*) > 1;
```

## Expected results

The check returns no rows while each supervisor works in one warehouse. After the new row, Rita appears in 2 warehouses and nothing rejected it. After the decomposition, the join returns the 3 original rows (WH-N evening Rita, WH-N morning Rita, WH-S morning Omar). Sending Rita to WH-S fails with UNIQUE constraint failed: supervisors.supervisor or duplicate key value violates unique constraint. The last check returns WH-N, morning, 2: Lena and Rita now cover the same shift, which the original key prevented.

## Common errors

Assuming 3NF always means no anomalies. Decomposing until simple questions need many joins. Applying higher normal forms without a real multivalued dependency. Not writing down the dependencies that the schema leaves unenforced.

## Safety

All tables in this lesson are temporary.

## Guided activity

A table of course sessions is keyed by room and time slot, and each instructor teaches in only one room. Name the dependency that breaks BCNF, decompose the table, and explain which question now needs a join.

## Summary

BCNF requires every determinant to be a key; normalize until each fact is stored once and stop when splitting no longer removes real anomalies.

## Navigation

[Guide](../../../README.md) · [Previous: Second and third normal forms](../second-third-normal-forms/README.md) · [Next: Denormalization trade-offs](../denormalization/README.md)
