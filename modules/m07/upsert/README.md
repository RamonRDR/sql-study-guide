# UPSERT with ON CONFLICT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Insert or update rows with ON CONFLICT

## Prerequisites

[INSERT](../insert/README.md) and [UNIQUE and CHECK constraints](../../m06/unique-and-check/README.md).

## Concepts

An upsert inserts a row, or updates the existing row when the insert would break a unique constraint. Both engines write it as INSERT ... ON CONFLICT (target) DO UPDATE SET ...; SQLite supports it since 3.24. The target names the unique columns that decide the conflict. In the SET clause, the existing row uses the table name and the proposed row uses the special name excluded. DO NOTHING keeps the existing row, and a WHERE after DO UPDATE updates only when a condition holds.

Engines differ when one statement proposes the same key twice. PostgreSQL rejects it, because a row cannot be affected twice by one command; SQLite processes the rows one after the other and updates the same row twice. This lesson uses a temporary stock_levels table, recreated before each example.

## Examples

Create the table; rerun this block before each example:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15);
```

A new key is inserted:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (3, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

An existing key adds to the stock:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

DO NOTHING keeps the existing row:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (2, 99) ON CONFLICT (product_id) DO NOTHING;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Update only when the new value is larger:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 30), (2, 25) ON CONFLICT (product_id) DO UPDATE SET on_hand = excluded.on_hand WHERE excluded.on_hand > stock_levels.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

A plain INSERT on an existing key:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5);
```

The same key twice in one statement, then, in SQLite, the result:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5), (1, 5) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
```

```sql
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

## Expected results

The new key adds product 3 with 10. The existing key turns 40 into 50. DO NOTHING leaves 40 and 15. The conditional update keeps product 1 at 40, because 30 is smaller, and raises product 2 to 25. The plain INSERT fails with UNIQUE constraint failed: stock_levels.product_id or duplicate key value violates unique constraint. With the key twice, PostgreSQL reports ON CONFLICT DO UPDATE command cannot affect row a second time, while SQLite applies both rows and product 1 reaches 50.

## Common errors

Writing ON CONFLICT on columns that have no unique constraint. Confusing the existing row with excluded. Using an upsert where a duplicate should be an error. Sending the same key twice in one PostgreSQL statement.

## Safety

An upsert can overwrite data silently. Use it only when replacing or merging is the intended rule, and test it on a temporary table first, as here.

## Guided activity

Write an upsert that records a price change in a temporary table price_list keyed by sku, keeping the lower of the existing and the proposed price. Try a new sku, a higher price and a lower price.

## Summary

INSERT ... ON CONFLICT inserts or updates in one statement; excluded is the proposed row, and both engines support it with small differences.

## Navigation

[Guide](../../../README.md) · [Previous: DELETE](../delete/README.md) · [Next: RETURNING](../returning/README.md)
