# Sprint 20 · Identidad visual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: la identidad visual V1 de SQL Study Guide, siguiendo el patrón de guía de estudio del Learning Hub usado en Git Study Guide. El mantenedor eligió el símbolo (un cilindro de base de datos) y el color de acento (ámbar #F5B416) entre opciones dibujadas y aprobó el arte completo en una hoja de revisión. Añade docs/assets/learning-hub con un logo, un símbolo en las variantes oscura, clara y dos monocromáticas, un banner, una vista previa social del repositorio, una tarjeta de la guía, badges Estudia SQL en tres idiomas, exports PNG a tamaño nativo y un README de assets trilingüe. El texto son glifos Inter en contorno, así que no se necesita ninguna fuente. Nueve badges compartidos se copian byte a byte: los badges de estudio de Git y Python de Git Study Guide v1.0.0 y los badges del Learning Hub de Learning Hub v1.0.0. tests/test_visual_identity.py comprueba los assets. La colocación en el README y la configuración de la vista previa social en GitHub pertenecen al Sprint 21. Renderizadores, catálogos, esquemas, el manifest, el contrato 0.2.0, el dataset v1.0.0 y el lock de referencia no cambian. El cierre del Sprint 19 se registra aquí.

Secuencia: especificación → opciones de arte → aprobación del mantenedor → assets → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

tests/test_visual_identity.py exige el inventario exacto de assets. Cada SVG original debe leerse como SVG, tener un título accesible, un viewBox igual a su tamaño, texto en contorno y ningún script, enlace, imagen externa, estilo, manejador de eventos ni URL externa. Cada export PNG debe tener el tamaño de su SVG. Los badges compartidos deben mantener su SHA-256 fijado y pasar las mismas comprobaciones de seguridad; el badge compartido de Python usa texto vivo y se mantiene sin cambios. El símbolo debe usar el ámbar aprobado y el cian compartido, y cada badge Estudia SQL debe llevar su etiqueta localizada. Los números de la tarjeta deben coincidir con el manifest y los catálogos: 14 módulos, 100 operaciones de referencia, 8 proyectos y 160 quizzes. Un caso sintético muestra que cada comprobación de seguridad rechaza una entrada mala. El consumidor del Learning Hub sigue devolviendo PASS para el lock de referencia, porque no cambió ningún renderizador, catálogo ni esquema. Estas comprobaciones prueban inventario, seguridad y números; el aspecto lo aprobó el mantenedor en la hoja de revisión, y la renderización en GitHub de escritorio y móvil se comprueba en el Sprint 21.

## Criterios de aceptación

- [x] AC-20.01 · Cierre del Sprint 19 registrado
- [x] AC-20.02 · Especificación trilingüe
- [x] AC-20.03 · Símbolo y color de acento elegidos por el mantenedor entre opciones dibujadas
- [x] AC-20.04 · Arte completo aprobado por el mantenedor en una hoja de revisión
- [x] AC-20.05 · Logo, variantes del símbolo, banner, vista previa social, tarjeta y badges Estudia SQL en SVG con exports PNG a tamaño nativo
- [x] AC-20.06 · Badges compartidos copiados byte a byte de versiones publicadas
- [x] AC-20.07 · README de assets trilingüe con notas de licencia, fuente y marca y ningún enlace privado
- [x] AC-20.08 · Pruebas de inventario, seguridad de los SVG, tamaños, colores, etiquetas localizadas y números de los catálogos; el repositorio pasa
- [x] AC-20.09 · Renderizadores, catálogos y el lock de referencia sin cambios y el consumidor sigue pasando
- [x] AC-20.10 · Tres runners y job PostgreSQL aprobados con logs reales; Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-20.11 · Squash autorizado y cierre post-merge

Sprint 20 cerrado, 11/11 aceptados. 2026-12-15 · main `a850d0cb41a10117ed8d00bbe05f93196db20892` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7745063407) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49607403756).
