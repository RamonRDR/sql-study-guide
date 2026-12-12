# Sprint 05 · Agregación y agrupamiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: siete lecciones del M03 (21 documentos Markdown) sobre funciones de agregación, GROUP BY, HAVING, las formas de COUNT, agregación condicional con CASE y FILTER, trampas del agrupamiento e informes de resumen en una tabla. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 267 rutas reservadas restantes. Las lecciones de agregación y de COUNT crean pequeñas tablas temporales, stock_counts y supplier_contacts, porque el dataset declara todas las columnas como NOT NULL. Los resultados y errores específicos de un motor se indican. Los joins quedan en el M04. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m03_smoke.py` ejecuta todas las sentencias SQL publicadas en el M03 mediante el ejecutor de casos compartido, cada una sobre una copia nueva del dataset, y compara valores exactos o mensajes de error por motor: 32 casos, todos en SQLite y en PostgreSQL. Las diferencias documentadas se verifican, no se ocultan: el tipo y la presentación de AVG y ROUND, las columnas sueltas de SQLite que PostgreSQL rechaza, los alias en HAVING que PostgreSQL rechaza y los mensajes de error de una agregación en WHERE. SQLite se ejecuta en Ubuntu, Windows y macOS; PostgreSQL en Ubuntu contra el contenedor 16.x fijado y el servidor preinstalado. Una prueba verifica que cada sentencia aparezca literalmente en los tres idiomas. El formato de presentación de los clientes y las agregaciones no citadas en las lecciones siguen sin verificar.

## Criterios de aceptación

- [ ] AC-05.01 · Cierre del Sprint 04 registrado
- [ ] AC-05.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-05.03 · Exactamente siete lecciones del M03, 21 archivos localizados
- [ ] AC-05.04 · Estructura controlada, objetivos y navegación validados
- [ ] AC-05.05 · 122 IDs, rutas y dependencias preservados; 89 entradas planificadas
- [ ] AC-05.06 · Agregaciones, tratamiento de NULL, GROUP BY, HAVING y formas de COUNT verificados en ambos motores
- [ ] AC-05.07 · Diferencias de dialecto en tipos de AVG, columnas sueltas y alias en HAVING explícitas
- [ ] AC-05.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [ ] AC-05.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [ ] AC-05.10 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-05.11 · Squash autorizado y cierre post-merge
