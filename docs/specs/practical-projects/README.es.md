# Sprint 13 · Proyectos prácticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: los ocho proyectos prácticos del M11 (24 documentos Markdown en projects/): base de catálogo de inventario, informes de ventas e inventario, limpieza y validación de datos, procesamiento de pedidos con transacciones, análisis con window functions, migración y refactorización de esquema, optimización del rendimiento de consultas y una capa segura de acceso a datos. Cada proyecto tiene escenario, tareas, resultados esperados, validación, solución de referencia y rúbrica con pesos, como exige la especificación de la fundación. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, las seniorities (3 Junior, 3 Mid-level, 2 Senior), el inventario Extended y las 60 rutas reservadas restantes. Los proyectos crean solo sus propias tablas, eliminadas primero, y usan datos ficticios con dominios de ejemplo reservados. El cierre del Sprint 12 se registra aquí. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m11_smoke.py` ejecuta todas las sentencias, scripts y archivos Python publicados en los proyectos. Las consultas de validación pasan por el ejecutor de casos compartido después de la solución de referencia, cada una sobre una copia nueva del dataset: 37 casos en ambos motores, incluidas las protecciones por restricción, la conciliación de tres totales de ingresos, la limpieza con sus rechazos, la migración sin pérdidas y su reversión, y los resultados antes y después de las consultas optimizadas. Dos comprobaciones de reinicio demuestran que el dataset puede volver a cargarse después de los pasos de limpieza que publican los proyectos. Cinco comprobaciones de plan verifican fragmentos estables, nunca costes ni tiempos. Las transacciones de pedidos se ejecutan como una sesión sobre un archivo SQLite desechable y en una sesión de psql deshecha, comprobando la fila del RETURNING, el CHECK que falla, el rollback y el stock final. La capa Python de acceso a datos se ejecuta desde una carpeta temporal con salida exacta. La sesión de roles de PostgreSQL es obligatoria en el contenedor fijado de PostgreSQL 16 y se informa como SKIP donde el rol actual no puede crear roles. Una prueba verifica la plantilla de los proyectos y cada sentencia, archivo y salida esperada en los tres idiomas. Las soluciones de los estudiantes se evalúan con las consultas de validación y las rúbricas publicadas, no en la CI.

## Criterios de aceptación

- [x] AC-13.01 · Cierre del Sprint 12 registrado
- [x] AC-13.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-13.03 · Exactamente ocho proyectos del M11, 24 archivos localizados
- [x] AC-13.04 · Escenario, tareas, resultados esperados, validación, solución de referencia y rúbrica en todo proyecto
- [x] AC-13.05 · 122 IDs, rutas, dependencias y seniorities preservados; 20 entradas planificadas
- [x] AC-13.06 · Soluciones de referencia y consultas de validación verificadas en ambos motores
- [x] AC-13.07 · Transacciones, planes, capa Python y roles verificados, con reglas de SKIP explícitas
- [x] AC-13.08 · Toda sentencia y archivo publicado presente en los tres idiomas
- [x] AC-13.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-13.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-13.11 · Squash autorizado y cierre post-merge

Sprint 13 cerrado, 11/11 aceptados. 2026-12-15 · main `0dffddb83579a6ba0b04f922dedf7d47773fee31` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723121576) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49460809656).
