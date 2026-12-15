# Sprint 20 · Visual Identity

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: the visual identity V1 of the SQL Study Guide, following the Learning Hub study guide pattern of the Git Study Guide. The maintainer chose the symbol (a database cylinder) and the accent color (amber #F5B416) from drawn options and approved the full art on a review sheet. It adds docs/assets/learning-hub with a logo, a symbol in dark, light and two monochrome variants, a banner, a repository social preview, a study guide card, Study SQL badges in three languages, PNG exports at native size and a trilingual assets README. Text is outlined Inter glyphs, so no font is needed. Nine shared badges are copied byte for byte: the Git and Python study badges from Git Study Guide v1.0.0 and the Learning Hub badges from Learning Hub v1.0.0. tests/test_visual_identity.py checks the assets. README placement and the GitHub social preview setting belong to Sprint 21. Renderers, catalogs, schemas, the manifest, contract 0.2.0, dataset v1.0.0 and the reference lock are unchanged. The Sprint 19 closure is recorded here.

Sequence: specification → art options → maintainer approval → assets → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

tests/test_visual_identity.py requires the exact asset inventory. Every original SVG must parse as SVG, have an accessible title, a viewBox equal to its size, outlined text and no script, link, external image, style, event handler or external URL. Every PNG export must have the size of its SVG. The shared badges must keep their pinned SHA-256 and pass the same safety checks; the shared Python badge uses live text and is kept unchanged. The symbol must use the approved amber and the shared cyan, and each Study SQL badge must carry its localized label. The card numbers must match the manifest and catalogs: 14 modules, 100 reference operations, 8 projects and 160 quizzes. A synthetic case shows each safety check rejects bad input. The Learning Hub consumer still returns PASS for the reference lock, because no renderer, catalog or schema changed. These checks prove inventory, safety and counts; the look was approved by the maintainer on the review sheet, and the GitHub desktop and mobile rendering is checked in Sprint 21.

## Acceptance criteria

- [x] AC-20.01 · Sprint 19 closure recorded
- [x] AC-20.02 · Trilingual specification
- [x] AC-20.03 · Symbol and accent color chosen by the maintainer from drawn options
- [x] AC-20.04 · Full art approved by the maintainer on a review sheet
- [x] AC-20.05 · Logo, symbol variants, banner, social preview, card and Study SQL badges in SVG with native-size PNG exports
- [x] AC-20.06 · Shared badges copied byte for byte from released versions
- [x] AC-20.07 · Trilingual assets README with license, font and trademark notes and no private link
- [x] AC-20.08 · Tests for inventory, SVG safety, sizes, colors, localized labels and catalog counts; the repository passes
- [x] AC-20.09 · Renderers, catalogs and the reference lock unchanged and the consumer still passes
- [x] AC-20.10 · Three runners and PostgreSQL job pass with actual logs; Codex Review on exact HEAD and independent audit
- [x] AC-20.11 · Authorized squash and post-merge closure

Sprint 20 closed, 11/11 accepted. 2026-12-15 · main `a850d0cb41a10117ed8d00bbe05f93196db20892` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7745063407) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49607403756).
