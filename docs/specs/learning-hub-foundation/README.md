# Sprint 18 · Learning Hub Foundation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md) · [Integration contract](integration-contract.md) · [Handoff](handoff.md)

Scope: a guide-side foundation for a future Learning Hub consumer, with no change to any other repository. It adds an external revision lock (schemas/revision-lock.schema.json 1.0.0), a reference lock that pins the Sprint 17 closure commit (tests/fixtures/learning-hub/reference-lock.json), an offline read-only reference consumer (scripts/learning_hub_consumer.py) with its tests, and the localized integration contract and handoff in this directory. The CI quality job checks out full history so the pinned commit is present, and runs the consumer against the reference lock. The reference lock is a fixture, not an active registry or site lock: the Learning Hub registry currently lists only the python and git adapters, and adding this guide there, a release, a tag, reciprocal links or any website or runtime need separate approval. Curriculum content, catalogs, schemas, contract 0.2.0 and dataset v1.0.0 are unchanged. The Sprint 17 closure is recorded here.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

tests/test_learning_hub_consumer.py runs the consumer on this repository and on a fresh clone with the real reference lock, and on synthetic commits built with Git plumbing in a temporary clone: invalid locks (missing or extra fields, abbreviated or uppercase IDs, unsupported versions, wrong blob paths, duplicate keys, non-JSON, non-finite constants, oversized, deeply nested), object failures (missing commit, tree given as commit, mixed tree, malformed commit headers), unsafe trees (symlink, executable mode, case collision, unsafe or non-ASCII names, a reserved Windows name, an oversized blob, a missing locked file, and empty directories with an unsafe, reserved, colliding or too-deep name) and content failures (a stale generated page, a catalog without regenerated pages, a changed schema, version drift, a broken local link, invalid UTF-8, a removed published page, a deeply nested manifest). Links to the snapshot root (`.` and `./`) stay valid. A test-local selection shows rollback: an invalid candidate keeps the approved lock, a valid synthetic candidate is selected only after PASS, and reselecting the approved lock restores it. The repository's objects, refs and working tree are unchanged by a run. This proves the consumer's checks on fixed cases; it is not a hostile-code sandbox, a signature check or a production rollback.

## Acceptance criteria

- [ ] AC-18.01 · Sprint 17 closure recorded
- [ ] AC-18.02 · Trilingual specification, integration contract and handoff
- [ ] AC-18.03 · Revision lock schema 1.0.0 with strict shape, exact versions and 12 locked paths
- [ ] AC-18.04 · Reference lock pins the Sprint 17 closure commit and tree; not active or self-referential
- [ ] AC-18.05 · Offline read-only consumer: trusted schemas, raw object identity, no fetch, checkout, replacement or execution
- [ ] AC-18.06 · Full tree checks: regular files only, safe collision-free paths and size limits
- [ ] AC-18.07 · Trusted validators and byte-exact generated pages run in memory; local links resolved
- [ ] AC-18.08 · Discriminating negative tests, a repository that is not changed, and test-local rollback
- [ ] AC-18.09 · Curriculum, catalogs, schemas and other repositories unchanged; no registry, release or tag
- [ ] AC-18.10 · Three runners and PostgreSQL job pass with actual logs; Codex Review on exact HEAD and independent audit
- [ ] AC-18.11 · Authorized squash and post-merge closure
