# Sprint 11 · Performance & Indexes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: eight M09 lessons (24 Markdown documents) on how a query is executed, reading execution plans, B-tree indexes, composite and covering indexes, index-friendly predicates, N+1 queries and batching, keyset pagination, and statistics and maintenance. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 108 reserved paths are preserved. The lessons build a temporary event_lab table of 20000 generated rows, dropped first, and create indexes only on it; the dataset is only read. Engine-specific plans and statistics are labelled. The Sprint 10 closure is recorded here. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m09_smoke.py` runs every SQL statement published in M09. Query results go through the shared case runner, each on a fresh copy of the dataset, with exact values or error messages per engine: 28 cases, 25 on SQLite and 27 on PostgreSQL. Plan checks run EXPLAIN QUERY PLAN on SQLite and EXPLAIN (COSTS OFF) on PostgreSQL and assert only stable fragments, such as SCAN or SEARCH, Seq Scan, an index name or an index condition, never costs or timings: 18 checks, 17 on SQLite and 16 on PostgreSQL. Documented engine differences are asserted: aliases in WHERE, integer division by zero, the plan for a value that matches 90% of the rows after ANALYZE, and each engine's statistics catalog. Plan choices that differ by version, such as PostgreSQL 18 skip scans or index-only scans, are described but not asserted. A test also runs the SQLite cases in order in one connection. VACUUM is explained but not executed, because it cannot run inside a transaction. Lesson SQL blocks are generated from the same definitions, and a test checks every statement in all three locales. Costs, timings and plans on other data sizes remain unverified.

## Acceptance criteria

- [x] AC-11.01 · Sprint 10 closure recorded
- [x] AC-11.02 · Trilingual specification and evidence scope
- [x] AC-11.03 · Exactly eight M09 lessons, 24 localized files
- [x] AC-11.04 · Controlled structure, objectives and navigation validated
- [x] AC-11.05 · 122 IDs, paths and dependencies preserved; 36 entries planned
- [x] AC-11.06 · Query results and stable plan fragments verified on both engines with a temporary lab table
- [x] AC-11.07 · Engine differences in alias resolution, division by zero, plan choice and statistics made explicit
- [x] AC-11.08 · Every published statement verified and present in all locales
- [x] AC-11.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-11.10 · Codex Review on exact HEAD and independent audit
- [x] AC-11.11 · Authorized squash and post-merge closure

Sprint 11 closed, 11/11 accepted. 2026-12-15 · main `05cc49e1489f3a7fb66c6eeac0744463eb55a6a3` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719933825) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49438178902).
