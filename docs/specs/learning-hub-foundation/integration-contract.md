# Integration contract

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md) · [Specification](README.md) · [Handoff](handoff.md)

## Identity and inventory

The independent MIT guide is canonical; English is primary, with Portuguese and Spanish parity. Manifest contract 0.2.0; reference, assessment, interview and mock catalogs 1.0.0; dataset v1.0.0. At the pinned revision: 14 modules, 122 published entries (94 lessons, 8 projects, 12 reference categories, 8 assessment navigation entries), 366 localized paths, none planned, guide status published. Assessment records: 160 quizzes (64/64/32), 30 SQL exercises (12/12/6), 60 technical questions (24/24/12) and 3 mocks (1/1/1; 30/45/60 minutes), plus 8 projects (3/3/2) and 100 reference operations. Locales, dialect variants and navigation entries do not add activities. A consumer keeps the native IDs, the one-based order, prerequisites, locale maps, difficulty and recommended seniority as distinct fields, and the native ownership fields (entryId, sourceIds, round IDs); it derives previous and next from manifest order and invents no mapping.

Quiz answers keep their exact typed semantics; exercises keep exact expected rows per engine; technical questions score C/J/V/S 0–8 and mocks 0–24 by a person, with the safety override. No certification, hidden-answer promise or proficiency aggregate.

## Lock

Lock 1.0.0 is strict UTF-8 JSON of at most 32 KiB: lockVersion, guideId, a full lowercase 40-hex revision and tree, the exact versions (manifest 0.2.0, references, assessments, interviews and mocks 1.0.0) and the Git blob IDs of exactly these twelve paths:

| Path |
| --- |
| `curriculum/manifest.json` |
| `curriculum/reference-catalog.json` |
| `curriculum/assessment-catalog.json` |
| `curriculum/interview-catalog.json` |
| `curriculum/mock-catalog.json` |
| `schemas/curriculum-manifest.schema.json` |
| `schemas/reference-catalog.schema.json` |
| `schemas/assessment-catalog.schema.json` |
| `schemas/interview-catalog.schema.json` |
| `schemas/mock-catalog.schema.json` |
| `dataset/inventory/schema.sql` |
| `dataset/inventory/seed.sql` |

## Offline trust boundary

A lock is adopted only after the caller compares it with the separately approved pin; a self-consistent lock is not an approval, and Git object identity is not signature verification. The consumer runs from trusted tooling against an existing local repository. It disables replacement objects, lazy fetch, every transfer protocol, system and global Git configuration and fsmonitor, refuses partial clones, and calls Git without a shell under a 60-second timeout per command. It never checks out, fetches, writes, imports or executes snapshot content. It reads the commit and tree by full ID, lists the full recursive tree including every directory entry, and accepts only directories and 100644 blobs with ASCII paths of letters, digits, dot, dash and underscore, at most 240 characters and 16 levels, no dot segments, no Windows reserved names and no case or file/directory collisions, within 2,048 entries (files and directories), 4 MiB per blob and 32 MiB in total. Every blob is read by its full ID and its Git hash recomputed.

## Validation

The snapshot's five schemas must be byte-identical to the trusted tooling's schemas. The trusted validators then run in memory: the manifest with its published pages, the four catalogs with their byte-exact generated pages, and every local Markdown link resolved against the exact snapshot inventory; external links are not fetched. A run returns PASS (exit 0) or HOLD (exit 1) with one fixed category, lock, objects, tree or content, and never prints raw paths, errors or process output; usage errors exit 2. When the trusted tooling changes a renderer or schema, the reference lock must move to a revision produced by that tooling.

## Ownership and limits

The registry at RamonRDR/learning-hub lists only the python and git adapters today; an sql adapter is a future, separately reviewed change that must map these kinds explicitly, including reference-category and the SQL exercise kind. The future registry or site owns activation, sanitization, rendering, accessible fallback and progress by stable ID and revision, with no per-visitor GitHub requests or server shell. This sprint activates no registry entry, release, tag, call to action, career path, website, runtime or grader.
