# Sprint 17 · Simulacros de entrevista

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: los tres simulacros de entrevista del M13, Junior (30 minutos), Mid-level (45) y Senior (60), guardados en curriculum/mock-catalog.json con su esquema 1.0.0 en schemas/mock-catalog.schema.json, siguiendo el patrón de catálogo de simulacros de las otras guías del Learning Hub. Cada simulacro tiene un ID estable (MJ01, MM01, MS01), dificultad, seniority recomendado, objetivo y escenario localizados, y una agenda de apertura, tres rondas cronometradas y cierre que suma su duración. Cada ronda tiene un ID estable, fuentes en lecciones o proyectos publicados, una pregunta, una profundización, una respuesta modelo, una respuesta esperada a la profundización, un ancla de evaluación para cada dimensión de la rúbrica (C corrección técnica, J justificación y compromisos, V verificación y evidencia, S seguridad y comunicación) y errores comunes. Una persona puntúa cada ronda de 0 a 8 y la sesión de 0 a 24: 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente, y una propuesta críticamente insegura hace insuficiente la sesión sea cual sea la puntuación. Las nueve páginas en interviews/mocks/ se generan a partir del catálogo y deben coincidir con él byte a byte. Con los simulacros, las 122 entradas del manifiesto quedan publicadas y el estado de la guía pasa a publicado; es un estado del currículo, no una release. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, las rutas, las dependencias y el inventario Extended. El cierre del Sprint 16 se registra aquí. Sin cambios en release, tag ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`python -m scripts.mock_catalog` valida el catálogo contra su esquema y el manifiesto (un simulacro por nivel con la duración del inventario y la dificultad de la entrada, IDs y orden de las rondas, minutos de la agenda que suman la duración, fuentes publicadas, las cuatro anclas, al menos un error común, títulos de ronda únicos, una respuesta modelo distinta de la pregunta, la aritmética de la rúbrica) y comprueba que cada página generada está actualizada. Los simulacros son abiertos y los evalúa una persona, así que no se ejecuta SQL para ellos; los hechos de SQL de las respuestas modelo se apoyan en comportamientos ya verificados por las comprobaciones del M00 al M12 y en hechos del dataset comprobados con el seed. El contenido se revisó a mano en cuanto a precisión técnica y práctica segura. Las puntuaciones son autoevaluación o práctica de entrevista, no una nota automática, una certificación ni una promesa de contratación.

## Criterios de aceptación

- [x] AC-17.01 · Cierre del Sprint 16 registrado
- [x] AC-17.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-17.03 · Catálogo y esquema 1.0.0 con 3 simulacros cronometrados
- [x] AC-17.04 · IDs estables, dificultad, seniority recomendado y agendas de 30/45/60 minutos
- [x] AC-17.05 · 122 IDs, rutas y dependencias preservados; todas las entradas publicadas
- [x] AC-17.06 · Tres rondas por simulacro con preguntas, profundizaciones, respuestas modelo, anclas C/J/V/S y errores comunes
- [x] AC-17.07 · Rúbrica de la sesión con umbrales y veto crítico de seguridad explícitos
- [x] AC-17.08 · 9 páginas generadas idénticas al catálogo en los tres idiomas
- [x] AC-17.09 · Tres runners y job PostgreSQL aprobados con logs reales
- [x] AC-17.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-17.11 · Squash autorizado y cierre post-merge

Sprint 17 cerrado, 11/11 aceptados. 2026-12-15 · main `711f4c9cb4dfdfb12d079996c107b9077f29d63d` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738637271) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49563300611).
