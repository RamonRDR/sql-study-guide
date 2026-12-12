# Sprint 04 · Consultas en una tabla

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: diez lecciones del M02 (30 documentos Markdown) sobre lista de columnas y alias, filtros WHERE, filtros de NULL, IN, BETWEEN y LIKE, ORDER BY, LIMIT y OFFSET, DISTINCT, CASE, funciones de texto y funciones de fecha. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 288 rutas reservadas restantes. Las lecciones de NULL y de ordenación crean una pequeña tabla temporal, supplier_contacts, porque el dataset declara todas las columnas como NOT NULL. Las sentencias específicas de un motor se indican. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m02_smoke.py` ejecuta todas las sentencias SQL publicadas en el M02 mediante el ejecutor de casos compartido, cada una sobre una copia nueva del dataset, y compara valores exactos por motor: 46 casos, 42 en SQLite y 43 en PostgreSQL (corregido en el Sprint 05; el texto original intercambiaba los dos recuentos). Las diferencias documentadas se verifican, no se ocultan: distinción de mayúsculas en LIKE, posición por defecto de NULL al ordenar y aritmética y formato de fechas. SQLite se ejecuta en Ubuntu, Windows y macOS; PostgreSQL en Ubuntu contra el contenedor 16.x fijado y el servidor preinstalado. Una prueba verifica que cada sentencia aparezca literalmente en los tres idiomas. El formato de presentación de los clientes y las funciones no citadas en las lecciones siguen sin verificar.

## Criterios de aceptación

- [x] AC-04.01 · Cierre del Sprint 03 registrado
- [x] AC-04.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-04.03 · Exactamente diez lecciones del M02, 30 archivos localizados
- [x] AC-04.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-04.05 · 122 IDs, rutas y dependencias preservados; 96 entradas planificadas
- [x] AC-04.06 · Filtros, tratamiento de NULL, patrones y ordenación verificados en ambos motores
- [x] AC-04.07 · Diferencias de dialecto en LIKE, orden de NULL y funciones de fecha explícitas
- [x] AC-04.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [x] AC-04.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-04.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-04.11 · Squash autorizado y cierre post-merge

Sprint 04 cerrado, 11/11 aceptados. 2026-12-12 · main `1ee039f48b013bc989117585d2083bebee88820b` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7644032623) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48928652303).
