# Sprint 14 · SQL Reference

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the M12 SQL reference, a canonical catalog of 100 logical operations in the 12 approved categories (12, 8, 10, 8, 10, 6, 8, 10, 6, 10, 6, 6), stored in curriculum/reference-catalog.json with its schema 1.0.0 in schemas/reference-catalog.schema.json, following the catalog pattern of the other Learning Hub guides. Each operation has a stable intent ID, localized title, intent and effect, the lessons it relates to, and three variants: the Standard SQL form (or an explicit statement that no standard form is claimed), SQLite and PostgreSQL. An engine variant is verified (example and expected result), documentary (syntax with the lesson whose checks cover it, or none) or unsupported (with a note). The 36 pages under reference/ are generated from the catalog and must match it byte for byte. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, paths, dependencies, the Extended inventory and the remaining 24 reserved paths are preserved. The Sprint 13 closure is recorded here. No release, assessment bank or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`python -m scripts.reference_catalog` validates the catalog against its schema and the manifest (category order, operation budget, stable IDs, published lesson sources and evidence, variant rules) and checks that every generated page is current. `scripts/m12_smoke.py` runs every verified variant through the shared case runner on a fresh copy of the dataset: 89 SQLite and 91 PostgreSQL variants, including expected constraint errors. Identical variants share one case. Documentary variants are not executed: transaction control is covered by the M07 sessions, plans and statistics by the M09 plan checks, roles by the M10 roles session and VACUUM INTO by the M10 file check; pg_dump is documented only. Results are evidence for the stated engine versions, not a compatibility certification.

## Acceptance criteria

- [x] AC-14.01 · Sprint 13 closure recorded
- [x] AC-14.02 · Trilingual specification and evidence scope
- [x] AC-14.03 · Catalog and schema 1.0.0 with 100 operations in 12 categories
- [x] AC-14.04 · Standard, SQLite and PostgreSQL variants with explicit status for every operation
- [x] AC-14.05 · 122 IDs, paths and dependencies preserved; 8 entries planned
- [x] AC-14.06 · Verified variants checked on both engines with exact results
- [x] AC-14.07 · Documentary and unsupported variants name their evidence or a note
- [x] AC-14.08 · 36 generated pages match the catalog in all locales
- [x] AC-14.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-14.10 · Codex Review on exact HEAD and independent audit
- [x] AC-14.11 · Authorized squash and post-merge closure

Sprint 14 closed, 11/11 accepted. 2026-12-15 · main `3a68c3aaf03aead5812203bd43449e4abc3e372d` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723727120) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49464624681).
