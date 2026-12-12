# Dialectos SQL y versiones mínimas

[English](0003-sql-dialects.md) · [Português](0003-sql-dialects.pt-BR.md) · [Español](0003-sql-dialects.es.md)

Estado: aceptado en el PR #1 (squash `d3459f1`); solo decisiones, sin afirmación de implementación.

SQLite 3.35 o superior es el motor principal: todo ejemplo ejecutable se ejecuta en él. PostgreSQL 16 o superior es el dialecto secundario de referencia. El SQL estándar es la base conceptual; cada ejemplo declara sqlite, postgresql o both. Las diferencias se enseñan por intención y efecto, nunca se declaran equivalentes sin evidencia; Docker no es obligatorio.

Revisar mediante un ADR revisado; preservar revisiones anteriores.
