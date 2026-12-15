# Changelog

[English](CHANGELOG.md) · [Português](docs/localized/CHANGELOG.pt-BR.md) · [Español](docs/localized/CHANGELOG.es.md)

## Unreleased

- Proposed Sprint 01B foundation documents, repository configuration and bootstrap quality checks (SQLite and PostgreSQL smoke). No release or tag created.
- Proposed Sprint 01D planned curriculum manifest (14 modules, 122 entries, Extended inventory), schema, curriculum validator with negative fixtures, preliminary contracts and a digest-pinned PostgreSQL 16 CI smoke with an exact-major check. No lessons published.
- Proposed Sprint 02: eight M00 lessons in English, Portuguese and Spanish, the fictional inventory dataset v1.0.0 for SQLite and PostgreSQL, curriculum contract 0.2.0 and a fixed M00 smoke on both engines. No release or tag created.
- Proposed Sprint 03: eight M01 lessons on the relational model, keys, data types, SQLite affinity and STRICT tables, PostgreSQL types, NULL and identifiers, with every statement verified on both engines through a shared case runner. No release or tag created.
- Proposed Sprint 04: ten M02 lessons on single-table queries (columns and aliases, WHERE, NULL filters, IN, BETWEEN and LIKE, ORDER BY, LIMIT and OFFSET, DISTINCT, CASE, text and date functions), with 46 fixed cases on both engines. No release or tag created.
- Proposed Sprint 05: seven M03 lessons on aggregation and grouping (aggregate functions, GROUP BY, HAVING, COUNT forms, conditional aggregation with CASE and FILTER, grouping pitfalls, summary reports), with 32 fixed cases on both engines. No release or tag created.
- Proposed Sprint 06: nine M04 lessons on joins and set operations (inner, left, right and full outer, self, cross, semi and anti joins, UNION, INTERSECT and EXCEPT, joins with aggregation), with 39 fixed cases on both engines. No release or tag created.
- Proposed Sprint 07: ten M05 lessons on subqueries, CTEs and window functions (scalar, IN, EXISTS and correlated subqueries, derived tables, CTEs, recursive CTEs, window basics, ranking, running totals and frames, LAG and LEAD), with 38 fixed cases. No release or tag created.
- Proposed Sprint 08: nine M06 lessons on data definition and integrity (CREATE TABLE, NOT NULL and DEFAULT, UNIQUE and CHECK, keys and ON DELETE actions, ALTER TABLE, dropping safely, views, generated columns, schema migrations), with 55 fixed cases on temporary objects. No release or tag created.
- Proposed Sprint 09: nine M07 lessons on data modification and transactions (INSERT, UPDATE, DELETE, UPSERT, RETURNING, transactions, savepoints, isolation levels, locking and concurrency), with 41 fixed cases plus SQLite and PostgreSQL session checks. No release or tag created.
- Proposed Sprint 10: eight M08 lessons on data modeling and normalization (requirements to entities, ER diagrams, many-to-many, 1NF, 2NF and 3NF, BCNF and limits, denormalization, model review), with 34 fixed cases on temporary tables. No release or tag created.
- Proposed Sprint 11: eight M09 lessons on performance and indexes (query execution, execution plans, B-tree, composite and covering indexes, index-friendly predicates, N+1 and batching, keyset pagination, statistics and maintenance), with 28 fixed cases and 18 plan checks on a temporary lab table. No release or tag created.
- Proposed Sprint 12: eight M10 lessons on security and application integration (SQL injection, parameterized queries, Python sqlite3, psql scripting, roles and privileges, connection secrets, backup and restore, data privacy), with 13 fixed cases, 12 executed Python checks, 7 psql scripts and a rolled-back roles session. No release or tag created.
