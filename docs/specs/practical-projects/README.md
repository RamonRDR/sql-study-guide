# Sprint 13 · Practical Projects

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the eight M11 practical projects (24 Markdown documents under projects/): inventory catalog database, sales and stock reports, data cleanup and validation, order processing with transactions, analytics with window functions, schema migration and refactoring, query performance tuning, and a secure data access layer. Each project has a scenario, tasks, expected results, validation, a reference solution and a weighted rubric, as the foundation specification requires. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, seniorities (3 Junior, 3 Mid-level, 2 Senior), the Extended inventory and the remaining 60 reserved paths are preserved. Projects create only their own tables, dropped first, and use fictional data with reserved example domains. The Sprint 12 closure is recorded here. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m11_smoke.py` runs every statement, script and Python file published in the projects. Validation queries run through the shared case runner after the reference solution, each on a fresh copy of the dataset: 37 cases on both engines, including the constraint guards, the reconciliation of three revenue totals, the cleanup with its rejects, the lossless migration and its rollback, and before-and-after results of the tuned queries. Two reset checks prove that the dataset can be reloaded after the cleanup steps that the projects publish. Five plan checks assert stable fragments, never costs or timings. The order transactions run as a session on a throwaway SQLite file and in one rolled-back psql session, checking the RETURNING row, the failed CHECK, the rollback and the final stock. The Python data access layer runs from a temporary folder with exact output. The PostgreSQL roles session is required on the pinned PostgreSQL 16 container and reported as SKIP where the current role cannot create roles. A test checks the project template and every statement, file and expected output in all three locales. Learner solutions are graded by the published validation queries and rubrics, not by CI.

## Acceptance criteria

- [x] AC-13.01 · Sprint 12 closure recorded
- [x] AC-13.02 · Trilingual specification and evidence scope
- [x] AC-13.03 · Exactly eight M11 projects, 24 localized files
- [x] AC-13.04 · Scenario, tasks, expected results, validation, reference solution and rubric in every project
- [x] AC-13.05 · 122 IDs, paths, dependencies and seniorities preserved; 20 entries planned
- [x] AC-13.06 · Reference solutions and validation queries verified on both engines
- [x] AC-13.07 · Transactions, plans, Python layer and roles verified, with explicit SKIP rules
- [x] AC-13.08 · Every published statement and file present in all locales
- [x] AC-13.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-13.10 · Codex Review on exact HEAD and independent audit
- [x] AC-13.11 · Authorized squash and post-merge closure

Sprint 13 closed, 11/11 accepted. 2026-12-15 · main `0dffddb83579a6ba0b04f922dedf7d47773fee31` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723121576) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49460809656).
