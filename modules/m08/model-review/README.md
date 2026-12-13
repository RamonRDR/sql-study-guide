# Reviewing a data model

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review a schema for integrity, naming and evolution risks

## Prerequisites

[Denormalization trade-offs](../denormalization/README.md).

## Concepts

A model review checks a schema before it reaches real data, when changes are cheap. Review integrity: primary keys, foreign keys, NOT NULL on required facts and CHECK constraints for domains such as status. Review naming: one style for tables and columns, singular or plural used consistently, and no names that need quoting. Review evolution: how new requirements will fit, which changes would need a migration, and which dependencies the schema leaves to the application.

Catalog queries make parts of the review repeatable. They differ by engine: SQLite exposes pragma functions such as pragma_table_info, and PostgreSQL exposes information_schema views. Mixed-case names show why naming rules matter. PostgreSQL folds unquoted identifiers to lower case, so a column written OrderRef is stored as orderref, while SQLite keeps the spelling.

## Examples

A draft table with several problems accepts almost anything:

```sql
DROP TABLE IF EXISTS draft_shipments;
CREATE TEMP TABLE draft_shipments (shipment_id INTEGER PRIMARY KEY, OrderRef TEXT, shipped TEXT, status TEXT);
INSERT INTO draft_shipments (shipment_id, OrderRef, shipped, status) VALUES (1, NULL, 'yesterday', 'sent?');
SELECT shipment_id, OrderRef, shipped, status FROM draft_shipments ORDER BY shipment_id;
```

SQLite only, list the nullable columns that are not part of the key:

```sql
SELECT name FROM pragma_table_info('draft_shipments', 'temp') WHERE "notnull" = 0 AND pk = 0 ORDER BY cid;
```

PostgreSQL only, the same list:

```sql
SELECT column_name FROM information_schema.columns WHERE table_name = 'draft_shipments' AND is_nullable = 'YES' ORDER BY ordinal_position;
```

## Expected results

The draft accepts a shipment with no order reference, a shipped value of yesterday and a status of sent?. SQLite lists OrderRef, shipped and status as nullable; PostgreSQL lists the same columns as orderref, shipped and status, because the unquoted name was folded to lower case.

## Common errors

Reviewing only table names and not constraints. Accepting free text where a CHECK or a reference table belongs. Mixing naming styles. Leaving reviews until data already depends on the design.

## Safety

Review on drafts in temporary tables or disposable databases, and turn the findings into migrations before the schema is shared.

## Guided activity

Review draft_shipments and write a corrected version: a required reference to a temporary orders table, a DATE for shipped, a CHECK for status and consistent lower-case names. Run the nullable-column query again and explain each remaining result.

## Summary

A model review checks integrity, naming and evolution before data arrives; catalog queries make it repeatable, and they differ by engine.

## Navigation

[Guide](../../../README.md) · [Previous: Denormalization trade-offs](../denormalization/README.md)
