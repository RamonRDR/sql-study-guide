# Simulacro Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

- Completar un simulacro Senior de 60 minutos con autoevaluación
- Dirigir decisiones sobre concurrencia, acceso a datos y recuperación de incidentes en un simulacro de 60 minutos

## Prerrequisitos

[Quizzes Senior](../../../quizzes/senior/README.es.md) · [Preguntas de entrevista técnica](../../../interviews/questions/README.es.md)

## Instrucciones

Haga el simulacro solo o con una persona como entrevistadora y respete la agenda. Responda en voz alta o por escrito usando solo el escenario y el dataset ficticio de práctica; si prueba SQL, use una base desechable, nunca una real. Lea solo el escenario y las rondas antes de responder; las notas de abajo son para la persona entrevistadora, o para usted después de responder. Quien entrevista hace la pregunta de cada ronda y su profundización dentro del tiempo de la ronda, aclara sin dar la respuesta ni cambiar los hechos y registra evidencias para cada puntuación. Cuando termine el tiempo de una ronda, continúe; lo que quede sin responder vale 0.

[Catálogo canónico](../../../curriculum/mock-catalog.json) · [Especificación técnica](../../../docs/specs/mock-interviews/README.es.md)

## Escenario

Usted es la persona sénior responsable de la base PostgreSQL de producción de la tienda ficticia, con archivado continuo de WAL y copias base. Varios servicios y un equipo de análisis dependen de ella; explique decisiones, riesgos y evidencias como lo haría ante su equipo.

Dificultad: Avanzada · Seniority recomendado: Senior.

## Agenda

- Apertura · 5 min
- MS01-R1 · Vender la última unidad · 15 min
- MS01-R2 · Acceso SQL directo para analistas · 15 min
- MS01-R3 · Recuperarse de una actualización masiva errónea · 20 min
- Cierre · 5 min

**Total: 60 min**

## Rondas

### MS01-R1 · Vender la última unidad (15 min)

Referencias curriculares: [Niveles de aislamiento y anomalías](../../../modules/m07/isolation-levels/README.es.md) · [Bloqueos y concurrencia](../../../modules/m07/locking-concurrency/README.es.md) · [Procesamiento de pedidos con transacciones](../../../projects/order-processing-transactions/README.es.md) · [Compromisos de la desnormalización](../../../modules/m08/denormalization/README.es.md)

**Pregunta:** El stock es la suma de stock_movements por producto y almacén. El servicio de envío comprueba que la suma es al menos la cantidad y luego inserta un movimiento de venta negativo, en READ COMMITTED. Dos pedidos de la última unidad se envían en el mismo instante y el stock queda en -1. Explique por qué y cómo lo corregiría.

**Profundización:** Usted elige SERIALIZABLE. ¿Qué debe hacer ahora el servicio de envío?

### MS01-R2 · Acceso SQL directo para analistas (15 min)

Referencias curriculares: [Roles y privilegios](../../../modules/m10/roles-privileges/README.es.md) · [Datos sensibles y privacidad](../../../modules/m10/data-privacy/README.es.md) · [Vistas](../../../modules/m06/views/README.es.md) · [Cómo se ejecuta una consulta](../../../modules/m09/query-execution/README.es.md)

**Pregunta:** El equipo de análisis pide acceso SQL directo a producción para crear informes ad hoc, incluidos los correos de los clientes. Explique qué proporcionaría y qué rechazaría.

**Profundización:** Marketing necesita los correos de los clientes que compraron cables para una campaña. ¿Cómo lo gestiona?

### MS01-R3 · Recuperarse de una actualización masiva errónea (20 min)

Referencias curriculares: [Copia de seguridad y restauración](../../../modules/m10/backup-restore/README.es.md) · [Transacciones y ACID](../../../modules/m07/transactions/README.es.md) · [Fundamentos de migración de esquema](../../../modules/m06/schema-migrations/README.es.md) · [Migración y refactorización de esquema](../../../projects/schema-migration-refactoring/README.es.md)

**Pregunta:** Un script de migración puso category_id = 1 en todos los productos en producción hace 40 minutos. Los pedidos siguen llegando y las páginas de productos son incorrectas. Dirija la respuesta: ¿qué hace primero, cómo repara los datos y qué cambia después?

**Profundización:** Suponga que no hay archivo de WAL, solo el pg_dump de anoche. ¿Qué cambia?

## Notas para la persona entrevistadora

Lea después de responder. La respuesta modelo es una buena respuesta, no la única: acepte razonamientos técnicamente equivalentes y justificados.

### MS01-R1 · Vender la última unidad

**Respuesta modelo:** Ambas transacciones leen la suma 1 antes de que ninguna haga commit, y cada una inserta una fila nueva, así que no hay conflicto de fila que la base pueda detectar; REPEATABLE READ tampoco ayuda, porque cada transacción conserva su propia instantánea. El CHECK quantity <> 0 restringe filas aisladas, no el total. Opciones: serializar los escritores de un producto bloqueando su fila en products con SELECT ... FROM products WHERE product_id = ? FOR UPDATE antes de leer la suma, lo que es más grueso que por almacén y solo funciona si todo escritor de movimientos hace lo mismo; ejecutar la comprobación y la inserción en SERIALIZABLE y reintentar ante fallos de serialización; o mantener una tabla de saldo por producto y almacén actualizada de forma atómica con UPDATE ... SET quantity = quantity - ? WHERE ... AND quantity >= ?, comprobando el número de filas afectadas, con un CHECK (quantity >= 0) y una conciliación con los movimientos. Elija según la contención y cuántos caminos de código escriben stock, y demuestre la corrección con dos sesiones concurrentes.

