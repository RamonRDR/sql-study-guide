# Sprint 16 · Entrevistas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las preguntas de entrevista técnica del M13, 60 preguntas abiertas (24 Junior, 24 Mid-level, 12 Senior) guardadas en curriculum/interview-catalog.json con su esquema 1.0.0 en schemas/interview-catalog.schema.json, siguiendo el patrón de catálogo de entrevistas de las otras guías del Learning Hub. Cada registro tiene un ID estable (TJ01–TS12), dificultad, seniority recomendado, título, pregunta y respuesta modelo localizados, un ancla de evaluación para cada dimensión de la rúbrica (C corrección técnica, J justificación y compromisos, V verificación y evidencia, S seguridad y comunicación), errores comunes y una profundización, y cita lecciones o proyectos publicados. Las respuestas las evalúa una persona: 0–2 puntos por dimensión, 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente, y una recomendación insegura prevalece sobre la puntuación. Las tres páginas en interviews/questions/ se generan a partir del catálogo y deben coincidir con él byte a byte. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, las rutas, las dependencias y el inventario Extended; los tres simulacros siguen planificados. El cierre del Sprint 15 se registra aquí. Sin cambios en release ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`python -m scripts.interview_catalog` valida el catálogo contra su esquema y el manifiesto (secuencia de IDs, presupuesto por seniority, fuentes publicadas, las cuatro anclas, al menos un error común, títulos únicos, una respuesta modelo distinta de la pregunta, la rúbrica fija) y comprueba que cada página generada está actualizada. Las preguntas son abiertas y las evalúa una persona, así que no se ejecuta SQL para ellas; los hechos de SQL de las respuestas modelo se apoyan en comportamientos ya verificados por las comprobaciones del M00 al M12. El contenido se revisó a mano en cuanto a precisión técnica y práctica segura. Las puntuaciones son autoevaluación o práctica de entrevista, no una nota automática, una certificación ni una promesa de contratación.

## Criterios de aceptación

- [x] AC-16.01 · Cierre del Sprint 15 registrado
- [x] AC-16.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-16.03 · Catálogo y esquema 1.0.0 con 60 preguntas técnicas
- [x] AC-16.04 · IDs estables, dificultad y seniority recomendado en cada pregunta
- [x] AC-16.05 · 122 IDs, rutas y dependencias preservados; 3 entradas planificadas
- [x] AC-16.06 · Respuestas modelo, anclas C/J/V/S, errores comunes y profundizaciones en cada pregunta
- [x] AC-16.07 · Rúbrica humana con umbrales y prioridad de la seguridad explícitos
- [x] AC-16.08 · 3 páginas generadas idénticas al catálogo en los tres idiomas
- [x] AC-16.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-16.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-16.11 · Squash autorizado y cierre post-merge

Sprint 16 cerrado, 11/11 aceptados. 2026-12-15 · main `497f09937a209e6aa256cd860d6b4d6af043e3ee` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737756939) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49557206529).
