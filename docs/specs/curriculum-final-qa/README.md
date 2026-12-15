# Sprint 19 · Curriculum Final QA

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Scope: a final quality pass over the whole published curriculum, with no new content. It adds `scripts/final_qa.py`, its tests and a CI step. Every tracked Markdown page is checked for locale parity: an English page has its Portuguese and Spanish pages, and the root community files are localized under docs/localized/; the two GitHub templates under .github/ are exempt because GitHub reads them only in English. Every local heading anchor must resolve, for ATX headings with up to three spaces of indent and for setext headings. Outside code (inline code spans included), any link syntax other than plain inline links and inline images without a title is refused, because the link checks could not follow it: titled, reference, angle-bracket and multi-line links, reference definitions, autolinks and raw HTML links, and local images must be tracked files. A localized page must link to the same-locale version of another page; language switchers are the exception. Each trilingual page must keep the English structure: heading levels, fenced code blocks byte for byte (only the empty-result marker of a text result block is translated), the number of non-blank prose lines, table rows, list items (any marker, inside blockquotes too), local link targets, external links and images; fences count as code behind any indentation, blockquote or list markers, and prose indented by four spaces or a tab is refused, because an indented code block would escape the code comparison. A manual review checked the stated inventory against the manifest and catalogs. One consistency fix: the PT/ES schema migration project page now uses the same localized empty-result marker as the generated exercise pages. Renderers, catalogs, schemas, the manifest, contract 0.2.0, dataset v1.0.0 and the reference lock are unchanged. The Sprint 18 closure is recorded here.

Sequence: specification → fixed cases → content → validation and tests → CI/Codex → audit → authorized squash → post-merge closure. No gate is claimed before its evidence.

## Evidence scope

`python -m scripts.final_qa` checks the 506 tracked Markdown files. tests/test_final_qa.py runs it on this repository and on a small synthetic trilingual tree. A missing locale, a missing or repeated-heading anchor, an anchor to another page, and a localized page that links to the English version of another page must each be reported. So must a change in any one of the eight structure keys in a single locale, an empty-result marker in the wrong locale, untranslated or outside a text result block, a changed SQL example inside an indented fence, an unsupported link form and a missing or changed image; code inside fences is ignored for links and headings. The manual review found that the inventory stated in the README, the ADR and the page objectives matches the manifest and catalogs: 14 modules, 122 entries, 100 reference operations, 160 quizzes, 30 exercises, 60 technical questions, 3 mocks and 8 projects, with 253 assessment records. It also found that every link with a fragment points to external closure or CI pages, so no internal anchor is in use yet; the anchor check guards future content. The Learning Hub consumer still returns PASS for the reference lock, because no renderer, catalog or schema changed. These checks prove structure and links on fixed cases; they do not replace a person reading for meaning or translation quality.

## Acceptance criteria

- [x] AC-19.01 · Sprint 18 closure recorded
- [x] AC-19.02 · Trilingual specification
- [x] AC-19.03 · Locale parity for every tracked Markdown page, with documented exemptions
- [x] AC-19.04 · Heading anchors resolve and localized pages link to same-locale pages
- [x] AC-19.05 · Structural parity: heading levels, verbatim code, tables, lists and links
- [x] AC-19.06 · Stated inventory matches the manifest and catalogs
- [x] AC-19.07 · Consistency fix limited to the project page's empty-result marker; renderers, catalogs and the reference lock unchanged and the consumer still passes
- [x] AC-19.08 · Discriminating synthetic tests for every check; the repository passes
- [x] AC-19.09 · Handoff documents how tooling changes affect older pins
- [x] AC-19.10 · Three runners and PostgreSQL job pass with actual logs; Codex Review on exact HEAD and independent audit
- [x] AC-19.11 · Authorized squash and post-merge closure

Sprint 19 closed, 11/11 accepted. 2026-12-15 · main `f702ae62602e56c8871efad20053881a78816104` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7741606235) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49583060310).
