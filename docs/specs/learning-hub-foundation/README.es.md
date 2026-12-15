# Sprint 18 · Fundación Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md) · [Contrato de integración](integration-contract.es.md) · [Handoff](handoff.es.md)

Alcance: una fundación del lado de la guía para un futuro consumidor del Learning Hub, sin cambiar ningún otro repositorio. Añade un lock de revisión externo (schemas/revision-lock.schema.json 1.0.0), un lock de referencia que fija el commit de cierre del Sprint 17 (tests/fixtures/learning-hub/reference-lock.json), un consumidor de referencia offline y de solo lectura (scripts/learning_hub_consumer.py) con sus pruebas, y el contrato de integración y el handoff localizados en este directorio. El job de calidad del CI hace checkout del historial completo para que el commit fijado esté presente y ejecuta el consumidor contra el lock de referencia. El lock de referencia es un fixture, no un lock activo de registro ni de sitio: el registro del Learning Hub hoy solo lista los adaptadores python y git, y añadir esta guía ahí, una release, una etiqueta, enlaces recíprocos o cualquier sitio o runtime requieren aprobación aparte. El contenido del currículo, los catálogos, los esquemas, el contrato 0.2.0 y el dataset v1.0.0 no cambian. El cierre del Sprint 17 se registra aquí.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

tests/test_learning_hub_consumer.py ejecuta el consumidor en este repositorio y en un clon nuevo con el lock de referencia real, y en commits sintéticos construidos con plumbing de Git en un clon temporal: locks inválidos (campos ausentes o extra, IDs abreviados o en mayúsculas, versiones no admitidas, rutas de blob erróneas, claves duplicadas, JSON inválido, constantes no finitas, tamaño excesivo, anidamiento profundo), fallos de objeto (commit ausente, tree en lugar de commit, tree mezclado, cabeceras de commit malformadas), trees inseguros (symlink, modo ejecutable, colisión de mayúsculas, nombres inseguros o no ASCII, un nombre reservado de Windows, un blob demasiado grande, un archivo fijado ausente, y directorios vacíos con nombre inseguro, reservado, en colisión o demasiado profundo) y fallos de contenido (una página generada desactualizada, un catálogo sin las páginas regeneradas, un esquema cambiado, divergencia de versión, un enlace local roto, UTF-8 inválido, una página publicada eliminada, un manifest con anidamiento profundo). Los enlaces a la raíz del snapshot (`.` y `./`) siguen siendo válidos. Una selección local a la prueba muestra el rollback: un candidato inválido conserva el lock aprobado, un candidato sintético válido solo se selecciona tras el PASS y volver a seleccionar el lock aprobado lo restaura. Los objetos, refs y el árbol de trabajo del repositorio no cambian con una ejecución. Esto prueba las comprobaciones del consumidor en casos fijos; no es un sandbox contra código hostil, una verificación de firma ni un rollback de producción.

## Criterios de aceptación

- [x] AC-18.01 · Cierre del Sprint 17 registrado
- [x] AC-18.02 · Especificación, contrato de integración y handoff trilingües
- [x] AC-18.03 · Esquema del lock de revisión 1.0.0 con forma estricta, versiones exactas y 12 rutas fijadas
- [x] AC-18.04 · El lock de referencia fija el commit y el tree de cierre del Sprint 17; no es activo ni autorreferente
- [x] AC-18.05 · Consumidor offline y de solo lectura: esquemas de confianza, identidad de objetos en bruto, sin fetch, checkout, replacement ni ejecución
- [x] AC-18.06 · Comprobaciones del tree completo: solo archivos regulares, rutas seguras sin colisión y límites de tamaño
- [x] AC-18.07 · Validadores de confianza y páginas generadas byte a byte en memoria; enlaces locales resueltos
- [x] AC-18.08 · Pruebas negativas discriminantes, repositorio que no cambia y rollback local a la prueba
- [x] AC-18.09 · Currículo, catálogos, esquemas y otros repositorios sin cambios; sin registro, release ni etiqueta
- [x] AC-18.10 · Tres runners y job PostgreSQL aprobados con logs reales; Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-18.11 · Squash autorizado y cierre post-merge

Sprint 18 cerrado, 11/11 aceptados. 2026-12-15 · main `4d83a4988cc883602226e7c4afc22adcc441784d` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7740197646) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49574316155).
