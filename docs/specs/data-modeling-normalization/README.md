# Sprint 10 · Data Modeling & Normalization

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: eight M08 lessons (24 Markdown documents) on turning requirements into entities, ER diagrams with cardinality and optionality, many-to-many relationships, first normal form, second and third normal forms, BCNF and when to stop, denormalization trade-offs and reviewing a data model. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 132 reserved paths are preserved. Every model a lesson builds is a set of temporary tables dropped first, and the dataset is only read. ER diagrams are plain-text blocks. Engine-specific catalog queries are labelled. The Sprint 09 closure is recorded here. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m08_smoke.py` runs every SQL statement published in M08 through the shared case runner, each on a fresh copy of the dataset, and compares exact values or error messages per engine: 34 cases, 33 on SQLite and 33 on PostgreSQL. The cases check cardinality claims against the data, enforce one-to-one and many-to-many rules with keys, show a 1NF list column returning a false match, detect partial, transitive and BCNF dependency violations with GROUP BY and COUNT(DISTINCT), prove a lossless decomposition, and reconcile a denormalized summary after drift. The documented engine difference is the catalog query for nullable columns, including PostgreSQL's lower-case folding of unquoted names. A test also runs the SQLite cases in order in one connection, as a learner would. Lesson SQL blocks are generated from the same case list, and a test checks every statement in all three locales; ER diagrams are illustrations and are not executed.

## Acceptance criteria

- [x] AC-10.01 · Sprint 09 closure recorded after its merge
- [x] AC-10.02 · Trilingual specification and evidence scope
- [x] AC-10.03 · Exactly eight M08 lessons, 24 localized files
- [x] AC-10.04 · Controlled structure, objectives and navigation validated
- [x] AC-10.05 · 122 IDs, paths and dependencies preserved; 44 entries planned
- [x] AC-10.06 · Modeling rules and normal-form checks verified on both engines with temporary tables
- [x] AC-10.07 · Catalog differences and identifier folding made explicit
- [x] AC-10.08 · Every published statement verified and present in all locales
- [x] AC-10.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-10.10 · Codex Review on exact HEAD and independent audit
- [x] AC-10.11 · Authorized squash and post-merge closure

Sprint 10 closed, 11/11 accepted. 2026-12-15 · main `064745fca179f835933e2260aeb4f7134084bb38` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718870287) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49429489305).
