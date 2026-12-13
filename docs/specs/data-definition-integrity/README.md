# Sprint 08 · Data Definition & Integrity

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: nine M06 lessons (27 Markdown documents) on CREATE TABLE, NOT NULL and DEFAULT, UNIQUE and CHECK constraints, primary and foreign keys with ON DELETE actions, ALTER TABLE, dropping objects safely, views, generated columns and schema migration basics. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 183 reserved paths are preserved. Every object a lesson creates is a temporary table or view whose setup drops it first, foreign keys reference only other temporary tables, and the two examples that change dataset rows run inside BEGIN and ROLLBACK. Engine-specific results and errors are labelled. This PR is stacked on the Sprint 07 PR and records no closure: the Sprint 07 closure is recorded here once Sprint 07 is merged. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m06_smoke.py` runs every SQL statement published in M06 through the shared case runner, each on a fresh copy of the dataset with SQLite foreign keys enabled, and compares exact values or error messages per engine: 55 cases, 49 on SQLite and 46 on PostgreSQL. Documented differences are asserted, not hidden: type affinity, which lets SQLite store text in an INTEGER column that PostgreSQL rejects; STRICT tables (checked on SQLite 3.37 and later); INTEGER PRIMARY KEY and identity columns; the DEFAULT keyword in VALUES; ALTER COLUMN TYPE and ADD CONSTRAINT; dropping a table that a view depends on, and CASCADE; writing through a simple view; VIRTUAL and added STORED generated columns; and catalog queries for column lists. Statements whose SQLite support depends on the release are not asserted on SQLite. SQLite runs on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against the pinned 16.x container and the preinstalled server. A test also runs the SQLite cases in order in one connection, as a learner would, so a lesson cannot leave objects that break a later one. Lesson SQL blocks are generated from the same case list, and a test checks every statement in all three locales; the BEGIN, COMMIT and ROLLBACK lines and PRAGMA foreign_keys = ON shown around them are not run as cases, because the runner provides its own transaction and enables foreign keys.

## Acceptance criteria

- [ ] AC-08.01 · Sprint 07 closure recorded after its merge
- [ ] AC-08.02 · Trilingual specification and evidence scope
- [ ] AC-08.03 · Exactly nine M06 lessons, 27 localized files
- [ ] AC-08.04 · Controlled structure, objectives and navigation validated
- [ ] AC-08.05 · 122 IDs, paths and dependencies preserved; 61 entries planned
- [ ] AC-08.06 · Constraints, keys, ALTER, DROP, views, generated columns and migrations verified on both engines
- [ ] AC-08.07 · Dialect differences in types, keys, ALTER TABLE, dependencies, views and generated columns made explicit
- [ ] AC-08.08 · Every published statement verified and present in all locales
- [ ] AC-08.09 · Three runners and PostgreSQL job pass with actual logs
- [ ] AC-08.10 · Codex Review on exact HEAD and independent audit
- [ ] AC-08.11 · Authorized squash and post-merge closure
