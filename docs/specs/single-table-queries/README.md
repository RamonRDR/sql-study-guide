# Sprint 04 · Single-Table Queries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: ten M02 lessons (30 Markdown documents) on column lists and aliases, WHERE filters, NULL filters, IN, BETWEEN and LIKE, ORDER BY, LIMIT and OFFSET, DISTINCT, CASE, text functions and date functions. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 288 reserved paths are preserved. The NULL and ordering lessons create a small temporary table, supplier_contacts, because the dataset declares every column NOT NULL. Engine-specific statements are labelled. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m02_smoke.py` runs every SQL statement published in M02 through the shared case runner, each on a fresh copy of the dataset, and compares exact values per engine: 46 cases, 42 on SQLite and 43 on PostgreSQL (corrected in Sprint 05; the original text swapped the two counts). Documented differences are asserted, not hidden: LIKE case sensitivity, default NULL ordering and date arithmetic and formatting. SQLite runs on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against the pinned 16.x container and the preinstalled server. A test checks that every statement appears verbatim in all three locales. Client display formatting and functions not listed in the lessons remain unverified.

## Acceptance criteria

- [x] AC-04.01 · Sprint 03 closure recorded
- [x] AC-04.02 · Trilingual specification and evidence scope
- [x] AC-04.03 · Exactly ten M02 lessons, 30 localized files
- [x] AC-04.04 · Controlled structure, objectives and navigation validated
- [x] AC-04.05 · 122 IDs, paths and dependencies preserved; 96 entries planned
- [x] AC-04.06 · Filtering, NULL handling, patterns and ordering verified on both engines
- [x] AC-04.07 · Dialect differences in LIKE, NULL ordering and date functions made explicit
- [x] AC-04.08 · Every published statement verified and present in all locales
- [x] AC-04.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-04.10 · Codex Review on exact HEAD and independent audit
- [x] AC-04.11 · Authorized squash and post-merge closure

Sprint 04 closed, 11/11 accepted. 2026-12-12 · main `1ee039f48b013bc989117585d2083bebee88820b` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7644032623) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48928652303).
