# Sprint 12 · Security & Application Integration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: eight M10 lessons (24 Markdown documents) on SQL injection, parameterized queries, Python's sqlite3 module, scripting with psql, roles and privileges, connection settings and secrets, backup and restore, and sensitive data and privacy. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 84 reserved paths are preserved. Injection payloads run only against the local practice data, every Python example uses the standard library only, no example holds a real credential, and the dataset is fictional with reserved example domains. The Sprint 11 closure is recorded here. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m10_smoke.py` runs every SQL statement, psql script and Python program published in M10. SQL results go through the shared case runner, each on a fresh copy of the dataset: 13 cases, 8 on SQLite and 11 on PostgreSQL, including the injected and escaped lookups, prepared statements, masking with each engine's string functions and a pseudonymized copy with a leak check. The 12 Python checks run each program with the current interpreter in isolated mode, in a temporary folder with a fresh inventory-practice.db, and compare its output exactly; settings and secret variables are removed from their environment. VACUUM INTO and the integrity check run on throwaway files. Seven psql scripts run in their own sessions from a temporary folder, checking output, error messages and exit status, including the CSV export. The roles session creates a role inside a rolled-back transaction; it is required on the pinned PostgreSQL 16 container and reported as SKIP where the current role cannot create roles. pg_dump and pg_restore are documented, not executed. A test checks every statement, script, program and expected output in all three locales. Other drivers, operating-system file permissions and real secret managers remain unverified.

## Acceptance criteria

- [x] AC-12.01 · Sprint 11 closure recorded
- [x] AC-12.02 · Trilingual specification and evidence scope
- [x] AC-12.03 · Exactly eight M10 lessons, 24 localized files
- [x] AC-12.04 · Controlled structure, objectives and navigation validated
- [x] AC-12.05 · 122 IDs, paths and dependencies preserved; 28 entries planned
- [x] AC-12.06 · Injection, parameters, masking and pseudonymization verified on both engines
- [x] AC-12.07 · Python programs, psql scripts and SQLite backups executed with exact output
- [x] AC-12.08 · Roles session required on the pinned PostgreSQL container, explicit SKIP elsewhere
- [x] AC-12.09 · Every published example present in all locales; no real credential
- [x] AC-12.10 · Codex Review on exact HEAD and independent audit
- [x] AC-12.11 · Authorized squash and post-merge closure

Sprint 12 closed, 11/11 accepted. 2026-12-15 · main `dc6a78c0dcab7e64bc2f1e2f784523ca7cf057f8` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7722899910) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49459255825).
