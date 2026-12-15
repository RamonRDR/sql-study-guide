# Sprint 15 · Quizzes y ejercicios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las cuatro entradas de práctica del M13, 160 quizzes (64 Junior, 64 Mid-level, 32 Senior) y 30 ejercicios SQL (12, 12, 6), guardados en curriculum/assessment-catalog.json con su esquema 1.0.0 en schemas/assessment-catalog.schema.json, siguiendo el patrón de catálogo de evaluaciones de las otras guías del Learning Hub. Cada registro tiene un ID estable (QJ01–QS32, EJ01–ES06), formato, dificultad, seniority recomendado, título, enunciado o tarea y explicación localizados, y las lecciones o proyectos publicados en los que se basa. Los quizzes son de opción única (opciones A–D), verdadero o falso, o texto corto con valores aceptados y una regla exacta o sin distinguir mayúsculas y minúsculas; 42 incluyen una consulta de comprobación cuyo resultado está fijado en el catálogo. Los ejercicios indican las columnas esperadas, si el orden de las filas importa, una solución de referencia por motor y las filas esperadas exactas. Las 12 páginas en quizzes/ y exercises/ se generan a partir del catálogo y deben coincidir con él byte a byte. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, las rutas, las dependencias y el inventario Extended; las preguntas técnicas y los simulacros siguen planificados. El cierre del Sprint 14 se registra aquí. Sin cambios en release ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`python -m scripts.assessment_catalog` valida el catálogo contra su esquema y el manifiesto (secuencia de IDs, presupuesto por seniority, entrada, fuentes publicadas, reglas de respuesta y opciones, todos los formatos de quiz en cada nivel, comprobación de texto igual a la primera respuesta aceptada, una sentencia por solución, ancho de las filas) y comprueba que cada página generada está actualizada. `scripts/m13_smoke.py` ejecuta las 42 comprobaciones de quiz y las 30 soluciones de referencia de los ejercicios con el ejecutor de casos compartido sobre una copia nueva del dataset, en SQLite y PostgreSQL; tres ejercicios usan una solución distinta por motor. Los ejercicios sin orden se comparan mediante un ORDER BY externo sobre todas las columnas. Las respuestas de opción, verdadero o falso y texto sin comprobación se revisan a mano. Los resultados son evidencia para las versiones de motor indicadas, no una certificación de compatibilidad; las puntuaciones son autoevaluación, no certificación.

## Criterios de aceptación

- [x] AC-15.01 · Cierre del Sprint 14 registrado
- [x] AC-15.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-15.03 · Catálogo y esquema 1.0.0 con 160 quizzes y 30 ejercicios
- [x] AC-15.04 · IDs estables, formatos, dificultad y seniority recomendado en cada registro
- [x] AC-15.05 · 122 IDs, rutas y dependencias preservados; 4 entradas planificadas
- [x] AC-15.06 · Comprobaciones de quiz y soluciones de ejercicios verificadas en ambos motores con resultados exactos
- [x] AC-15.07 · Las respuestas explican cada respuesta; las reglas de texto son explícitas
- [x] AC-15.08 · 12 páginas generadas idénticas al catálogo en los tres idiomas
- [x] AC-15.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-15.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-15.11 · Squash autorizado y cierre post-merge

Sprint 15 cerrado, 11/11 aceptados. 2026-12-15 · main `560bb6bf46ac1c56fda0823edfaa98680c955bfe` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7735055364) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49539881355).
