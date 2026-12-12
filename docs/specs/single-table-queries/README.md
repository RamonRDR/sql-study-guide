# Sprint 04 · Single-Table Queries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: ten M02 lessons (30 Markdown documents) on column lists and aliases, WHERE filters, NULL filters, IN, BETWEEN and LIKE, ORDER BY, LIMIT and OFFSET, DISTINCT, CASE, text functions and date functions. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 288 reserved paths are preserved. The NULL and ordering lessons create a small temporary table, supplier_contacts, because the dataset declares every column NOT NULL. Engine-specific statements are labelled. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m02_smoke.py` runs every SQL statement published in M02 through the shared case runner, each on a fresh copy of the dataset, and compares exact values per engine: 46 cases, 43 on SQLite and 42 on PostgreSQL. Documented differences are asserted, not hidden: LIKE case sensitivity, default NULL ordering and date arithmetic and formatting. SQLite runs on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against the pinned 16.x container and the preinstalled server. A test checks that every statement appears verbatim in all three locales. Client display formatting and functions not listed in the lessons remain unverified.

## Acceptance criteria

- [ ] AC-04.01 · Sprint 03 closure recorded
- [ ] AC-04.02 · Trilingual specification and evidence scope
- [ ] AC-04.03 · Exactly ten M02 lessons, 30 localized files
- [ ] AC-04.04 · Controlled structure, objectives and navigation validated
- [ ] AC-04.05 · 122 IDs, paths and dependencies preserved; 96 entries planned
- [ ] AC-04.06 · Filtering, NULL handling, patterns and ordering verified on both engines
- [ ] AC-04.07 · Dialect differences in LIKE, NULL ordering and date functions made explicit
- [ ] AC-04.08 · Every published statement verified and present in all locales
- [ ] AC-04.09 · Three runners and PostgreSQL job pass with actual logs
- [ ] AC-04.10 · Codex Review on exact HEAD and independent audit
- [ ] AC-04.11 · Authorized squash and post-merge closure
