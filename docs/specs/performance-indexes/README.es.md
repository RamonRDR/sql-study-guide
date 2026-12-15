# Sprint 11 · Rendimiento e índices

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: ocho lecciones del M09 (24 documentos Markdown) sobre cómo se ejecuta una consulta, la lectura de planes de ejecución, índices B-tree, índices compuestos y de cobertura, predicados compatibles con índices, consultas N+1 y procesamiento por lotes, paginación por clave, y estadísticas y mantenimiento. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 108 rutas reservadas restantes. Las lecciones construyen una tabla temporal event_lab de 20000 filas generadas, eliminada primero, y crean índices solo sobre ella; el dataset solo se lee. Los planes y las estadísticas específicos de un motor se indican. El cierre del Sprint 10 se registra aquí. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m09_smoke.py` ejecuta todas las sentencias SQL publicadas en el M09. Los resultados de consultas pasan por el ejecutor de casos compartido, cada uno sobre una copia nueva del dataset, con valores exactos o mensajes de error por motor: 28 casos, 25 en SQLite y 27 en PostgreSQL. Las comprobaciones de plan ejecutan EXPLAIN QUERY PLAN en SQLite y EXPLAIN (COSTS OFF) en PostgreSQL y comprueban solo fragmentos estables, como SCAN o SEARCH, Seq Scan, el nombre de un índice o una condición de índice, nunca costes ni tiempos: 18 comprobaciones, 17 en SQLite y 16 en PostgreSQL. Se comprueban las diferencias documentadas entre motores: alias en el WHERE, división entera por cero, el plan para un valor que cumple el 90% de las filas después de ANALYZE y el catálogo de estadísticas de cada motor. Las elecciones de plan que cambian según la versión, como los skip scans de PostgreSQL 18 o los index-only scans, se describen pero no se comprueban. Una prueba también ejecuta los casos de SQLite en orden en una sola conexión. VACUUM se explica pero no se ejecuta, porque no puede ejecutarse dentro de una transacción. Los bloques SQL de las lecciones se generan a partir de las mismas definiciones, y una prueba verifica cada sentencia en los tres idiomas. Los costes, los tiempos y los planes con otros volúmenes de datos siguen sin verificarse.

## Criterios de aceptación

- [x] AC-11.01 · Cierre del Sprint 10 registrado
- [x] AC-11.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-11.03 · Exactamente ocho lecciones del M09, 24 archivos localizados
- [x] AC-11.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-11.05 · 122 IDs, rutas y dependencias preservados; 36 entradas planificadas
- [x] AC-11.06 · Resultados de consultas y fragmentos estables de planes verificados en ambos motores con una tabla temporal de laboratorio
- [x] AC-11.07 · Diferencias entre motores en la resolución de alias, la división por cero, la elección de plan y las estadísticas explícitas
- [x] AC-11.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [x] AC-11.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-11.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-11.11 · Squash autorizado y cierre post-merge

Sprint 11 cerrado, 11/11 aceptados. 2026-12-15 · main `05cc49e1489f3a7fb66c6eeac0744463eb55a6a3` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719933825) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49438178902).
