# Sprint 09 · Modificación de datos y transacciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: nueve lecciones del M07 (27 documentos Markdown) sobre INSERT, UPDATE, DELETE, UPSERT con ON CONFLICT, RETURNING, transacciones y ACID, savepoints y recuperación de errores, niveles de aislamiento y anomalías, y bloqueos y concurrencia. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 156 rutas reservadas restantes. Todo ejemplo que cambia filas del dataset se ejecuta dentro de BEGIN y ROLLBACK, las sentencias que deben fallar se ejecutan solas, los ejemplos de upsert y de carga usan tablas temporales eliminadas primero, y los pasos de bloqueo de SQLite usan un archivo de práctica desechable. Los resultados y errores específicos de un motor se indican. El cierre del Sprint 08 se registra aquí. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m07_smoke.py` ejecuta los ejemplos de una sola sentencia del M07 mediante el ejecutor de casos compartido, cada uno sobre una copia nueva del dataset, y compara valores exactos o mensajes de error por motor: 41 casos, 37 en SQLite y 38 en PostgreSQL. El control de transacciones se verifica aparte, porque el ejecutor de casos controla su propia transacción. Cinco sesiones de SQLite se ejecutan sobre un archivo desechable en un directorio temporal: rollback de una transferencia, una sentencia que falla y deja la transacción abierta, recuperación con savepoint, un segundo escritor rechazado con database is locked mientras las lecturas continúan, y un lector en WAL que ve el valor antiguo hasta el COMMIT. Dos scripts de sesión de PostgreSQL verifican que un error aborta la transacción y que un savepoint la recupera, otros dos verifican los niveles REPEATABLE READ y SERIALIZABLE, y uno ejecuta el ejemplo del savepoint inexistente exactamente como se publica, sin la transacción del ejecutor. Las diferencias documentadas se verifican: errores de INSERT posicional, changes(), TRUNCATE, la misma clave dos veces en un upsert, CTEs que modifican datos, el manejo de errores dentro de transacciones y FOR UPDATE. Las sesiones concurrentes de PostgreSQL se describen, pero no se ejecutan. Los bloques SQL de las lecciones se generan a partir de las mismas listas, y una prueba verifica cada sentencia en los tres idiomas.

## Criterios de aceptación

- [x] AC-09.01 · Cierre del Sprint 08 registrado después de su merge
- [x] AC-09.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-09.03 · Exactamente nueve lecciones del M07, 27 archivos localizados
- [x] AC-09.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-09.05 · 122 IDs, rutas y dependencias preservados; 52 entradas planificadas
- [x] AC-09.06 · INSERT, UPDATE, DELETE, UPSERT y RETURNING verificados en ambos motores
- [x] AC-09.07 · Transacciones, savepoints, aislamiento y bloqueos de SQLite verificados con sesiones; diferencias entre motores explícitas
- [x] AC-09.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [x] AC-09.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-09.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-09.11 · Squash autorizado y cierre post-merge

Sprint 09 cerrado, 11/11 aceptados. 2026-12-14 · main `e74be7edc28286c5e889cdb4862fc94b48144901` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718084019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49424500359).
