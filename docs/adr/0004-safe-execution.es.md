# Ejecución segura y menor privilegio

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Estado: aceptado en el PR #1 (squash `d3459f1`); solo decisiones, sin afirmación de implementación.

Usar bases de datos desechables (en memoria o archivos temporales) y datos ficticios; advertir antes de sentencias destructivas como DROP, DELETE o UPDATE sin WHERE. Consultas parametrizadas siempre que haya entrada. Smoke checks fijos; sin SQL arbitrario del estudiante en CI ni en servidor; sin privilegios administrativos obligatorios.

Revisar mediante un ADR revisado; preservar revisiones anteriores.
