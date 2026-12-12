# Dialetos SQL e versões mínimas

[English](0003-sql-dialects.md) · [Português](0003-sql-dialects.pt-BR.md) · [Español](0003-sql-dialects.es.md)

Status: aceito no PR #1 (squash `d3459f1`); apenas decisões, sem alegação de implementação.

SQLite 3.35 ou superior é o motor principal: todo exemplo executável roda nele. PostgreSQL 16 ou superior é o dialeto secundário de referência. O SQL padrão é a base conceitual; cada exemplo declara sqlite, postgresql ou both. Diferenças são ensinadas por intenção e efeito, nunca declaradas equivalentes sem evidência; Docker não é exigido.

Revisar por meio de ADR revisado; preservar revisões anteriores.
