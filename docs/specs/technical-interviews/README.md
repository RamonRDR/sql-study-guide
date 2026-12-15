# Sprint 16 · Technical Interviews

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the M13 technical interview questions, 60 open questions (24 Junior, 24 Mid-level, 12 Senior) stored in curriculum/interview-catalog.json with its schema 1.0.0 in schemas/interview-catalog.schema.json, following the interview catalog pattern of the other Learning Hub guides. Each record has a stable ID (TJ01–TS12), difficulty, recommended seniority, localized title, question, model answer, one evaluation anchor for each rubric dimension (C technical correctness, J justification and trade-offs, V verification and evidence, S safety and communication), common errors and a follow-up, and cites published lessons or projects. Answers are assessed by a person: 0–2 points per dimension, 7–8 satisfactory, 5–6 revise, 0–4 insufficient, and an unsafe recommendation overrides the score. The three pages under interviews/questions/ are generated from the catalog and must match it byte for byte. Contract 0.2.0 and dataset v1.0.0 are unchanged; IDs, paths, dependencies and the Extended inventory are preserved; the three mocks stay planned. The Sprint 15 closure is recorded here. No release or integration changes.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`python -m scripts.interview_catalog` validates the catalog against its schema and the manifest (ID sequence, seniority budget, published sources, the four anchors, at least one common error, unique titles, a model answer distinct from its question, the fixed rubric) and checks that every generated page is current. Questions are open and assessed by a person, so no SQL is executed for them; the SQL facts in model answers rely on behaviour already verified by the M00–M12 checks. Content was reviewed by hand for technical accuracy and safe practice. Scores are self-assessment or interview practice, not an automatic grade, a certification or a hiring promise.

## Acceptance criteria

- [x] AC-16.01 · Sprint 15 closure recorded
- [x] AC-16.02 · Trilingual specification and evidence scope
- [x] AC-16.03 · Catalog and schema 1.0.0 with 60 technical questions
- [x] AC-16.04 · Stable IDs, difficulty and recommended seniority for every question
- [x] AC-16.05 · 122 IDs, paths and dependencies preserved; 3 entries planned
- [x] AC-16.06 · Model answers, C/J/V/S anchors, common errors and follow-ups for every question
- [x] AC-16.07 · Human rubric with thresholds and safety override stated
- [x] AC-16.08 · 3 generated pages match the catalog in all locales
- [x] AC-16.09 · Three runners and PostgreSQL job pass with actual logs
- [x] AC-16.10 · Codex Review on exact HEAD and independent audit
- [x] AC-16.11 · Authorized squash and post-merge closure

Sprint 16 closed, 11/11 accepted. 2026-12-15 · main `497f09937a209e6aa256cd860d6b4d6af043e3ee` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737756939) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49557206529).
