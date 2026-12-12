# Sprint 02 · Primeros pasos y fundamentos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: ocho lecciones del M00 (24 documentos Markdown), el dataset ficticio de inventario v1.0.0 ([schema](../../../dataset/inventory/schema.sql), [seed](../../../dataset/inventory/seed.sql)) y el contrato del currículo 0.2.0. Los IDs estables, los prerrequisitos, el inventario Extended y las 342 rutas reservadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia y ejemplos. El estado de la guía es in-progress mientras solo parte de las entradas está publicada; las entradas son planned o published. Las lecciones publicadas deben ser archivos localizados, versionados y no vacíos, con la estructura controlada (título, fila de idiomas, diez secciones aisladas, objetivos exactos, una fila de navegación); las rutas planificadas deben seguir ausentes. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → evolución del contrato y pruebas de regresión → dataset → contenido → checks fijos → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

El smoke del M00 carga el dataset dos veces (la recreación debe ser idempotente) y ejecuta solo las sentencias SQL fijas publicadas en el M00, comparando valores exactos: SQLite en memoria mediante la biblioteca estándar de Python en Ubuntu, Windows y macOS; PostgreSQL mediante psql en Ubuntu, en una transacción revertida en el schema temporal de la sesión, contra el contenedor de servicio 16.x fijado y el servidor preinstalado del runner. El Markdown de las lecciones nunca se ejecuta. Los comandos con punto del shell sqlite3, los metacomandos de psql, los instaladores, los clientes gráficos, PostgreSQL en Windows y macOS y el formato de los resultados en pantalla siguen sin verificar. Las comprobaciones de estructura de las lecciones son estructurales, no una evaluación de calidad semántica.

## Criterios de aceptación

- [x] AC-02.01 · Cierre del Sprint 01 registrado y gobernanza sin cambios
- [x] AC-02.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-02.03 · Contrato 0.2.0: estado de publicación de la guía y de las entradas
- [x] AC-02.04 · Exactamente ocho lecciones del M00, 24 archivos localizados
- [x] AC-02.05 · Estructura controlada de las lecciones y navegación validadas
- [x] AC-02.06 · 122 IDs, rutas y dependencias preservados; 114 entradas planificadas
- [x] AC-02.07 · Dataset ficticio de inventario portable entre SQLite y PostgreSQL
- [x] AC-02.08 · Los ejemplos publicados coinciden con el smoke fijo en ambos motores
- [x] AC-02.09 · Práctica desechable, sin datos reales ni credenciales
- [x] AC-02.10 · Pruebas negativas de publicación y contrato
- [x] AC-02.11 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-02.12 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-02.13 · Squash autorizado y cierre post-merge

Sprint 02 cerrado, 13/13 aceptados. 2026-12-12 · main `07494f7ece75eca1f5b977294f9d609eae897fbb` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642603523) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759).
