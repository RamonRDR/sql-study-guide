# Contrato de integración

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md) · [Especificación](README.es.md) · [Handoff](handoff.es.md)

## Identidad e inventario

La guía independiente con licencia MIT es canónica; el inglés es el idioma principal, con paridad en portugués y español. Contrato del manifiesto 0.2.0; catálogos de referencia, evaluaciones, entrevistas y simulacros 1.0.0; dataset v1.0.0. En la revisión fijada: 14 módulos, 122 entradas publicadas (94 lecciones, 8 proyectos, 12 categorías de referencia, 8 entradas de navegación de evaluación), 366 rutas localizadas, ninguna planificada, estado de la guía publicado. Registros de evaluación: 160 quizzes (64/64/32), 30 ejercicios SQL (12/12/6), 60 preguntas técnicas (24/24/12) y 3 simulacros (1/1/1; 30/45/60 minutos), además de 8 proyectos (3/3/2) y 100 operaciones de referencia. Los idiomas, las variantes de dialecto y las entradas de navegación no suman actividades. Un consumidor conserva los IDs nativos, el orden desde 1, los prerrequisitos, los mapas de idioma, la dificultad y el seniority recomendado como campos distintos, y los campos nativos de vínculo (entryId, sourceIds, IDs de ronda); deriva anterior y siguiente del orden del manifiesto y no inventa asociaciones.

Las respuestas de los quizzes conservan su semántica tipada exacta; los ejercicios conservan las filas esperadas exactas por motor; las preguntas técnicas puntúan C/J/V/S 0–8 y los simulacros 0–24, evaluados por una persona, con la prioridad de la seguridad. Sin certificación, promesa de respuesta oculta ni agregado de competencia.

## Lock

El lock 1.0.0 es JSON UTF-8 estricto de como máximo 32 KiB: lockVersion, guideId, una revisión y un tree completos de 40 hexadecimales en minúscula, las versiones exactas (manifiesto 0.2.0; referencias, evaluaciones, entrevistas y simulacros 1.0.0) y los IDs de blob de Git de exactamente estas doce rutas:

| Ruta |
| --- |
| `curriculum/manifest.json` |
| `curriculum/reference-catalog.json` |
| `curriculum/assessment-catalog.json` |
| `curriculum/interview-catalog.json` |
| `curriculum/mock-catalog.json` |
| `schemas/curriculum-manifest.schema.json` |
| `schemas/reference-catalog.schema.json` |
| `schemas/assessment-catalog.schema.json` |
| `schemas/interview-catalog.schema.json` |
| `schemas/mock-catalog.schema.json` |
| `dataset/inventory/schema.sql` |
| `dataset/inventory/seed.sql` |

## Frontera de confianza offline

Un lock solo se adopta después de que quien llama lo compare con el pin aprobado por separado; un lock autoconsistente no es una aprobación, y la identidad de objetos de Git no es verificación de firma. El consumidor se ejecuta desde herramientas de confianza contra un repositorio local existente. Desactiva los replacement objects, el lazy fetch, todo protocolo de transferencia, la configuración de sistema y global de Git y el fsmonitor, rechaza clones parciales y llama a Git sin shell con un timeout de 60 segundos por comando. Nunca hace checkout, fetch, escritura, importación ni ejecución de contenido del snapshot. Lee el commit y el tree por su ID completo, lista el tree recursivo completo, incluida cada entrada de directorio, y acepta solo directorios y blobs 100644 con rutas ASCII de letras, dígitos, punto, guion y guion bajo, de como máximo 240 caracteres y 16 niveles, sin segmentos de punto, sin nombres reservados de Windows y sin colisiones de mayúsculas ni de archivo y directorio, dentro de 2.048 entradas (archivos y directorios), 4 MiB por blob y 32 MiB en total. Cada blob se lee por su ID completo y se recalcula su hash de Git.

## Validación

Los cinco esquemas del snapshot deben ser idénticos byte a byte a los esquemas de las herramientas de confianza. Después, los validadores de confianza se ejecutan en memoria: el manifiesto con sus páginas publicadas, los cuatro catálogos con sus páginas generadas byte a byte y cada enlace Markdown local resuelto contra el inventario exacto del snapshot; los enlaces externos no se buscan. Una ejecución devuelve PASS (salida 0) o HOLD (salida 1) con una categoría fija, lock, objects, tree o content, y nunca imprime rutas, errores ni salida de procesos en bruto; los errores de uso salen con 2. Cuando las herramientas de confianza cambian un renderizador o un esquema, el lock de referencia debe pasar a una revisión producida por esas herramientas.

## Responsabilidades y límites

El registro en RamonRDR/learning-hub hoy solo lista los adaptadores python y git; un adaptador sql es un cambio futuro, revisado por separado, que debe mapear estos tipos explícitamente, incluidos reference-category y el tipo de ejercicio SQL. El futuro registro o sitio se encarga de la activación, la sanitización, el renderizado, la alternativa accesible y el progreso por ID estable y revisión, sin solicitudes a GitHub por visitante ni shell en el servidor. Este sprint no activa ninguna entrada de registro, release, etiqueta, llamada a la acción, ruta profesional, sitio, runtime ni corrector.
