# Sprint 15 · Quizzes & Exercises

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the four M13 practice entries, 160 quizzes (64 Junior, 64 Mid-level, 32 Senior) and 30 SQL exercises (12, 12, 6), stored in curriculum/assessment-catalog.json with its schema 1.0.0 in schemas/assessment-catalog.schema.json, following the assessment catalog pattern of the other Learning Hub guides. Each record has a stable ID (QJ01–QS32, EJ01–ES06), format, difficulty, recommended seniority, localized title, prompt or task, explanation and the published lessons or projects it draws on. Quizzes are single choice (options A–D), true or false, or short text with accepted values and an exact or case-insensitive rule; 42 carry a query check whose result is fixed in the catalog. Exercises give the expected columns, whether row order matters, a reference solution per engine and the exact expected rows. The 12 pages under quizzes/ and exercises/ are generated from the catalog and must match it byte for byte. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, paths, dependencies and the Extended inventory are preserved; technical questions and mocks stay planned. The Sprint 14 closure is recorded here. No release or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`python -m scripts.assessment_catalog` validates the catalog against its schema and the manifest (ID sequence, seniority budget, entry, published sources, answer and option rules, every quiz format at each level, a text check equal to its first accepted answer, one statement per solution, row width) and checks that every generated page is current. `scripts/m13_smoke.py` runs the 42 quiz checks and the 30 exercise reference solutions through the shared case runner on a fresh copy of the dataset, on SQLite and PostgreSQL; three exercises use a different solution per engine. Unordered exercises are compared through an outer ORDER BY over every column. Choice, true-or-false and text answers without a check are reviewed by hand. Results are evidence for the stated engine versions, not a compatibility certification; scores are self-assessment, not a certification.

## Acceptance criteria

- [x] AC-15.01 · Sprint 14 closure recorded
- [x] AC-15.02 · Trilingual specification and evidence scope
- [x] AC-15.03 · Catalog and schema 1.0.0 with 160 quizzes and 30 exercises
- [x] AC-15.04 · Stable IDs, formats, difficulty and recommended seniority for every record
- [x] AC-15.05 · 122 IDs, paths and dependencies preserved; 4 entries planned
- [x] AC-15.06 · Quiz checks and exercise solutions verified on both engines with exact results
- [x] AC-15.07 · Answer keys explain every answer; text rules are explicit
- [x] AC-15.08 · 12 generated pages match the catalog in all locales
- [x] AC-15.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-15.10 · Codex Review on exact HEAD and independent audit
- [x] AC-15.11 · Authorized squash and post-merge closure

Sprint 15 closed, 11/11 accepted. 2026-12-15 · main `560bb6bf46ac1c56fda0823edfaa98680c955bfe` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7735055364) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49539881355).
