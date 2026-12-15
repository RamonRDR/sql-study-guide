# How a query is executed

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe parsing, planning and execution at a high level

## Prerequisites

[Common table expressions](../../m05/common-table-expressions/README.md).

## Concepts

A SQL statement goes through four broad stages. Parsing checks the text against the grammar and builds a tree. Binding, also called analysis, resolves every name: tables, columns, functions and aliases. Planning chooses how to get the rows, such as which table to read first and whether to use an index. Execution then runs that plan and produces rows. An error tells you which stage failed: a misspelled keyword fails at parsing, an unknown column fails at binding, and a division by zero can only fail at execution, because it depends on the data.

SQL is declarative: you describe the result and the planner decides the steps. Clauses are evaluated in a logical order that differs from the order you write them: FROM and joins, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, then LIMIT. That is why a column alias defined in SELECT is visible in ORDER BY but, by the standard, not in WHERE. SQLite is lenient and resolves the alias in WHERE as well; PostgreSQL follows the standard and rejects it.

Engines also differ at execution time. PostgreSQL raises an error for an integer division by zero; SQLite returns NULL. Knowing the stages helps you read error messages and explains why the same query can be fast or slow depending on the plan that the planner chooses.

## Examples

Two statements that fail before any row is read, the first at parsing and the second at binding:

```sql
SELEC sku FROM products;
SELECT nme FROM products;
```

An alias used in WHERE, which only SQLite accepts:

```sql
SELECT sku, unit_price_cents / 100 AS price_units FROM products WHERE price_units >= 20 ORDER BY sku;
```

The same alias in ORDER BY, which both engines accept:

```sql
SELECT sku, unit_price_cents / 100 AS price_units FROM products ORDER BY price_units DESC, sku LIMIT 3;
```

A failure that depends on the data, because CAB-001 is active and 1 - active is 0:

```sql
SELECT sku, unit_price_cents / (1 - active) AS per_inactive FROM products WHERE sku = 'CAB-001';
```

## Expected results

The first statement fails with a syntax error near SELEC on both engines. The second fails with no such column: nme on SQLite and column "nme" does not exist on PostgreSQL. The alias in WHERE returns CAB-003 21, OFF-003 24 and TOL-001 34 on SQLite and fails on PostgreSQL with column "price_units" does not exist. The alias in ORDER BY returns TOL-001 34, OFF-003 24 and CAB-003 21 on both. The division returns CAB-001 with NULL on SQLite and fails with division by zero on PostgreSQL.

## Common errors

Expecting clauses to run in the order they are written. Relying on aliases in WHERE, which breaks when the query moves to PostgreSQL. Treating a NULL from a division by zero in SQLite as a real value. Blaming the database for slowness before reading the plan it chose.

## Safety

The examples only read the dataset; the failing statements change nothing.

## Guided activity

Write one statement that fails at parsing, one that fails at binding and one that fails only for some rows. For each, predict the stage before you run it, and compare the message on SQLite and, if you have it, on PostgreSQL.

## Summary

A statement is parsed, bound, planned and executed; the logical clause order explains alias rules, and each error message points to the stage that failed.

## Navigation

[Guide](../../../README.md) · [Next: Reading execution plans](../execution-plans/README.md)
