# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Specification](README.md) · [Integration contract](integration-contract.md)

Reference only; not active. The content pin is the v1.0.0 release commit (tag `v1.0.0`); the revision of the tooling that checks it, the revision of this handoff and any future release tag or commit are approved and recorded separately, never embedded as a self-referential SHA. The reference lock is a test fixture, not an active registry or site lock.

- Content revision: `522f7b6f446b78f61dfd81a26ea3bab5880f6bab`
- Tree: `7dcbdce5b3121f99cc8fa2955975ba98774f9666`
- 622 regular files (100644), 182 directories, 4,791,885 bytes; largest file 367,816 bytes.
- [Reference lock](../../../tests/fixtures/learning-hub/reference-lock.json) · [Lock schema](../../../schemas/revision-lock.schema.json) · [Consumer](../../../scripts/learning_hub_consumer.py) · [Tests](../../../tests/test_learning_hub_consumer.py)

Run it from separately approved tooling with an existing local repository that already contains the pinned objects and an independently approved lock. The consumer acquires nothing: missing objects are a HOLD. Exit 0 means PASS after every check; exit 1 is HOLD with one fixed category; exit 2 is a usage error. This command is maintainer documentation, not a learner requirement.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Maintenance: the consumer checks a pinned snapshot with the current trusted validators and renderers. A change to generated output, a schema or a validator therefore makes an older pin HOLD (content). Plan such a change together with a separately reviewed update of the reference lock to a revision the new tooling accepts; the lock can never point at the change's own commit.

Integration status: the Learning Hub registry lists this guide with the reviewed sql adapter and the v1.0.0 lock ([learning-hub#10](https://github.com/RamonRDR/learning-hub/pull/10), [#11](https://github.com/RamonRDR/learning-hub/pull/11)); reciprocal README links are in the Python ([#124](https://github.com/RamonRDR/python-study-guide/pull/124)), Git ([#28](https://github.com/RamonRDR/git-study-guide/pull/28)) and profile ([#6](https://github.com/RamonRDR/RamonRDR/pull/6)) repositories. The earlier reference pin was the Sprint 17 closure commit `711f4c9`, whose locked blobs are identical to v1.0.0. [Related guides](related-guides.md)