**Respuesta esperada a la profundización:** Reintentar la transacción completa ante SQLSTATE 40001 un número acotado de veces, mantenerla corta y sin efectos externos, como correos, hasta el commit, y supervisar la tasa de reintentos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica la carrera como una lectura seguida de inserción sin conflicto de fila
- J: Compara bloqueo, SERIALIZABLE y tabla de saldo por contención y caminos de código
- V: Reproduce la carrera con dos sesiones y añade una comprobación de invariante del stock
- S: Planifica reintentos y supervisión y mantiene los efectos secundarios fuera de la transacción

**Errores comunes**

- Subir el nivel de aislamiento a REPEATABLE READ, o confiar en un CHECK sobre stock_movements, y suponer que la carrera desapareció

### MS01-R2 · Acceso SQL directo para analistas

**Respuesta modelo:** Rechace credenciales compartidas de la aplicación, la propiedad de los objetos y los privilegios de escritura. Proporcione un rol dedicado de solo lectura, un inicio de sesión por analista, concedido mediante un rol de grupo, preferiblemente en una réplica de lectura o copia de informes para que las consultas pesadas no ralenticen la tienda; una réplica sirve aquí porque el objetivo es aislar la carga, no hacer copias de seguridad. Conceda SELECT sobre vistas de informes en lugar de las tablas base, y deje el correo fuera de esas vistas, exponiendo customer_id como clave seudónima, para que los datos personales queden en el origen. Defina un statement_timeout para el rol, registre los accesos y acuerde definiciones compartidas, como qué estados cuentan como ingreso, en las vistas. Verifique iniciando sesión como el rol y mostrando que las escrituras, las lecturas de tablas base y el acceso al correo fallan.

**Respuesta esperada a la profundización:** Confirmar el propósito, la aprobación y las normas de consentimiento, entregar solo las columnas necesarias mediante una extracción o un acceso revisado y con plazo, registrarlo y acordar cuándo se elimina.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Diseña un rol de solo lectura, vistas de informes y aislamiento de carga
- J: Justifica el privilegio mínimo, la minimización de datos y por qué una réplica sirve a esta necesidad
- V: Demuestra que las acciones denegadas fallan al iniciar sesión como el rol
- S: Mantiene los datos personales fuera de alcance y explica los límites a los analistas

**Errores comunes**

- Compartir las credenciales de la aplicación o conceder SELECT sobre todas las tablas, incluidos los correos de los clientes

### MS01-R3 · Recuperarse de una actualización masiva errónea

**Respuesta modelo:** Primero contenga el daño: detenga el despliegue y cualquier tarea que pueda volver a ejecutar el script y avise a las personas afectadas, sin improvisar más escrituras. Evalúe el alcance: solo cambió products.category_id, mientras que los pedidos nuevos son correctos y deben conservarse. Restaurar la base completa a antes del script perdería 40 minutos de pedidos, así que no restaure sobre producción. En su lugar, use la recuperación a un punto en el tiempo para restaurar el archivo en un servidor separado en un momento justo antes de la sentencia errónea, extraiga (product_id, category_id) y compárelo con producción: solo category_id debe diferir, y los productos creados o cambiados legítimamente desde entonces requieren una decisión. Cargue la extracción en una tabla de staging y aplique un UPDATE ... FROM revisado a partir de ella en una transacción, compruebe que el número de filas afectadas coincide con el esperado y que los recuentos por categoría coinciden con un informe de antes del incidente, y luego haga commit. Después, haga una revisión sin culpables: migraciones probadas en una copia, ejecutadas en una transacción con comprobación del número esperado de filas, revisadas, y simulacros de restauración al día.

**Respuesta esperada a la profundización:** Restaurar el volcado en un servidor separado y usarlo de la misma forma, pero los productos creados o recategorizados desde anoche no están en él; concílielos con los registros de la aplicación, el historial de migraciones o el equipo de producto, y declare abiertamente la incertidumbre restante.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Contiene el daño, delimita el alcance y repara solo la columna afectada
- J: Explica por qué una restauración a un punto en el tiempo separada es mejor que restaurar sobre producción
- V: Comprueba las filas afectadas y los recuentos por categoría antes de confirmar la reparación
- S: Comunica durante el incidente y dirige una revisión sin culpables con cambios concretos

**Errores comunes**

- Restaurar la base completa sobre producción, perdiendo los pedidos recibidos desde que se ejecutó el script

## Evaluación humana

Evaluación solo humana. En cada ronda, puntúe C corrección técnica, J justificación y compromisos, V verificación y evidencia, y S seguridad y comunicación con 0 (ausente o erróneo), 1 (parcialmente correcto, con una carencia relevante) o 2 (completo y fundamentado), según las anclas de la ronda. Cada ronda vale 0–8 y la sesión 0–24: 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Una propuesta críticamente insegura, como una escritura no probada o sin protección sobre datos de producción, restaurar sobre producción perdiendo datos, exponer datos personales o un secreto, conceder la propiedad o derechos de superusuario, o presentar evidencias que no se reunieron, hace insuficiente la sesión sea cual sea la puntuación; registre el motivo y la alternativa segura y conserve la puntuación bruta. La apertura, el cierre y las profundizaciones no suman puntos. Es práctica, no un corrector automático, una certificación ni una promesa de contratación.

### Hoja de puntuación

| Ronda | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MS01-R1 |  |  |  |  | /8 |
| MS01-R2 |  |  |  |  | /8 |
| MS01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Retroalimentación

En los minutos de cierre, registre un punto fuerte y una carencia, cada uno con la ronda y el ancla como evidencia; una mejora concreta vinculada a una referencia curricular de arriba; las puntuaciones C/J/V/S, el total y cualquier veto con su alternativa segura; y una fecha para repetir el simulacro con la misma rúbrica y comprobar el progreso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro Mid-level](../../../interviews/mocks/mid/README.es.md)
