# Sprint 02 · Getting Started & Foundations

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: eight M00 lessons (24 Markdown documents), the fictional inventory dataset v1.0.0 ([schema](../../../dataset/inventory/schema.sql), [seed](../../../dataset/inventory/seed.sql)) and curriculum contract 0.2.0. Stable IDs, prerequisites, the Extended inventory and the remaining 342 reserved paths are unchanged. English is canonical; PT-BR and ES share objectives, sequence and examples. Guide status is in-progress while only some entries are published; entries are planned or published. Published lessons must be tracked, nonempty, localized files with the controlled structure (title, locale row, ten isolated sections, exact objectives, one navigation row); planned paths must stay absent. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → contract evolution and regression tests → dataset → content → fixed checks → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

The M00 smoke loads the dataset twice (recreation must be idempotent) and runs only the fixed SQL statements published in M00, comparing exact values: SQLite in memory through the Python standard library on Ubuntu, Windows and macOS; PostgreSQL through psql on Ubuntu, in a rolled-back transaction in the session's temporary schema, against the pinned 16.x service container and the runner's preinstalled server. Lesson Markdown is never executed. sqlite3 shell dot-commands, psql meta-commands, installers, graphical clients, PostgreSQL on Windows and macOS, and screen formatting of results remain unverified. Lesson structure checks are structural, not a semantic-quality assessment.

## Acceptance criteria

- [ ] AC-02.01 · Sprint 01 closure recorded and governance unchanged
- [ ] AC-02.02 · Trilingual specification and evidence scope
- [ ] AC-02.03 · Contract 0.2.0: guide and entry publication status
- [ ] AC-02.04 · Exactly eight M00 lessons, 24 localized files
- [ ] AC-02.05 · Controlled lesson structure and navigation validated
- [ ] AC-02.06 · 122 IDs, paths and dependencies preserved; 114 entries planned
- [ ] AC-02.07 · Fictional inventory dataset portable across SQLite and PostgreSQL
- [ ] AC-02.08 · Published examples match fixed smoke results on both engines
- [ ] AC-02.09 · Disposable practice, no real data or credentials
- [ ] AC-02.10 · Publication and contract negative tests
- [ ] AC-02.11 · Three runners and PostgreSQL job pass with actual logs
- [ ] AC-02.12 · Codex Review on exact HEAD and independent audit
- [ ] AC-02.13 · Authorized squash and post-merge closure
