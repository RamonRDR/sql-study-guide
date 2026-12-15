# Sprint 22 · Final Release v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the release preparation for v1.0.0, with no new learning content. The changelog in three languages turns its unreleased section into a 1.0.0 section with a summary and keeps the sprint lines as the development history. Release notes in three languages under docs/releases describe what is included, how to start, the verification evidence, the limitations and the other Learning Hub guides. The three READMEs now show SQL Study Guide 1.0, link the release notes and the Releases page, and use the Sprint 21 post-merge run as the quality snapshot. The tag v1.0.0 and the GitHub release are created on the squash commit only after the merge, after post-merge CI passes and with a separate authorization from the maintainer; the tag is never moved afterwards. Integration with the other repositories and any reference lock update need another separate approval. Renderers, catalogs, schemas, the manifest, contract 0.2.0, dataset v1.0.0 and the reference lock are unchanged. The Sprint 21 closure is recorded here, including the social preview upload confirmed by the maintainer.

Sequence: specification → content → validation and tests → CI/Codex → audit → authorized squash → post-merge CI → authorized tag and release → closure. No gate is claimed before its evidence.

## Evidence scope

The bootstrap validator and final QA must pass on the changelog, the release notes and the READMEs: locale parity, same structure, same-locale links and working local links. The counts in the release notes and READMEs match the manifest and catalogs, and the quality snapshot numbers are those of the named run. The tests, validators and consumer still pass, because no tool, renderer, catalog or schema changed. The release is checked after it exists: the tag points to the squash commit, the release is not a draft or pre-release, and its notes match docs/releases/v1.0.0.md. The maintainer's confirmation of the social preview upload is recorded as given; the REST API used here cannot read that setting.

## Acceptance criteria

- [ ] AC-22.01 · Sprint 21 closure recorded, with the social preview upload
- [ ] AC-22.02 · Trilingual specification
- [ ] AC-22.03 · Changelog 1.0.0 section in three languages, with the development history kept
- [ ] AC-22.04 · Release notes in three languages with contents, start, evidence and limitations
- [ ] AC-22.05 · READMEs show 1.0, link the release notes and use a verified snapshot
- [ ] AC-22.06 · Counts match the manifest and catalogs
- [ ] AC-22.07 · Tools, renderers, catalogs and the reference lock unchanged and the consumer still passes
- [ ] AC-22.08 · Three runners and PostgreSQL job pass with actual logs; Codex Review on exact HEAD and independent audit
- [ ] AC-22.09 · Authorized squash and post-merge CI
- [ ] AC-22.10 · Authorized tag v1.0.0 on the squash commit and a published GitHub release with these notes
- [ ] AC-22.11 · Post-release closure; cross-repository integration left for a separate approval
