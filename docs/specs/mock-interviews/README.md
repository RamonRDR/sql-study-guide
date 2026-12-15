# Sprint 17 · Mock Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the three M13 mock interviews, Junior (30 minutes), Mid-level (45) and Senior (60), stored in curriculum/mock-catalog.json with its schema 1.0.0 in schemas/mock-catalog.schema.json, following the mock catalog pattern of the other Learning Hub guides. Each mock has a stable ID (MJ01, MM01, MS01), difficulty, recommended seniority, a localized objective and scenario, and an agenda of opening, three timed rounds and closing that adds up to its duration. Each round has a stable ID, published lesson or project sources, a question, a follow-up, a model answer, an expected follow-up answer, one evaluation anchor for each rubric dimension (C technical correctness, J justification and trade-offs, V verification and evidence, S safety and communication) and common errors. A person scores each round 0–8 and the session 0–24: 21–24 satisfactory, 15–20 revise, 0–14 insufficient, and a critically unsafe proposal makes the session insufficient whatever the score. The nine pages under interviews/mocks/ are generated from the catalog and must match it byte for byte. With the mocks, all 122 manifest entries are published and the guide status becomes published; this is a curriculum status, not a release. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, paths, dependencies and the Extended inventory are preserved. The Sprint 16 closure is recorded here. No release, tag or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`python -m scripts.mock_catalog` validates the catalog against its schema and the manifest (one mock per level with the inventory duration and the entry's difficulty, round IDs and order, agenda minutes that add up to the duration, published sources, the four anchors, at least one common error, unique round titles, a model answer distinct from its question, the rubric arithmetic) and checks that every generated page is current. Mocks are open and assessed by a person, so no SQL is executed for them; the SQL facts in model answers rely on behaviour already verified by the M00–M12 checks and on dataset facts checked against the seed. Content was reviewed by hand for technical accuracy and safe practice. Scores are self-assessment or interview practice, not an automatic grade, a certification or a hiring promise.

## Acceptance criteria

- [x] AC-17.01 · Sprint 16 closure recorded
- [x] AC-17.02 · Trilingual specification and evidence scope
- [x] AC-17.03 · Catalog and schema 1.0.0 with 3 timed mocks
- [x] AC-17.04 · Stable IDs, difficulty, recommended seniority and 30/45/60-minute agendas
- [x] AC-17.05 · 122 IDs, paths and dependencies preserved; all entries published
- [x] AC-17.06 · Three rounds per mock with questions, follow-ups, model answers, C/J/V/S anchors and common errors
- [x] AC-17.07 · Session rubric with thresholds and critical safety veto stated
- [x] AC-17.08 · 9 generated pages match the catalog in all locales
- [x] AC-17.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-17.10 · Codex Review on exact HEAD and independent audit
- [x] AC-17.11 · Authorized squash and post-merge closure

Sprint 17 closed, 11/11 accepted. 2026-12-15 · main `711f4c9cb4dfdfb12d079996c107b9077f29d63d` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738637271) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49563300611).
