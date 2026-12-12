# Recursive CTEs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Traverse hierarchies such as category trees with recursive CTEs

## Prerequisites

[Common table expressions](../common-table-expressions/README.md) and [Self joins](../../m04/self-join/README.md).

## Concepts

A recursive CTE, declared with WITH RECURSIVE, has two parts joined by UNION ALL. The anchor member produces the starting rows; the recursive member refers to the CTE itself and produces the next rows from the previous ones. The engine repeats the recursive member until it adds no new rows.

This walks hierarchies of any depth, which self joins can only do one level at a time. The recursive member needs a condition that eventually stops it, such as a maximum value or the end of the hierarchy; otherwise the query runs forever. Carrying a depth or a path column documents how each row was reached. This lesson reuses the temporary locations table of the self joins lesson.

## Examples

A sequence of numbers, then create the temporary table:

```sql
WITH RECURSIVE numbers (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 5) SELECT n FROM numbers;
```

```sql
DROP TABLE IF EXISTS locations;
CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL, parent_id INTEGER REFERENCES locations (location_id));
INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL), (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3);
```

The whole hierarchy with depths, and the path from one aisle up to the root:

```sql
WITH RECURSIVE tree (location_id, name, depth) AS (SELECT location_id, name, 0 FROM locations WHERE parent_id IS NULL UNION ALL SELECT l.location_id, l.name, t.depth + 1 FROM locations AS l JOIN tree AS t ON l.parent_id = t.location_id) SELECT name, depth FROM tree ORDER BY depth, name;
WITH RECURSIVE path (location_id, parent_id, trail) AS (SELECT location_id, parent_id, name FROM locations WHERE location_id = 5 UNION ALL SELECT l.location_id, l.parent_id, l.name || ' > ' || p.trail FROM locations AS l JOIN path AS p ON l.location_id = p.parent_id) SELECT trail FROM path WHERE parent_id IS NULL;
```

## Expected results

The sequence returns 1 to 5. The tree returns Main site at depth 0, North Hub and South Hub at depth 1, and Aisle N1, Aisle N2 and Aisle S1 at depth 2. The path query returns Main site > North Hub > Aisle N2.

## Common errors

Omitting the stop condition and creating an endless loop. Using UNION instead of UNION ALL without knowing it changes how duplicates stop the recursion. Joining in the wrong direction and walking down instead of up.

## Safety

A recursive CTE without a stop condition can consume memory and time until the engine or a timeout stops it. On cyclic data, carry a visited path and stop when a row repeats.

## Guided activity

List every location under North Hub with its depth relative to North Hub. Then generate the dates from 2026-01-01 to 2026-01-07 with a recursive CTE, once with the SQLite date function and once with PostgreSQL date arithmetic.

## Summary

WITH RECURSIVE combines an anchor and a recursive member with UNION ALL to walk hierarchies of any depth; always include a stop condition.

## Navigation

[Guide](../../../README.md) · [Previous: Common table expressions](../common-table-expressions/README.md) · [Next: Window function basics](../window-basics/README.md)
