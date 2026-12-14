# Sprint 07 · Subconsultas, CTEs y window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: diez lecciones del M05 (30 documentos Markdown) sobre subconsultas escalares, subconsultas con IN y EXISTS, subconsultas correlacionadas, tablas derivadas, common table expressions, CTEs recursivas, fundamentos de window functions, funciones de ranking, totales acumulados y frames, y LAG y LEAD. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 210 rutas reservadas restantes. La lección de NOT IN crea una tabla temporal review_list con un NULL, y la lección de CTEs recursivas reutiliza la tabla temporal locations del M04; cada preparación elimina primero su tabla. Los resultados y errores específicos de un motor se indican. El cierre del Sprint 06 se registra aquí. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m05_smoke.py` ejecuta todas las sentencias SQL publicadas en el M05 mediante el ejecutor de casos compartido, cada una sobre una copia nueva del dataset, y compara valores exactos o mensajes de error por motor: 38 casos, 37 en SQLite y 37 en PostgreSQL. Las diferencias documentadas se verifican, no se ocultan: una subconsulta escalar con varias filas, que SQLite acepta usando la primera fila y PostgreSQL rechaza; el tipo de AVG sobre una tabla derivada; los mensajes de error de una window function en WHERE; y las diferencias de días con julianday en SQLite y la resta de DATE en PostgreSQL. SQLite se ejecuta en Ubuntu, Windows y macOS; PostgreSQL en Ubuntu contra el contenedor 16.x fijado y el servidor preinstalado. Los bloques SQL de las lecciones se generan a partir de la misma lista de casos, y una prueba verifica cada sentencia en los tres idiomas. Los planes de consulta y el rendimiento siguen sin verificar.

## Criterios de aceptación

- [x] AC-07.01 · Cierre del Sprint 06 registrado después de su merge
- [x] AC-07.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-07.03 · Exactamente diez lecciones del M05, 30 archivos localizados
- [x] AC-07.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-07.05 · 122 IDs, rutas y dependencias preservados; 70 entradas planificadas
- [x] AC-07.06 · Subconsultas, CTEs, recursión y window functions verificadas en ambos motores
- [x] AC-07.07 · Diferencias de dialecto en subconsultas escalares, tipos de AVG, errores de ventana y aritmética de fechas explícitas
- [x] AC-07.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [x] AC-07.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-07.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-07.11 · Squash autorizado y cierre post-merge

Sprint 07 cerrado, 11/11 aceptados. 2026-12-14 · main `27e5d773e3e9eba9633c0fc4e8b462e4fbc53794` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7717807558) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49420864972).
