# Sprint 10 · Modelado de datos y normalización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: ocho lecciones del M08 (24 documentos Markdown) sobre convertir requisitos en entidades, diagramas ER con cardinalidad y opcionalidad, relaciones muchos a muchos, primera forma normal, segunda y tercera formas normales, BCNF y cuándo detenerse, compromisos de la desnormalización y revisión de un modelo de datos. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 132 rutas reservadas restantes. Todo modelo que construye una lección es un conjunto de tablas temporales eliminadas primero, y el dataset solo se lee. Los diagramas ER son bloques de texto plano. Las consultas al catálogo específicas de un motor se indican. Este PR está apilado sobre el PR del Sprint 09 y no registra cierre: el cierre del Sprint 09 se registra aquí después del merge del Sprint 09. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m08_smoke.py` ejecuta todas las sentencias SQL publicadas en el M08 mediante el ejecutor de casos compartido, cada una sobre una copia nueva del dataset, y compara valores exactos o mensajes de error por motor: 28 casos, 27 en SQLite y 27 en PostgreSQL. Los casos comprueban afirmaciones de cardinalidad contra los datos, aplican reglas uno a uno y muchos a muchos con claves, muestran una columna-lista fuera de la 1FN que devuelve un falso positivo, detectan violaciones de dependencias parciales, transitivas y de BCNF con GROUP BY y COUNT(DISTINCT), demuestran una descomposición sin pérdidas y concilian un resumen desnormalizado después de un desvío. La diferencia documentada entre motores es la consulta al catálogo de columnas que admiten nulos, incluida la conversión a minúsculas de nombres sin comillas en PostgreSQL. Una prueba también ejecuta los casos de SQLite en orden en una sola conexión, como lo haría quien estudia. Los bloques SQL de las lecciones se generan a partir de la misma lista de casos, y una prueba verifica cada sentencia en los tres idiomas; los diagramas ER son ilustraciones y no se ejecutan.

## Criterios de aceptación

- [ ] AC-10.01 · Cierre del Sprint 09 registrado después de su merge
- [ ] AC-10.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-10.03 · Exactamente ocho lecciones del M08, 24 archivos localizados
- [ ] AC-10.04 · Estructura controlada, objetivos y navegación validados
- [ ] AC-10.05 · 122 IDs, rutas y dependencias preservados; 44 entradas planificadas
- [ ] AC-10.06 · Reglas de modelado y comprobaciones de formas normales verificadas en ambos motores con tablas temporales
- [ ] AC-10.07 · Diferencias de catálogo y conversión de identificadores explícitas
- [ ] AC-10.08 · Toda sentencia publicada verificada y presente en los tres idiomas
- [ ] AC-10.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [ ] AC-10.10 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-10.11 · Squash autorizado y cierre post-merge
