# Sprint 06 · Joins y operaciones de conjunto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: nueve lecciones del M04 (27 documentos Markdown) sobre por qué existen los joins, INNER JOIN, LEFT JOIN, RIGHT y FULL OUTER JOIN, self joins, CROSS JOIN, semi-joins y anti-joins, UNION, INTERSECT y EXCEPT, y joins con agregación. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 240 rutas reservadas restantes. Las lecciones de self join y de FULL OUTER JOIN crean pequeñas tablas temporales, locations, shelf_count y system_count, porque el dataset no tiene jerarquía ni un segundo recuento; cada preparación elimina primero su tabla para poder ejecutarse de nuevo. Los resultados y errores específicos de un motor se indican. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m04_smoke.py` ejecuta todas las sentencias SQL publicadas en el M04 mediante el ejecutor de casos compartido, cada una sobre una copia nueva del dataset, y compara valores exactos o mensajes de error por motor: 39 casos, todos en SQLite y en PostgreSQL. Las diferencias documentadas se verifican, no se ocultan: los mensajes de columna ambigua, INTERSECT ALL, que solo acepta PostgreSQL, y RIGHT y FULL OUTER JOIN, que SQLite admite desde la 3.39.0; con un SQLite más antiguo el smoke espera el error documentado. SQLite se ejecuta en Ubuntu, Windows y macOS; PostgreSQL en Ubuntu contra el contenedor 16.x fijado y el servidor preinstalado. Una prueba verifica que cada sentencia aparezca literalmente en los tres idiomas; los bloques SQL de las lecciones se generan a partir de la misma lista de casos. El formato de presentación de los clientes y los planes de consulta siguen sin verificar.

## Criterios de aceptación

- [x] AC-06.01 · Cierre del Sprint 05 registrado
- [x] AC-06.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-06.03 · Exactamente nueve lecciones del M04, 27 archivos localizados
- [x] AC-06.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-06.05 · 122 IDs, rutas y dependencias preservados; 80 entradas planificadas
- [x] AC-06.06 · Joins inner, outer, self, cross, semi y anti y operaciones de conjunto verificados en ambos motores
- [x] AC-06.07 · Diferencias de dialecto en el soporte de outer joins, INTERSECT ALL y mensajes de error explícitas
- [x] AC-06.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [x] AC-06.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-06.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-06.11 · Squash autorizado y cierre post-merge

Sprint 06 cerrado, 11/11 aceptados. 2026-12-13 · main `ca1d3ac728ce85738b603cc7df89b55e891c447b` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7677447308) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49143911401).
