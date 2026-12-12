# SQL dialects & minimum versions

[English](0003-sql-dialects.md) · [Português](0003-sql-dialects.pt-BR.md) · [Español](0003-sql-dialects.es.md)

Status: accepted in PR #1 (squash `d3459f1`); decisions only, no implementation claim.

SQLite 3.35 or newer is the primary engine: every executable example runs on it. PostgreSQL 16 or newer is the secondary reference dialect. Standard SQL is the conceptual baseline; each example declares sqlite, postgresql or both. Differences are taught by intent and effect, never claimed equivalent without evidence; Docker is not required.

Revisit through a reviewed ADR; preserve prior revisions.
