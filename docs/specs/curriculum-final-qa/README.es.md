# Sprint 19 · QA final del currículo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: una pasada final de calidad sobre todo el currículo publicado, sin contenido nuevo. Añade `scripts/final_qa.py`, sus pruebas y un paso de CI. Cada página Markdown rastreada se comprueba en paridad de idiomas: una página en inglés tiene sus páginas en portugués y español, y los archivos comunitarios de la raíz se localizan en docs/localized/; las dos plantillas de GitHub en .github/ quedan exentas porque GitHub las lee solo en inglés. Cada ancla local de título debe resolverse, para títulos ATX con hasta tres espacios de sangría y para títulos setext. Fuera del código (incluidos los fragmentos de código en línea), se rechaza cualquier sintaxis de enlace distinta de los enlaces en línea simples y las imágenes en línea sin título, porque las comprobaciones de enlaces no podrían seguirla: enlaces con título, por referencia, entre signos de menor y mayor o en varias líneas, definiciones de referencia, autolinks y enlaces HTML en bruto, y las imágenes locales deben ser archivos rastreados. Una página localizada debe enlazar a la versión en el mismo idioma de otra página; los selectores de idioma son la excepción. Cada página trilingüe debe conservar la estructura del inglés: niveles de título, bloques de código byte a byte (solo se traduce el marcador de resultado vacío de un bloque de resultado en texto), filas de tabla, elementos de lista, destinos de enlaces locales, enlaces externos e imágenes; las cercas cuentan como código con cualquier sangría. Una revisión manual comparó el inventario declarado con el manifest y los catálogos. Una corrección de consistencia: la página PT/ES del proyecto de migración de esquema usa ahora el mismo marcador localizado de resultado vacío que las páginas generadas de ejercicios. Los renderizadores, catálogos, esquemas, el manifest, el contrato 0.2.0, el dataset v1.0.0 y el lock de referencia no cambian. El cierre del Sprint 18 se registra aquí.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`python -m scripts.final_qa` comprueba los 506 archivos Markdown rastreados. tests/test_final_qa.py lo ejecuta en este repositorio y en un pequeño árbol trilingüe sintético. Deben señalarse: un idioma ausente, un ancla ausente o de título repetido, un ancla a otra página y una página localizada que enlaza a la versión en inglés de otra página. También deben señalarse un cambio en cualquiera de las siete claves de estructura en un solo idioma, un marcador de resultado vacío en el idioma equivocado, sin traducir o fuera de un bloque de resultado en texto, un ejemplo SQL cambiado dentro de una cerca sangrada, una forma de enlace no admitida y una imagen ausente o cambiada; el código dentro de cercas se ignora para enlaces y títulos. La revisión manual constató que el inventario declarado en el README, el ADR y los objetivos de las páginas coincide con el manifest y los catálogos: 14 módulos, 122 entradas, 100 operaciones de referencia, 160 quizzes, 30 ejercicios, 60 preguntas técnicas, 3 simulacros y 8 proyectos, con 253 registros de evaluación. También constató que todo enlace con fragmento apunta a páginas externas de cierre o CI, así que todavía no se usa ninguna ancla interna; la comprobación de anclas protege el contenido futuro. El consumidor del Learning Hub sigue devolviendo PASS para el lock de referencia, porque no cambió ningún renderizador, catálogo ni esquema. Estas comprobaciones prueban estructura y enlaces en casos fijos; no sustituyen a una persona que lea para comprobar el sentido o la calidad de la traducción.

## Criterios de aceptación

- [ ] AC-19.01 · Cierre del Sprint 18 registrado
- [ ] AC-19.02 · Especificación trilingüe
- [ ] AC-19.03 · Paridad de idiomas para cada página Markdown rastreada, con exenciones documentadas
- [ ] AC-19.04 · Las anclas de título se resuelven y las páginas localizadas enlazan a páginas del mismo idioma
- [ ] AC-19.05 · Paridad estructural: niveles de título, código idéntico, tablas, listas y enlaces
- [ ] AC-19.06 · El inventario declarado coincide con el manifest y los catálogos
- [ ] AC-19.07 · Corrección de consistencia limitada al marcador de resultado vacío de la página del proyecto; renderizadores, catálogos y el lock de referencia sin cambios y el consumidor sigue pasando
- [ ] AC-19.08 · Pruebas sintéticas discriminantes para cada comprobación; el repositorio pasa
- [ ] AC-19.09 · El handoff documenta cómo los cambios de herramientas afectan a pines antiguos
- [ ] AC-19.10 · Tres runners y job PostgreSQL aprobados con logs reales; Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-19.11 · Squash autorizado y cierre post-merge
