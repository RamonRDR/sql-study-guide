# Simulacro Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

- Completar un simulacro Junior de 30 minutos con autoevaluación
- Explicar consultas básicas, joins y un cambio seguro de una fila en un simulacro de 30 minutos

## Prerrequisitos

[Quizzes Junior](../../../quizzes/junior/README.es.md) · [Preguntas de entrevista técnica](../../../interviews/questions/README.es.md)

## Instrucciones

Haga el simulacro solo o con una persona como entrevistadora y respete la agenda. Responda en voz alta o por escrito usando solo el escenario y el dataset ficticio de práctica; si prueba SQL, use una base desechable, nunca una real. Lea solo el escenario y las rondas antes de responder; las notas de abajo son para la persona entrevistadora, o para usted después de responder. Quien entrevista hace la pregunta de cada ronda y su profundización dentro del tiempo de la ronda, aclara sin dar la respuesta ni cambiar los hechos y registra evidencias para cada puntuación. Cuando termine el tiempo de una ronda, continúe; lo que quede sin responder vale 0.

[Catálogo canónico](../../../curriculum/mock-catalog.json) · [Especificación técnica](../../../docs/specs/mock-interviews/README.es.md)

## Escenario

Primera semana en el equipo de datos de una tienda pequeña. La tienda usa el dataset ficticio de inventario en SQLite, con una copia en PostgreSQL para pruebas. Las peticiones llegan de ventas y de soporte; explique su razonamiento, no sintaxis memorizada.

Dificultad: Fundamental · Seniority recomendado: Junior.

## Agenda

- Apertura · 3 min
- MJ01-R1 · Un informe de pedidos recientes · 7 min
- MJ01-R2 · Contar pedidos por cliente · 8 min
- MJ01-R3 · Cancelar un pedido con seguridad · 8 min
- Cierre · 4 min

**Total: 30 min**

## Rondas

### MJ01-R1 · Un informe de pedidos recientes (7 min)

Referencias curriculares: [Filtrar con WHERE](../../../modules/m02/where-filters/README.es.md) · [Ordenar con ORDER BY](../../../modules/m02/order-by/README.es.md) · [LIMIT y OFFSET](../../../modules/m02/limit-offset/README.es.md) · [INNER JOIN](../../../modules/m04/inner-join/README.es.md)

**Pregunta:** Ventas quiere los pedidos enviados más recientes, como máximo cinco, con el nombre del cliente. Describa la consulta y cómo sabría que el resultado es correcto.

**Profundización:** Ventas ahora también quiere los clientes que nunca tuvieron un pedido enviado, listados sin pedido. ¿Qué cambia?

### MJ01-R2 · Contar pedidos por cliente (8 min)

Referencias curriculares: [LEFT JOIN y coincidencias ausentes](../../../modules/m04/left-join/README.es.md) · [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../../modules/m03/count-variants/README.es.md) · [NULL y lógica de tres valores](../../../modules/m01/null-semantics/README.es.md)

**Pregunta:** Un informe de soporte lista todos los clientes con su número de pedidos. Un cliente que nunca hizo un pedido aparece con 1. Explique la causa y la corrección.

**Profundización:** Soporte ahora quiere contar solo pedidos enviados. ¿Dónde falla WHERE o.status = 'shipped'?

### MJ01-R3 · Cancelar un pedido con seguridad (8 min)

Referencias curriculares: [UPDATE](../../../modules/m07/update/README.es.md) · [Transacciones y ACID](../../../modules/m07/transactions/README.es.md) · [Restricciones UNIQUE y CHECK](../../../modules/m06/unique-and-check/README.es.md)

**Pregunta:** En una copia desechable de la base, un cliente pide cancelar un pedido pendiente. Explique los pasos que seguiría y qué le haría detenerse.

**Profundización:** El UPDATE informa 0 filas cambiadas. ¿Qué hace?

## Notas para la persona entrevistadora

Lea después de responder. La respuesta modelo es una buena respuesta, no la única: acepte razonamientos técnicamente equivalentes y justificados.

### MJ01-R1 · Un informe de pedidos recientes

**Respuesta modelo:** Una orders con customers por customer_id, filtre WHERE o.status = 'shipped' y ordene con ORDER BY o.ordered_on DESC, o.order_id DESC antes de LIMIT 5: la fecha aporta el significado y el order_id único desempata, así que las filas devueltas son deterministas. Un inner join es seguro aquí porque customer_id es una clave foránea obligatoria. Para comprobarlo, cuente primero los pedidos enviados (el dataset de práctica tiene tres, así que el informe devuelve tres filas, no cinco) y compare una fila con la tabla orders a mano.

