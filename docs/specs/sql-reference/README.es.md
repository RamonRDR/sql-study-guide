# Sprint 14 · Referencia SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la referencia SQL del M12, un catálogo canónico de 100 operaciones lógicas en las 12 categorías aprobadas (12, 8, 10, 8, 10, 6, 8, 10, 6, 10, 6, 6), guardado en curriculum/reference-catalog.json con su esquema 1.0.0 en schemas/reference-catalog.schema.json, siguiendo el patrón de catálogo de las otras guías del Learning Hub. Cada operación tiene un ID de intención estable, título, intención y efecto localizados, las lecciones relacionadas y tres variantes: la forma en SQL estándar (o una declaración explícita de que no se afirma una forma estándar), SQLite y PostgreSQL. Una variante de motor es verified (ejemplo y resultado esperado), documentary (sintaxis con la lección cuyas comprobaciones la cubren, o ninguna) o unsupported (con una nota). Las 36 páginas en reference/ se generan a partir del catálogo y deben coincidir con él byte a byte. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, las rutas, las dependencias, el inventario Extended y las 24 rutas reservadas restantes. El cierre del Sprint 13 se registra aquí. Sin cambios en release, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`python -m scripts.reference_catalog` valida el catálogo contra su esquema y el manifiesto (orden de las categorías, presupuesto de operaciones, IDs estables, fuentes y evidencias en lecciones publicadas, reglas de las variantes) y comprueba que cada página generada está actualizada. `scripts/m12_smoke.py` ejecuta cada variante verified con el ejecutor de casos compartido sobre una copia nueva del dataset: 89 variantes en SQLite y 91 en PostgreSQL, incluidos errores de restricción esperados. Las variantes idénticas comparten un caso. Las variantes documentary no se ejecutan: el control de transacciones lo cubren las sesiones del M07, los planes y las estadísticas las comprobaciones de plan del M09, los roles la sesión de roles del M10 y VACUUM INTO la comprobación de archivo del M10; pg_dump solo se documenta. Los resultados son evidencia para las versiones de motor indicadas, no una certificación de compatibilidad.

## Criterios de aceptación

- [ ] AC-14.01 · Cierre del Sprint 13 registrado
- [ ] AC-14.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-14.03 · Catálogo y esquema 1.0.0 con 100 operaciones en 12 categorías
- [ ] AC-14.04 · Variantes estándar, SQLite y PostgreSQL con estado explícito en cada operación
- [ ] AC-14.05 · 122 IDs, rutas y dependencias preservados; 8 entradas planificadas
- [ ] AC-14.06 · Variantes verified comprobadas en ambos motores con resultados exactos
- [ ] AC-14.07 · Las variantes documentary y unsupported indican su evidencia o una nota
- [ ] AC-14.08 · 36 páginas generadas idénticas al catálogo en los tres idiomas
- [ ] AC-14.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [ ] AC-14.10 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-14.11 · Squash autorizado y cierre post-merge
