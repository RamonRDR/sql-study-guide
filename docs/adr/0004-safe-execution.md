# Safe execution & least privilege

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Status: proposed for PR acceptance; no implementation claim.

Use disposable databases (in-memory or temporary files) and fictional data; warn before destructive statements such as DROP, DELETE or UPDATE without WHERE. Parameterized queries whenever input is involved. Fixed smoke checks; no arbitrary learner SQL in CI or on a server; no mandatory administrative privileges.

Revisit through a reviewed ADR; preserve prior revisions.
