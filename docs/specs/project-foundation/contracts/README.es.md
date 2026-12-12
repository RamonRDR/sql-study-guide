# Contratos preliminares de la fundación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Estado: 0.1.0 propuesto en el Sprint 01D (PR #2); aceptado solo después de revisión, auditoría y squash autorizado. Sin integración activa.

## 1. Manifest del currículo
Inventario planificado canónico: [manifest](../../../../curriculum/manifest.json) y [schema](../../../../schemas/curriculum-manifest.schema.json). IDs de módulo M00–M13, IDs estables de entrada `mNN.slug-semantico` (reemplaza el formato `SQL-Mnn-nn` esbozado en el discovery del Sprint 00), órdenes explícitos desde uno. Los IDs son independientes de los títulos traducidos; cambiar un ID exige una migración revisada. El orden de las entradas es de navegación, no una afirmación de que toda entrada anterior sea obligatoria. Los prerrequisitos de módulo son dependencias mínimas; los de las entradas son IDs anteriores explícitos, pueden cruzar módulos y no pueden formar ciclos. Títulos y listas de objetivos exigen en, pt-BR y es. Dificultad y seniority recomendada son campos independientes. 14 módulos, 122 entradas: 94 lecciones (M00–M10), 8 proyectos (M11), 12 categorías de referencia (M12), 8 entradas de evaluación (M13). Las rutas planificadas están reservadas, no son documentos existentes; el 01D no entrega placeholders ni lecciones. El schema 0.1.0 solo acepta el estado planificado; se requiere una evolución revisada antes de materializar lecciones.

## 2. Localización
Una entrada semántica, tres rutas reservadas; idiomas y dialectos SQL no multiplican los conteos. El inglés es canónico para identificadores estructurales, no sustituye el contenido traducido. Preservar significado y orden, usar títulos y objetivos propios de cada idioma y verificar los archivos reales antes de marcarlos como disponibles. Las rutas son relativas, canónicas y POSIX. Se exigen títulos no vacíos y la misma cantidad de objetivos en todos los idiomas; la equivalencia semántica aún requiere revisión humana. Se rechazan colisiones sin distinguir mayúsculas, conflictos de prefijo archivo/directorio y nombres reservados de Windows. Sin enlaces privados de Drive en archivos públicos.

## 3. Referencia SQL
12 categorías de referencia con un presupuesto provisional de 100 operaciones lógicas (12, 8, 10, 8, 10, 6, 8, 10, 6, 10, 6, 6); el presupuesto es planificación, no 100 operaciones implementadas. Los registros futuros usarán IDs estables de intención con variantes de SQL estándar, SQLite y PostgreSQL, sintaxis, parámetros, efectos, forma del resultado, errores, notas de seguridad y evidencia de compatibilidad. El comportamiento no soportado o divergente entre dialectos se declara explícitamente; una sintaxis parecida no basta para afirmar equivalencia. Los IDs concretos de operaciones quedan para el sprint de referencia.

## 4. Evaluación
Inventario Extended: quizzes 64/64/32, ejercicios SQL 12/12/6, preguntas técnicas 24/24/12, proyectos 3/3/2, simulacros 1/1/1 de 30/45/60 minutos, en el orden Junior/Mid-level/Senior. 253 registros de evaluación más ocho proyectos, distintos de las ocho entradas de navegación de evaluación. Los ejercicios se corregirán por comparación determinista de resultados en bases desechables; el orden de las filas solo importa cuando el enunciado define `ORDER BY`. Bancos, tareas y rúbricas son entregas futuras.

## 5. Dataset de práctica
Un único dataset de inventario, ficticio y determinista (categorías, proveedores, productos, almacenes, movimientos, clientes, pedidos e ítems), presentado en `m00.inventory-dataset`. Sin personas, empresas, datos personales ni credenciales reales. Los scripts de schema y carga deben ejecutarse desde cero en un archivo SQLite vacío o una base en memoria y en una base PostgreSQL desechable, ser idempotentes por recreación y producir resultados idénticos en ambos motores cuando la lección afirme portabilidad. El DDL concreto, el tamaño de la carga y los checksums quedan para el sprint del dataset.

## 6. Compatibilidad
SQLite 3.35 o superior es principal; PostgreSQL 16 o superior es secundario. La evidencia de smoke registra SO, Python, versión del motor, ejecutable y las sentencias fijas exactas. El CI ejecuta SQLite en Ubuntu, Windows y macOS; PostgreSQL en Ubuntu contra un contenedor de servicio 16.x fijado por digest con verificación exacta de la versión major (`SQL_GUIDE_EXPECT_PG_MAJOR`), además del servidor preinstalado del runner como dato adicional de una versión más nueva. Una etiqueta de runner o una sonda de versión no certifica todas las funciones; las combinaciones no probadas siguen sin verificar.

## 7. Límites de ejecución
Practicar localmente en bases desechables con datos ficticios; sin permisos elevados obligatorios, credenciales reales, servicio de pago, Docker, SQL del estudiante ejecutado en servidor, simulador en el navegador, corrección ni entrevistador por IA. Python, Git y Terminal no son prerrequisitos del estudiante. Los validadores de mantenedor usan solo la biblioteca estándar de Python y ejecutan sentencias fijas. El evaluador del schema del currículo implementa solo su subconjunto documentado de palabras clave y falla de forma cerrada ante palabras clave desconocidas. No se afirma un escaneo completo de secretos ni una certificación de seguridad.

## 8. Integración con el Learning Hub
Consumidor confiable independiente, contrato versionado y pin/lock exacto aprobado; staging y rechazo de IDs inválidos, claves JSON duplicadas, rutas inseguras, symlinks/submódulos, contenido faltante/extra/modificado, versiones no soportadas y referencias rotas. Nunca ejecutar código de un snapshot. Conservar el último pin aceptado y probar el rollback. Schema final, consumidor, lock por hash y activación pertenecen al Sprint 18 o posterior; aquí no hay cambios en el registry, otras guías, el sitio ni releases.

## Verificación
Los tres jobs de runner añaden el paso de contrato del currículo y todas las pruebas; el job PostgreSQL añade el smoke 16.x fijado. Los fixtures negativos son casos sintéticos de mutación, no currículo publicado. Revisión en el HEAD exacto, auditoría separada, autorización explícita de squash, verificación post-merge. Ningún cierre sin evidencia.
