# Sprint 06 · Joins & Set Operations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: nine M04 lessons (27 Markdown documents) on why joins exist, INNER JOIN, LEFT JOIN, RIGHT and FULL OUTER JOIN, self joins, CROSS JOIN, semi-joins and anti-joins, UNION, INTERSECT and EXCEPT, and joins with aggregation. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 240 reserved paths are preserved. The self join and FULL OUTER JOIN lessons create small temporary tables, locations, shelf_count and system_count, because the dataset has no hierarchy and no second count; each setup drops its table first so it can run again. Engine-specific results and errors are labelled. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m04_smoke.py` runs every SQL statement published in M04 through the shared case runner, each on a fresh copy of the dataset, and compares exact values or error messages per engine: 39 cases, all on both SQLite and PostgreSQL. Documented differences are asserted, not hidden: the ambiguous column messages, INTERSECT ALL, which only PostgreSQL accepts, and RIGHT and FULL OUTER JOIN, which SQLite supports from 3.39.0; on an older SQLite the smoke expects the documented error instead. SQLite runs on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against the pinned 16.x container and the preinstalled server. A test checks that every statement appears verbatim in all three locales; the lesson SQL blocks are generated from the same case list. Client display formatting and query plans remain unverified.

## Acceptance criteria

- [x] AC-06.01 · Sprint 05 closure recorded
- [x] AC-06.02 · Trilingual specification and evidence scope
- [x] AC-06.03 · Exactly nine M04 lessons, 27 localized files
- [x] AC-06.04 · Controlled structure, objectives and navigation validated
- [x] AC-06.05 · 122 IDs, paths and dependencies preserved; 80 entries planned
- [x] AC-06.06 · Inner, outer, self, cross, semi and anti joins and set operations verified on both engines
- [x] AC-06.07 · Dialect differences in outer join support, INTERSECT ALL and error messages made explicit
- [x] AC-06.08 · Every published statement verified and present in all locales
- [x] AC-06.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-06.10 · Codex Review on exact HEAD and independent audit
- [x] AC-06.11 · Authorized squash and post-merge closure

Sprint 06 closed, 11/11 accepted. 2026-12-13 · main `ca1d3ac728ce85738b603cc7df89b55e891c447b` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7677447308) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49143911401).
