# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Baseline verified 2026-12-12: public MIT, main root commit authored with maintainer noreply and verified by GitHub, only README and LICENSE, 20 planned topics, description and website set, zero PRs/runs/releases/tags/rulesets before bootstrap. Merge settings readback: squash only, auto-merge off, automatic head-branch deletion on, update-branch suggestion on, wiki and discussions off. Actions permission settings not readable through this session's API path; maintainer confirmation pending. Initial governance unprotected as expected. Topic claims will be reconciled before publication. Sprint 00 discovery approved on 2026-12-12 with the Extended profile; scope of sprints 00–22 approved in batch, squash authorized per PR. No administration, merge, release, consumer activation or cross-repository changes authorized by this document. CI results, review, pre-merge audit and post-merge evidence remain pending; no claim of exhaustive secret scan or engine compatibility.

- Base: `5bd6d9d71bbbba753b3e3973adc1185cdc07e061`
- Tree: `23799d59d93dc657cf15d1a8ad530c59a3749d66`
- Repository: `RamonRDR/sql-study-guide`
- Profile: Extended

Bootstrap uses the Python standard library for maintainers only. CI smoke statements are fixed and run on disposable databases: SQLite in memory on Ubuntu, Windows and macOS; PostgreSQL inside a rolled-back transaction with a temporary table on Ubuntu only. PostgreSQL on Windows and macOS, other engine versions and learner environments are not certified.
