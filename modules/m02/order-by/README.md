# Sorting with ORDER BY

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Sort by one or more columns and explain NULL ordering and deterministic results

## Prerequisites

[SELECT and column lists](../select-columns/README.md).

## Concepts

ORDER BY is the only way to guarantee the order of a result. It sorts ascending by default; DESC reverses a key. Several keys sort by the first, then break ties with the next. A result is deterministic only when the keys identify each row uniquely; otherwise tied rows may come back in any order.

NULL placement differs: SQLite puts NULL first in ascending order, while PostgreSQL puts it last. NULLS FIRST and NULLS LAST make the placement explicit and work in both engines. This lesson reuses the temporary supplier_contacts table.

## Examples

Sort by price with a tie-breaker, then by two keys:

```sql
SELECT sku, unit_price_cents FROM products ORDER BY unit_price_cents DESC, sku LIMIT 3;
SELECT category_id, sku FROM products WHERE active = 1 ORDER BY category_id, unit_price_cents DESC LIMIT 4;
```

Create the temporary table and sort NULLs:

```sql
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

```sql
SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone, supplier_id;
SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone NULLS LAST, supplier_id;
```

## Expected results

The first query returns TOL-001 (3490), OFF-003 (2490) and CAB-003 (2190). The second returns CAB-003, CAB-002 and CAB-001 of category 1, then TOL-001 of category 2. Sorting by phone returns suppliers 2, 3, 1 in SQLite and 1, 2, 3 in PostgreSQL; with NULLS LAST both engines return 1, 2, 3.

## Common errors

Relying on insertion order without ORDER BY. Sorting by a non-unique key and expecting a stable order. Forgetting that DESC applies only to the key right before it.

## Safety

Sorting only reads data. Large sorts use memory and time; the performance module shows how indexes help.

## Guided activity

List orders by status and, within each status, from the newest date to the oldest, with order_id as the last tie-breaker. Explain why the tie-breaker is needed.

## Summary

ORDER BY defines the order; add tie-breakers for deterministic results and state NULL placement explicitly when it matters.

## Navigation

[Guide](../../../README.md) · [Previous: IN, BETWEEN and LIKE](../in-between-like/README.md) · [Next: LIMIT and OFFSET](../limit-offset/README.md)
