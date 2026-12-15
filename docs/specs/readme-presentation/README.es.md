# Sprint 21 · README y presentación del repositorio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la presentación del README del repositorio en tres idiomas, siguiendo el patrón de Git Study Guide que eligió el mantenedor. Los README en inglés, portugués y español abren con un bloque centrado: título, lema, el banner aprobado, badges de idioma, el bloque del Learning Hub con los badges Learning Hub, Estudia Python, Estudia Git y Estudia SQL (SQL marcado como guía actual), los enlaces públicos del mantenedor y badges técnicos de un snapshot de CI verificado. Debajo vienen la introducción, cómo estudiar, prerrequisitos, una tabla de ruta de aprendizaje generada a partir del manifest, el estado actual, la identidad visual y la lista de recursos. Los tres badges de idioma se copian byte a byte de Git Study Guide v1.0.0. Para comprobar estos bloques, el QA final ahora sigue enlaces e imágenes HTML simples (una etiqueta a con href y title opcional, una etiqueta img con src, alt, width y height) exactamente como enlaces e imágenes Markdown, y sigue rechazando cualquier otra forma de enlace o imagen HTML. En la paridad de estructura, las variantes localizadas de un asset (nombre-en, nombre-pt-br, nombre-es) y el README de la raíz o de docs/localized/ de otro repositorio de GitHub cuentan como un solo destino, y una página localizada debe usar su propia variante de un asset localizado. El validador bootstrap también lee destinos de enlaces e imágenes HTML, y acepta un título que abre dentro de un bloque centrado. Subir la imagen de vista previa social es una configuración del repositorio que solo el mantenedor puede cambiar; se hace después del merge. El cierre del Sprint 20 se registra aquí.

Secuencia: especificación → elección de diseño → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge → subida de la vista previa social por el mantenedor. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

Los tres README pasan el validador bootstrap y el QA final: misma estructura, mismos destinos de enlaces locales, mismos enlaces externos tras la regla de variantes y mismas imágenes tras la regla de variantes. tests/test_final_qa.py arma un bloque de presentación trilingüe sintético y debe señalar una página localizada que usa el badge de otro idioma, una imagen cambiada o ausente, un enlace a otro repositorio externo, una página localizada que enlaza a una página en inglés, un destino de enlace local cambiado y un ancla ausente dentro de enlaces HTML, y debe rechazar enlaces HTML con otros atributos o comillas simples e imágenes con manejador de eventos, sin src o con dos atributos src. tests/test_bootstrap.py comprueba los destinos de enlaces leídos de Markdown y HTML y la regla del título. Cada regla nueva también se quitó una vez para confirmar que una prueba falla. Los números de los badges son un snapshot de una ejecución de CI nombrada, no métricas en vivo. Renderizadores, catálogos, esquemas, el manifest, el contrato 0.2.0, el dataset v1.0.0 y el lock de referencia no cambian, así que el consumidor del Learning Hub sigue devolviendo PASS. La renderización del propio GitHub de los README se inspecciona en la rama publicada; estas comprobaciones no sustituyen esa mirada.

## Criterios de aceptación

- [x] AC-21.01 · Cierre del Sprint 20 registrado
- [x] AC-21.02 · Especificación trilingüe
- [x] AC-21.03 · Diseño elegido por el mantenedor: el patrón de Git Study Guide
- [x] AC-21.04 · Tres README con banner, badges de idioma, bloque del Learning Hub, enlaces del mantenedor y badges técnicos
- [x] AC-21.05 · Ruta de aprendizaje generada a partir del manifest; los números coinciden con los catálogos
- [x] AC-21.06 · Badges de idioma copiados byte a byte de una versión publicada
- [x] AC-21.07 · El QA final sigue enlaces e imágenes HTML simples y rechaza otras formas, con las reglas de variantes localizadas
- [x] AC-21.08 · Pruebas discriminantes para cada regla nueva; el repositorio pasa
- [x] AC-21.09 · Renderizadores, catálogos y el lock de referencia sin cambios y el consumidor sigue pasando
- [x] AC-21.10 · Tres runners y job PostgreSQL aprobados con logs reales; Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-21.11 · Squash autorizado, cierre post-merge y vista previa social subida por el mantenedor

Sprint 21 cerrado, 11/11 aceptados. 2026-12-15 · main `8ed72d164dbbbb44e26b0f0943d4c7becd8f77f2` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7747617812) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479).
