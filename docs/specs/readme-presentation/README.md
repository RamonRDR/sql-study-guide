# Sprint 21 · README & Repository Presentation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the presentation of the repository README in three languages, following the Git Study Guide pattern the maintainer chose. The English, Portuguese and Spanish READMEs open with a centered block: title, tagline, the approved banner, language badges, the Learning Hub block with the Learning Hub, Study Python, Study Git and Study SQL badges (SQL marked as the current guide), the maintainer's public links, and technical badges from a verified CI snapshot. Below it come the introduction, how to study, prerequisites, a learning roadmap table built from the manifest, the current status, the visual identity and the resources list. The three language badges are copied byte for byte from Git Study Guide v1.0.0. To check these blocks, final QA now follows plain HTML links and images (an a tag with href and an optional title, an img tag with src, alt, width and height) exactly like Markdown links and images, and still refuses any other HTML link or image form. In structure parity, the localized variants of an asset (name-en, name-pt-br, name-es) and the root or docs/localized/ README of another GitHub repository count as one target, and a localized page must use its own variant of a localized asset. The bootstrap validator reads HTML link and image targets too, and accepts a title that opens inside a centered block. Uploading the social preview image is a repository setting that only the maintainer can change; it is done after the merge. The Sprint 20 closure is recorded here.

Sequence: specification → layout choice → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure → social preview upload by the maintainer. No gate is claimed before its evidence.

## Evidence scope

The three READMEs pass the bootstrap validator and final QA: same structure, same local link targets, same external links after the variant rule, and same images after the variant rule. tests/test_final_qa.py builds a synthetic trilingual presentation block and must report a localized page that uses another locale's badge, a changed or missing image, a link to a different external repository, a localized page linking to an English page, a changed local link target and a missing anchor inside HTML links, and must refuse HTML links with other attributes or single quotes and images with an event handler, no src or two src attributes. tests/test_bootstrap.py checks the link targets read from Markdown and HTML and the title rule. Each new rule was also removed once to confirm a test fails. The badge numbers are a snapshot of a named CI run, not live metrics. Renderers, catalogs, schemas, the manifest, contract 0.2.0, dataset v1.0.0 and the reference lock are unchanged, so the Learning Hub consumer still returns PASS. GitHub's own rendering of the READMEs is inspected on the pushed branch; these checks do not replace that look.

## Acceptance criteria

- [x] AC-21.01 · Sprint 20 closure recorded
- [x] AC-21.02 · Trilingual specification
- [x] AC-21.03 · Layout chosen by the maintainer: the Git Study Guide pattern
- [x] AC-21.04 · Three READMEs with banner, language badges, Learning Hub block, maintainer links and technical badges
- [x] AC-21.05 · Learning roadmap built from the manifest; counts match the catalogs
- [x] AC-21.06 · Language badges copied byte for byte from a released version
- [x] AC-21.07 · Final QA follows plain HTML links and images and refuses other forms, with the localized variant rules
- [x] AC-21.08 · Discriminating tests for each new rule; the repository passes
- [x] AC-21.09 · Renderers, catalogs and the reference lock unchanged and the consumer still passes
- [x] AC-21.10 · Three runners and PostgreSQL job pass with actual logs; Codex Review on exact HEAD and independent audit
- [x] AC-21.11 · Authorized squash, post-merge closure and social preview uploaded by the maintainer

Sprint 21 closed, 11/11 accepted. 2026-12-15 · main `8ed72d164dbbbb44e26b0f0943d4c7becd8f77f2` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7747617812) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479).
