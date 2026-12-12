# Preliminary foundation contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.1.0 accepted in Sprint 01D (PR #2); 0.2.0 accepted in Sprint 02 (PR #3); unchanged in Sprints 03 and 04. No active integration. Sections 1–8 keep the 0.1.0 design; the 0.2.0 changes below take precedence where they differ.

## 1. Curriculum manifest
Canonical planned inventory: [manifest](../../../../curriculum/manifest.json) and [schema](../../../../schemas/curriculum-manifest.schema.json). Module IDs M00–M13, stable entry IDs `mNN.semantic-slug` (this replaces the `SQL-Mnn-nn` format sketched in the Sprint 00 discovery), explicit one-based orders. IDs are independent of translated titles; changing an ID requires a reviewed migration. Entry order is navigation order, not a claim that every earlier entry is required. Module prerequisites are minimum module-level dependencies; entry prerequisites are explicit earlier entry IDs, may cross modules and cannot form cycles. Titles and objective arrays require en, pt-BR and es. Difficulty and recommended seniority are independent fields. 14 modules, 122 entries: 94 lessons (M00–M10), 8 projects (M11), 12 reference categories (M12), 8 assessment entries (M13). Planned paths are reserved, not existing documents; no placeholders or lessons ship in 01D. Schema 0.1.0 accepts the planned status only; a reviewed evolution is required before lessons are materialized.

## 2. Localization
One semantic entry, three reserved paths; locales and SQL dialects do not multiply counts. English is canonical for structural identifiers, not a substitute for translated learning content. Preserve meaning and ordering, use locale-specific titles and objectives, and verify real files before marking them available. Paths are canonical relative POSIX paths. Nonblank titles and equal objective cardinality across locales are required; semantic equivalence still needs human review. Case-insensitive collisions, file/directory prefix conflicts and Windows reserved device names are rejected. No private Drive links in public files.

## 3. SQL reference
12 reference categories with a provisional budget of 100 logical operations (12, 8, 10, 8, 10, 6, 8, 10, 6, 10, 6, 6); the budget is planning, not 100 implemented operations. Future records will use stable intent IDs with Standard SQL, SQLite and PostgreSQL variants, syntax, parameters, effects, result shape, errors, safety notes and compatibility evidence. Unsupported or divergent dialect behaviour is stated explicitly; no equivalence claim from similar syntax alone. Concrete operation IDs are deferred to the reference sprint.

## 4. Assessment
Extended inventory: quizzes 64/64/32, SQL exercises 12/12/6, technical questions 24/24/12, projects 3/3/2, mocks 1/1/1 of 30/45/60 minutes, ordered Junior/Mid-level/Senior. 253 assessment records plus eight projects, distinct from the eight assessment navigation entries. Exercises will be graded by deterministic result comparison on disposable databases; row order matters only when the statement defines `ORDER BY`. Banks, tasks and rubrics are future deliverables.

## 5. Practice dataset
A single deterministic, fictional inventory dataset (categories, suppliers, products, warehouses, stock movements, customers, orders and order items) introduced by `m00.inventory-dataset`. No real people, companies, personal data or credentials. Schema and seed scripts must load from scratch into an empty SQLite file or in-memory database and into a disposable PostgreSQL database, be idempotent by recreation, and produce identical query results on both engines where the lesson claims portability. Concrete DDL, seed size and checksums are deferred to the dataset sprint.

## 6. Compatibility
SQLite 3.35 or newer is primary; PostgreSQL 16 or newer is secondary. Smoke evidence records the OS, Python, engine version, executable and exact fixed statements. CI runs SQLite on Ubuntu, Windows and macOS; PostgreSQL on Ubuntu against a digest-pinned 16.x service container with an exact-major check (`SQL_GUIDE_EXPECT_PG_MAJOR`), plus the runner's preinstalled server as an additional newer-version data point. A runner label or a version probe does not certify every feature; untested combinations stay unverified.

## 7. Runtime boundaries
Practice locally on disposable databases with fictional data; no mandatory elevated permissions, real credentials, paid service, Docker, server-side learner SQL, browser simulator, AI grader or interviewer. Python, Git and Terminal are not learner prerequisites. Maintainer validators use the Python standard library only and run fixed statements. The curriculum schema evaluator implements only its documented keyword subset and fails closed on unknown keywords. No comprehensive secret scanning or security certification is claimed.

## 8. Learning Hub integration
Independent trusted consumer, versioned contract and exact approved pin/lock; stage and reject invalid IDs, duplicate JSON keys, unsafe paths, symlinks/submodules, missing/extra/changed content, unsupported versions and broken references. Never execute code from a snapshot. Keep the last accepted pin and test rollback. Final schema, consumer, hash lock and activation belong to Sprint 18 or later; no registry, other guide, website or release changes here.

## Verification
The three runner jobs add the curriculum contract step and all tests; the PostgreSQL job adds the pinned 16.x smoke. Negative fixtures are synthetic mutation cases, not published curriculum. Review on exact HEAD, separate audit, explicit squash authorization, post-merge verification. No closure before evidence.

## Contract evolution 0.2.0

Guide status is planned with zero published entries, in-progress with some, published with all; entry status is planned or published. A published entry requires exact, tracked, regular, nonempty UTF-8 files for the three locales; a published lesson also requires the controlled structure described in the [Sprint 02 specification](../../getting-started/README.md): title, locale row, ten isolated localized sections, objectives matching the manifest and one navigation row. Planned paths must remain absent, including case-insensitive collisions. Published entries may only depend on published entries. IDs, paths, dependencies and the Extended inventory are unchanged. The practice dataset v1.0.0 ships in `dataset/inventory/`; later changes require a reviewed version bump. Published describes repository availability, not a release.
