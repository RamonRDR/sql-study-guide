# Sprint 03 · Relational Model & Data Types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: eight M01 lessons (24 Markdown documents) on the relational model, keys, relationships, data types, SQLite affinity and STRICT tables, PostgreSQL types, NULL and identifiers. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 318 reserved paths are preserved. English is canonical; PT-BR and ES share objectives, sequence and examples. Engine-specific statements are labelled in the lesson. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m01_smoke.py` runs every SQL statement published in M01, through the shared case runner `scripts/sql_cases.py`, each on a fresh copy of the dataset. It compares exact values and, for statements that must fail, the error message: duplicate primary key, orphan foreign key, SQLite STRICT and PostgreSQL type rejection, and quoted identifiers. SQLite runs in memory on Ubuntu, Windows and macOS; PostgreSQL runs on Ubuntu against the pinned 16.x container and the preinstalled server, inside savepoints or aborted transactions in the session's temporary schema. A test checks that every statement appears verbatim in all three locales. STRICT tables require SQLite 3.37 or newer, above the guide's 3.35 minimum; the lesson says so. Client display formatting, psql meta-commands and SQLite versions below the runners' remain unverified.

## Acceptance criteria

- [x] AC-03.01 · Sprint 02 closure and Actions settings confirmation recorded
- [x] AC-03.02 · Trilingual specification and evidence scope
- [x] AC-03.03 · Exactly eight M01 lessons, 24 localized files
- [x] AC-03.04 · Controlled structure, objectives and navigation validated
- [x] AC-03.05 · 122 IDs, paths and dependencies preserved; 106 entries planned
- [x] AC-03.06 · Keys and referential integrity demonstrated with expected failures
- [x] AC-03.07 · Type differences between SQLite and PostgreSQL made explicit
- [x] AC-03.08 · NULL and three-valued logic examples verified on both engines
- [x] AC-03.09 · Every published statement verified and present in all locales
- [x] AC-03.10 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-03.11 · Codex Review on exact HEAD and independent audit
- [x] AC-03.12 · Authorized squash and post-merge closure

Sprint 03 closed, 12/12 accepted. 2026-12-12 · main `9046da590d974b096e08003ec998842742449cfe` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643516019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48925752483).
