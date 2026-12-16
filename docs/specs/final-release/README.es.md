# Sprint 22 · Release final v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la preparación de la release v1.0.0, sin nuevo contenido de aprendizaje. El changelog en los tres idiomas convierte su sección sin publicar en una sección 1.0.0 con un resumen y conserva las líneas de los sprints como historial de desarrollo. Las notas de la release en los tres idiomas en docs/releases describen qué incluye, cómo empezar, las evidencias de verificación, las limitaciones y las otras guías del Learning Hub. Los tres README ahora muestran SQL Study Guide 1.0, enlazan las notas de la release y la página de Releases, y usan la run post-merge del Sprint 21 como snapshot de calidad. La tag v1.0.0 y la release en GitHub se crean en el commit de squash solo después del merge, cuando el CI post-merge pasa y con una autorización separada del mantenedor; la tag nunca se mueve después. La integración con los otros repositorios y cualquier actualización del lock de referencia necesitan otra aprobación separada. Renderizadores, catálogos, esquemas, el manifest, el contrato 0.2.0, el dataset v1.0.0 y el lock de referencia no cambian. El cierre del Sprint 21 se registra aquí, incluida la subida de la vista previa social confirmada por el mantenedor.

Secuencia: especificación → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → CI post-merge → tag y release autorizadas → cierre. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

El validador bootstrap y el QA final deben pasar en el changelog, las notas de la release y los README: paridad de idiomas, misma estructura, enlaces en el mismo idioma y enlaces locales que funcionan. Los números de las notas de la release y de los README coinciden con el manifest y los catálogos, y los números del snapshot de calidad son los de la run nombrada. Las pruebas, los validadores y el consumidor siguen pasando, porque no cambió ninguna herramienta, renderizador, catálogo ni esquema. La release se comprueba cuando ya existe: la tag apunta al commit de squash, la release no es borrador ni pre-release, y sus notas coinciden con docs/releases/v1.0.0.md. La confirmación del mantenedor sobre la subida de la vista previa social se registra tal como se dio; la API REST usada aquí no puede leer esa configuración.

## Criterios de aceptación

- [x] AC-22.01 · Cierre del Sprint 21 registrado, con la subida de la vista previa social
- [x] AC-22.02 · Especificación trilingüe
- [x] AC-22.03 · Sección 1.0.0 del changelog en los tres idiomas, conservando el historial de desarrollo
- [x] AC-22.04 · Notas de la release en los tres idiomas con contenido, inicio, evidencias y limitaciones
- [x] AC-22.05 · Los README muestran 1.0, enlazan las notas de la release y usan un snapshot verificado
- [x] AC-22.06 · Los números coinciden con el manifest y los catálogos
- [x] AC-22.07 · Herramientas, renderizadores, catálogos y el lock de referencia sin cambios y el consumidor sigue pasando
- [x] AC-22.08 · Tres runners y job PostgreSQL aprobados con logs reales; Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-22.09 · Squash autorizado y CI post-merge
- [x] AC-22.10 · Tag v1.0.0 autorizada en el commit de squash y una release publicada en GitHub con estas notas
- [x] AC-22.11 · Cierre post-release; integración entre repositorios dejada para una aprobación separada

Sprint 22 cerrado, 11/11 aceptados. 2026-12-16 · main `522f7b6f446b78f61dfd81a26ea3bab5880f6bab` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7756230655) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49642239592).
