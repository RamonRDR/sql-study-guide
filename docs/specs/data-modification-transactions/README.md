# Sprint 09 · Data Modification & Transactions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: nine M07 lessons (27 Markdown documents) on INSERT, UPDATE, DELETE, UPSERT with ON CONFLICT, RETURNING, transactions and ACID, savepoints and error recovery, isolation levels and anomalies, and locking and concurrency. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 156 reserved paths are preserved. Every example that changes dataset rows runs inside BEGIN and ROLLBACK, statements expected to fail run on their own, the upsert and staging examples use temporary tables dropped first, and the SQLite locking steps use a throwaway practice file. Engine-specific results and errors are labelled. This PR is stacked on the Sprint 08 PR and records no closure: the Sprint 08 closure is recorded here once Sprint 08 is merged. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m07_smoke.py` runs the single-statement examples of M07 through the shared case runner, each on a fresh copy of the dataset, and compares exact values or error messages per engine: 41 cases, 37 on SQLite and 38 on PostgreSQL. Transaction control is checked separately, because the case runner owns its transaction. Five SQLite sessions run on a throwaway file in a temporary directory: rollback of a transfer, a failed statement that leaves the transaction open, savepoint recovery, a second writer refused with database is locked while reads continue, and a WAL reader that sees the old value until COMMIT. Two PostgreSQL session scripts check that an error aborts the transaction and that a savepoint recovers it, two more check the REPEATABLE READ and SERIALIZABLE levels, and one runs the missing-savepoint example exactly as published, without the runner's transaction. Documented differences are asserted: positional INSERT errors, changes(), TRUNCATE, the same key twice in one upsert, data-modifying CTEs, error handling inside transactions and FOR UPDATE. Concurrent PostgreSQL sessions are described but not executed. Lesson SQL blocks are generated from the same lists, and a test checks every statement in all three locales.

## Acceptance criteria

- [ ] AC-09.01 · Sprint 08 closure recorded after its merge
- [ ] AC-09.02 · Trilingual specification and evidence scope
- [ ] AC-09.03 · Exactly nine M07 lessons, 27 localized files
- [ ] AC-09.04 · Controlled structure, objectives and navigation validated
- [ ] AC-09.05 · 122 IDs, paths and dependencies preserved; 52 entries planned
- [ ] AC-09.06 · INSERT, UPDATE, DELETE, UPSERT and RETURNING verified on both engines
- [ ] AC-09.07 · Transactions, savepoints, isolation and SQLite locking verified with session checks; engine differences explicit
- [ ] AC-09.08 · Every published statement verified and present in all locales
- [ ] AC-09.09 · Three runners and PostgreSQL job pass with actual logs
- [ ] AC-09.10 · Codex Review on exact HEAD and independent audit
- [ ] AC-09.11 · Authorized squash and post-merge closure
