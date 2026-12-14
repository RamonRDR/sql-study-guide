# Sprint 08 · Definición de datos e integridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: nueve lecciones del M06 (27 documentos Markdown) sobre CREATE TABLE, NOT NULL y DEFAULT, restricciones UNIQUE y CHECK, claves primarias y foráneas con acciones ON DELETE, ALTER TABLE, eliminación segura de objetos, vistas, columnas generadas y fundamentos de migración de esquema. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 183 rutas reservadas restantes. Todo objeto que crea una lección es una tabla o vista temporal cuya preparación la elimina primero, las claves foráneas solo referencian otras tablas temporales, y los dos ejemplos que cambian filas del dataset se ejecutan dentro de BEGIN y ROLLBACK. Los resultados y errores específicos de un motor se indican. El cierre del Sprint 07 se registra aquí. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m06_smoke.py` ejecuta todas las sentencias SQL publicadas en el M06 mediante el ejecutor de casos compartido, cada una sobre una copia nueva del dataset con las claves foráneas activadas en SQLite, y compara valores exactos o mensajes de error por motor: 55 casos, 49 en SQLite y 46 en PostgreSQL. Las diferencias documentadas se verifican, no se ocultan: la afinidad de tipo, que permite a SQLite guardar texto en una columna INTEGER que PostgreSQL rechaza; las tablas STRICT (verificadas en SQLite 3.37 y posteriores); INTEGER PRIMARY KEY y las columnas identity; la palabra clave DEFAULT en VALUES; ALTER COLUMN TYPE y ADD CONSTRAINT; borrar una tabla de la que depende una vista, y CASCADE; escribir a través de una vista simple; las columnas generadas VIRTUAL y STORED añadidas; y las consultas al catálogo para enumerar columnas. Las sentencias cuyo soporte en SQLite depende de la versión no se verifican en SQLite. SQLite se ejecuta en Ubuntu, Windows y macOS; PostgreSQL en Ubuntu contra el contenedor 16.x fijado y el servidor preinstalado. Una prueba también ejecuta los casos de SQLite en orden en una sola conexión, como lo haría quien estudia, para que una lección no deje objetos que rompan una lección posterior. Los bloques SQL de las lecciones se generan a partir de la misma lista de casos, y una prueba verifica cada sentencia en los tres idiomas; las líneas BEGIN, COMMIT y ROLLBACK y PRAGMA foreign_keys = ON que las rodean no se ejecutan como casos, porque el ejecutor aporta su propia transacción y activa las claves foráneas.

## Criterios de aceptación

- [x] AC-08.01 · Cierre del Sprint 07 registrado después de su merge
- [x] AC-08.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-08.03 · Exactamente nueve lecciones del M06, 27 archivos localizados
- [x] AC-08.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-08.05 · 122 IDs, rutas y dependencias preservados; 61 entradas planificadas
- [x] AC-08.06 · Restricciones, claves, ALTER, DROP, vistas, columnas generadas y migraciones verificadas en ambos motores
- [x] AC-08.07 · Diferencias de dialecto en tipos, claves, ALTER TABLE, dependencias, vistas y columnas generadas explícitas
- [x] AC-08.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [x] AC-08.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-08.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-08.11 · Squash autorizado y cierre post-merge

Sprint 08 cerrado, 11/11 aceptados. 2026-12-14 · main `a265c00746c122c7802932546d85e1360c0f0304` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717920297) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49423300608).
