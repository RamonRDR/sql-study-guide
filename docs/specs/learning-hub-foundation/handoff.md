# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Specification](README.md) · [Integration contract](integration-contract.md)

Reference only; not active. The content pin is the Sprint 17 closure commit on main; the revision of the tooling that checks it, the revision of this handoff and any future release tag or commit are approved and recorded separately, never embedded as a self-referential SHA. The reference lock is a test fixture, not an active registry or site lock.

- Content revision: `711f4c9cb4dfdfb12d079996c107b9077f29d63d`
- Tree: `59cdbbd926af25fa16da4581543dece2d8ff3567`
- 554 regular files (100644), 172 directories, 3,994,045 bytes; largest file 367,816 bytes.
- [Reference lock](../../../tests/fixtures/learning-hub/reference-lock.json) · [Lock schema](../../../schemas/revision-lock.schema.json) · [Consumer](../../../scripts/learning_hub_consumer.py) · [Tests](../../../tests/test_learning_hub_consumer.py)

Run it from separately approved tooling with an existing local repository that already contains the pinned objects and an independently approved lock. The consumer acquires nothing: missing objects are a HOLD. Exit 0 means PASS after every check; exit 1 is HOLD with one fixed category; exit 2 is a usage error. This command is maintainer documentation, not a learner requirement.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Maintenance: the consumer checks a pinned snapshot with the current trusted validators and renderers. A change to generated output, a schema or a validator therefore makes an older pin HOLD (content). Plan such a change together with a separately reviewed update of the reference lock to a revision the new tooling accepts; the lock can never point at the change's own commit.

Next steps outside this sprint, each with its own approval: the repository's visual identity, social preview and a tagged release; then a reviewed registry change that adds an sql adapter, appends this guide after the existing published guides with the approved release pin, and adds reciprocal README links across the Learning Hub.
