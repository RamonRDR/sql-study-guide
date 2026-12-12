# Sprint 07 · Subqueries, CTEs & Window Functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: ten M05 lessons (30 Markdown documents) on scalar subqueries, IN and EXISTS subqueries, correlated subqueries, derived tables, common table expressions, recursive CTEs, window function basics, ranking functions, running totals and frames, and LAG and LEAD. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, prerequisites, the Extended inventory and the remaining 210 reserved paths are preserved. The NOT IN lesson creates a temporary review_list table with a NULL, and the recursive CTE lesson reuses the temporary locations table of M04; each setup drops its table first. Engine-specific results and errors are labelled. This PR is stacked on the Sprint 06 PR and records no closure: the Sprint 06 closure is recorded here once Sprint 06 is merged. No release, reference catalog, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`scripts/m05_smoke.py` runs every SQL statement published in M05 through the shared case runner, each on a fresh copy of the dataset, and compares exact values or error messages per engine: 38 cases, 37 on SQLite and 37 on PostgreSQL. Documented differences are asserted, not hidden: a scalar subquery with several rows, which SQLite accepts by using the first row and PostgreSQL rejects; the type of AVG over a derived table; the error messages for a window function in WHERE; and day differences with julianday in SQLite and DATE subtraction in PostgreSQL. SQLite runs on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against the pinned 16.x container and the preinstalled server. Lesson SQL blocks are generated from the same case list, and a test checks every statement in all three locales. Query plans and performance remain unverified.

## Acceptance criteria

- [ ] AC-07.01 · Sprint 06 closure recorded after its merge
- [ ] AC-07.02 · Trilingual specification and evidence scope
- [ ] AC-07.03 · Exactly ten M05 lessons, 30 localized files
- [ ] AC-07.04 · Controlled structure, objectives and navigation validated
- [ ] AC-07.05 · 122 IDs, paths and dependencies preserved; 70 entries planned
- [ ] AC-07.06 · Subqueries, CTEs, recursion and window functions verified on both engines
- [ ] AC-07.07 · Dialect differences in scalar subqueries, AVG types, window errors and date arithmetic made explicit
- [ ] AC-07.08 · Every published statement verified and present in all locales
- [ ] AC-07.09 · Three runners and PostgreSQL job pass with actual logs
- [ ] AC-07.10 · Codex Review on exact HEAD and independent audit
- [ ] AC-07.11 · Authorized squash and post-merge closure