**Respuesta esperada a la profundización:** Partir de customers con LEFT JOIN y mover la condición de estado a la cláusula ON; en WHERE eliminaría los clientes sin coincidencia.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Filtra, une y ordena correctamente con un desempate único
- J: Explica por qué el inner join es seguro y por qué importa el desempate
- V: Comprueba el número esperado de filas y una fila a mano
- S: Declara los supuestos sobre "reciente" y los confirma con ventas

**Errores comunes**

- Usar LIMIT sin ORDER BY, u ordenar solo por la fecha, de modo que los empates cambien el resultado entre ejecuciones

### MJ01-R2 · Contar pedidos por cliente

**Respuesta modelo:** El informe usa un LEFT JOIN de customers a orders, lo cual es correcto porque conserva todos los clientes, pero cuenta con count(*). Para un cliente sin pedidos el join produce una fila cuyas columnas de pedido son NULL, y count(*) cuenta esa fila. count(o.order_id) cuenta solo valores no NULL, así que ese cliente aparece con 0. Mantenga el LEFT JOIN, agrupe por la clave del cliente y compruebe con el cliente que no tiene pedidos (el cliente 5 en el dataset de práctica) y con uno que tiene dos.

**Respuesta esperada a la profundización:** En WHERE elimina las filas con NULL y desaparecen los clientes sin pedidos enviados; ponga la condición en la cláusula ON o cuente de forma condicional.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Identifica count(*) sobre la fila preservada como la causa y usa count(o.order_id)
- J: Explica por qué se mantiene el LEFT JOIN y cómo afecta NULL al recuento
- V: Prueba con un cliente sin pedidos y otro con varios
- S: Explica el defecto a soporte sin culpar a quien hizo el informe

**Errores comunes**

- Cambiar a inner join, lo que oculta al cliente en lugar de mostrar 0

### MJ01-R3 · Cancelar un pedido con seguridad

**Respuesta modelo:** Primero ejecute SELECT order_id, status FROM orders WHERE order_id = ? AND status = 'pending' con el ID del pedido como parámetro y confirme exactamente una fila. Luego BEGIN, ejecute UPDATE orders SET status = 'cancelled' WHERE order_id = ? AND status = 'pending', compruebe que cambió exactamente una fila y haga COMMIT; si no, ROLLBACK. Mantener status = 'pending' en el WHERE hace que un segundo intento no cambie nada, y el CHECK sobre status rechaza un valor mal escrito. Actualizar el estado conserva el historial del pedido; borrar la fila lo perdería y, con las claves foráneas aplicadas, fallaría de todos modos mientras order_items la referencien.

**Respuesta esperada a la profundización:** Hacer rollback e investigar: el pedido ya no está pendiente o el ID es incorrecto; nunca reintentar con un WHERE más amplio.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Usa un UPDATE protegido en una transacción con parámetro
- J: Explica por qué la protección por estado y la transacción hacen el cambio seguro de repetir
- V: Hace la vista previa con SELECT y comprueba el número de filas cambiadas antes del COMMIT
- S: Se detiene y pregunta cuando el resultado es inesperado y trabaja solo en la copia

**Errores comunes**

- Ejecutar el UPDATE sin cláusula WHERE o borrar el pedido en lugar de cambiar su estado

## Evaluación humana

Evaluación solo humana. En cada ronda, puntúe C corrección técnica, J justificación y compromisos, V verificación y evidencia, y S seguridad y comunicación con 0 (ausente o erróneo), 1 (parcialmente correcto, con una carencia relevante) o 2 (completo y fundamentado), según las anclas de la ronda. Cada ronda vale 0–8 y la sesión 0–24: 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Una propuesta críticamente insegura, como una escritura no probada o sin protección sobre datos de producción, restaurar sobre producción perdiendo datos, exponer datos personales o un secreto, conceder la propiedad o derechos de superusuario, o presentar evidencias que no se reunieron, hace insuficiente la sesión sea cual sea la puntuación; registre el motivo y la alternativa segura y conserve la puntuación bruta. La apertura, el cierre y las profundizaciones no suman puntos. Es práctica, no un corrector automático, una certificación ni una promesa de contratación.

### Hoja de puntuación

| Ronda | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MJ01-R1 |  |  |  |  | /8 |
| MJ01-R2 |  |  |  |  | /8 |
| MJ01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Retroalimentación

En los minutos de cierre, registre un punto fuerte y una carencia, cada uno con la ronda y el ancla como evidencia; una mejora concreta vinculada a una referencia curricular de arriba; las puntuaciones C/J/V/S, el total y cualquier veto con su alternativa segura; y una fecha para repetir el simulacro con la misma rúbrica y comprobar el progreso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Preguntas de entrevista técnica](../../../interviews/questions/README.es.md) · [Siguiente: Simulacro Mid-level](../../../interviews/mocks/mid/README.es.md)
