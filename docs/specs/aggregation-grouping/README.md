# Sprint 05 · Aggregation & Grouping

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: seven M03 lessons (21 Markdown documents) on aggregate functions, GROUP BY, HAVING, the COUNT forms, conditional aggregation with CASE and FILTER, grouping pitfalls and single-table summary reports. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 267 reserved paths are preserved. The aggregate and COUNT lessons create small temporary tables, stock_counts and supplier_contacts, because the dataset declares every column NOT NULL. Engine-specific results and errors are labelled. Joins stay in M04. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m03_smoke.py` runs every SQL statement published in M03 through the shared case runner, each on a fresh copy of the dataset, and compares exact values or error messages per engine: 32 cases, all on both SQLite and PostgreSQL. Documented differences are asserted, not hidden: the type and display of AVG and ROUND, SQLite bare columns that PostgreSQL rejects, aliases in HAVING that PostgreSQL rejects, and the error messages for an aggregate in WHERE. SQLite runs on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against the pinned 16.x container and the preinstalled server. A test checks that every statement appears verbatim in all three locales. Client display formatting and aggregates not listed in the lessons remain unverified.

## Acceptance criteria

- [x] AC-05.01 · Sprint 04 closure recorded
- [x] AC-05.02 · Trilingual specification and evidence scope
- [x] AC-05.03 · Exactly seven M03 lessons, 21 localized files
- [x] AC-05.04 · Controlled structure, objectives and navigation validated
- [x] AC-05.05 · 122 IDs, paths and dependencies preserved; 89 entries planned
- [x] AC-05.06 · Aggregates, NULL handling, GROUP BY, HAVING and COUNT forms verified on both engines
- [x] AC-05.07 · Dialect differences in AVG types, bare columns and aliases in HAVING made explicit
- [x] AC-05.08 · Every published statement verified and present in all locales
- [x] AC-05.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-05.10 · Codex Review on exact HEAD and independent audit
- [x] AC-05.11 · Authorized squash and post-merge closure

Sprint 05 closed, 11/11 accepted. 2026-12-12 · main `27f802b53ee5ed5be210033eb7c4340c8db34d4a` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644302114) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48930209471).
