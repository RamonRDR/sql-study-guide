# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, pública, MIT, guide ID `sql-study-guide`. El estudiante puede modelar un esquema relacional, crearlo con restricciones de integridad, consultar, agregar y combinar datos, usar subconsultas, CTEs y window functions, modificar datos dentro de transacciones, leer planes de ejecución y elegir índices, y acceder a datos de forma segura desde una aplicación con consultas parametrizadas y menor privilegio. Evidencia para la ruta Junior Python Backend: persistencia relacional con integridad y consultas útiles para el proyecto de inventario. SQLite 3.35+ es principal y PostgreSQL 16+ secundario; el SQL estándar es la base conceptual. Sin simulador en el navegador, SQL del estudiante ejecutado en servidor, corrección ni entrevistador por IA, servicio de pago, Docker, Python, Git ni Terminal obligatorios, ni modificaciones a las guías existentes.

Arquitectura: Markdown localizado es la fuente de aprendizaje; un manifest estructurado (Sprint 01D) describe IDs estables `mNN.slug-semantico`, orden, objetivos y prerrequisitos bajo los [contratos](contracts/README.es.md) preliminares. Un dataset ficticio y determinista de inventario, el catálogo canónico de referencia SQL (unas 100 operaciones lógicas en 12 categorías), bancos de evaluación, schemas y validadores evolucionan en sprints propios. Los ejercicios se corrigen por comparación determinista de resultados en bases desechables; el orden solo importa cuando la sentencia lo define. Consumidor confiable independiente, versiones exactas y lock externo en el Sprint 18; rechazar rutas inseguras, contenido faltante/extra/modificado, claves JSON duplicadas, symlinks/submódulos, versiones no soportadas, IDs inválidos y referencias rotas. Nunca ejecutar código del snapshot; staging, validación y activación solo de pins aprobados; conservar el pin anterior y probar el rollback. Marcar compatibilidad no verificada y distinguir evidencias por motor, versión y sistema operativo.

Extended: 160 quizzes (64/64/32), 30 ejercicios SQL (12/12/6), 60 preguntas técnicas (24/24/12), 8 proyectos (3/3/2), 3 simulacros (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior. 253 registros de evaluación más 8 proyectos; idiomas y variantes de dialecto no multiplican los conteos. Dificultad y seniority recomendado son distintos.

## Currículo planificado

- M00 Primeros pasos y fundamentos: 8
- M01 Modelo relacional y tipos de datos: 8
- M02 Consultas en una tabla: 10
- M03 Agregación y agrupamiento: 7
- M04 Joins y operaciones de conjunto: 9
- M05 Subconsultas, CTEs y window functions: 10
- M06 Definición de datos e integridad: 9
- M07 Modificación de datos y transacciones: 9
- M08 Modelado de datos y normalización: 8
- M09 Rendimiento e índices: 8
- M10 Seguridad e integración con aplicaciones: 8
- M11 Proyectos prácticos: 8
- M12 Referencia SQL: 12
- M13 Práctica y entrevistas técnicas: 8

Total: 122 entradas planificadas (94 lecciones, 8 proyectos, 12 categorías de referencia, 8 capítulos de evaluación), no completadas.

## Proyectos prácticos

- Junior: Inventory Catalog Database
- Junior: Sales & Stock Reports
- Junior: Data Cleanup & Validation
- Mid-level: Order Processing with Transactions
- Mid-level: Analytics with Window Functions
- Mid-level: Schema Migration & Refactoring
- Senior: Query Performance Tuning
- Senior: Secure Data Access Layer

Todos los proyectos usan el dataset ficticio de inventario y requieren instrucciones, resultados esperados, validación y rúbrica.
