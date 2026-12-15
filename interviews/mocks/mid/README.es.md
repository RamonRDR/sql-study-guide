# Simulacro Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

- Completar un simulacro Mid-level de 45 minutos con autoevaluación
- Diseñar consultas analíticas, una carga idempotente y una página apoyada en un índice en un simulacro de 45 minutos

## Prerrequisitos

[Quizzes Mid-level](../../../quizzes/mid/README.es.md) · [Preguntas de entrevista técnica](../../../interviews/questions/README.es.md)

## Instrucciones

Haga el simulacro solo o con una persona como entrevistadora y respete la agenda. Responda en voz alta o por escrito usando solo el escenario y el dataset ficticio de práctica; si prueba SQL, use una base desechable, nunca una real. Lea solo el escenario y las rondas antes de responder; las notas de abajo son para la persona entrevistadora, o para usted después de responder. Quien entrevista hace la pregunta de cada ronda y su profundización dentro del tiempo de la ronda, aclara sin dar la respuesta ni cambiar los hechos y registra evidencias para cada puntuación. Cuando termine el tiempo de una ronda, continúe; lo que quede sin responder vale 0.

[Catálogo canónico](../../../curriculum/mock-catalog.json) · [Especificación técnica](../../../docs/specs/mock-interviews/README.es.md)

## Escenario

Usted es responsable de la capa de datos del back office de la tienda ficticia. La aplicación se ejecuta en PostgreSQL y los desarrolladores prueban en SQLite; las peticiones llegan de finanzas, compras y el equipo de producto.

Dificultad: Intermedia · Seniority recomendado: Mid-level.

## Agenda

- Apertura · 5 min
- MM01-R1 · Más vendido por categoría · 10 min
- MM01-R2 · Una importación de precios idempotente · 12 min
- MM01-R3 · Una página de historial de pedidos lenta · 13 min
- Cierre · 5 min

**Total: 45 min**

## Rondas

### MM01-R1 · Más vendido por categoría (10 min)

Referencias curriculares: [Joins con agregación](../../../modules/m04/joins-with-aggregation/README.es.md) · [Common table expressions](../../../modules/m05/common-table-expressions/README.es.md) · [Funciones de ranking](../../../modules/m05/ranking-functions/README.es.md) · [GROUP BY](../../../modules/m03/group-by/README.es.md)

**Pregunta:** Finanzas quiere, para cada categoría, el producto con mayor ingreso en pedidos enviados. Si dos productos empatan, ambos deben aparecer. Explique cómo construiría y comprobaría la consulta.

**Profundización:** Las categorías sin ventas enviadas también deben aparecer, sin producto. ¿Cómo cambia la consulta?

### MM01-R2 · Una importación de precios idempotente (12 min)

Referencias curriculares: [UPDATE](../../../modules/m07/update/README.es.md) · [Transacciones y ACID](../../../modules/m07/transactions/README.es.md) · [Restricciones UNIQUE y CHECK](../../../modules/m06/unique-and-check/README.es.md) · [Consultas parametrizadas](../../../modules/m10/parameterized-queries/README.es.md)

**Pregunta:** Compras envía un CSV diario de (sku, unit_price_cents). Algunas filas tienen un SKU desconocido o un precio negativo, y la tarea a veces se ejecuta dos veces. Explique cómo haría la carga.

**Profundización:** ¿Cómo muestra que la segunda ejecución no cambió nada?

### MM01-R3 · Una página de historial de pedidos lenta (13 min)

Referencias curriculares: [Leer planes de ejecución](../../../modules/m09/execution-plans/README.es.md) · [Índices compuestos y de cobertura](../../../modules/m09/composite-indexes/README.es.md) · [Predicados compatibles con índices](../../../modules/m09/index-friendly-predicates/README.es.md) · [Paginación por clave](../../../modules/m09/keyset-pagination/README.es.md)

**Pregunta:** La página del cliente lista los pedidos de un cliente en un año, del más nuevo al más antiguo, 20 por página con OFFSET. El filtro se escribe WHERE customer_id = ? AND strftime('%Y', ordered_on) = ?. Los clientes grandes esperan segundos y ven filas repetidas mientras llegan pedidos nuevos. Explique su diagnóstico y la corrección.

**Profundización:** Los usuarios insisten en saltar directamente a la página 50. ¿Qué responde?

## Notas para la persona entrevistadora

Lea después de responder. La respuesta modelo es una buena respuesta, no la única: acepte razonamientos técnicamente equivalentes y justificados.

### MM01-R1 · Más vendido por categoría

**Respuesta modelo:** En una CTE, una order_items con orders, conserve status = 'shipped' y calcule sum(quantity * unit_price_cents) por producto, usando el precio guardado en la línea del pedido, que es el precio en el momento de la venta, no el precio actual de products. Una con products para obtener category_id y luego aplique rank() OVER (PARTITION BY category_id ORDER BY revenue DESC) en un segundo paso, conservando la posición 1; rank conserva los empates, y la ventana no debe recibir un desempate único. Agregue antes de unir cualquier otra cosa para que las filas no se multipliquen y use un ORDER BY externo por category_id, product_id para una presentación estable. Compruebe que los ingresos por producto suman el ingreso total enviado y pruebe un empate deliberado.

**Respuesta esperada a la profundización:** Partir de categories y hacer LEFT JOIN con las filas clasificadas, con la condición rank = 1 en la cláusula ON, para que las categorías vacías conserven una fila con NULL.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Agrega en el grano correcto, clasifica con rank y filtra en un paso posterior
- J: Justifica el precio de venta, la regla de empate y el orden de los pasos
- V: Concilia con el ingreso total y prueba un empate
- S: Confirma con finanzas qué estados cuentan como ingreso

**Errores comunes**

- Usar el precio actual de products, o row_number, que descarta en silencio uno de los productos empatados

### MM01-R2 · Una importación de precios idempotente

**Respuesta modelo:** Cargue el archivo en una tabla de staging con inserciones parametrizadas, nunca construyendo SQL con el contenido del archivo. Valide ahí: una con products por sku para encontrar SKU desconocidos, rechace precios negativos o ausentes y SKU duplicados en el archivo, y escriba cada fila rechazada con su motivo en un informe. Luego, en una transacción, actualice products a partir de las filas válidas del staging con UPDATE ... FROM (PostgreSQL, y SQLite 3.33+) o una subconsulta correlacionada, añadiendo WHERE products.unit_price_cents <> precio del staging para no tocar filas sin cambios. Los SKU desconocidos se informan, no se insertan como productos nuevos. Ejecutar la tarea de nuevo aplica los mismos valores y no cambia nada. Registre los recuentos de filas cargadas, actualizadas y rechazadas; el CHECK sobre unit_price_cents sigue siendo la última línea de defensa. Los precios ya guardados en las líneas de pedido no cambian.

**Respuesta esperada a la profundización:** El recuento de filas actualizadas de la segunda ejecución es 0 gracias a la protección con <>, y un checksum o una exportación ordenada de (sku, unit_price_cents) es idéntico antes y después.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Hace staging, valida y aplica las filas válidas en una transacción
- J: Explica la idempotencia y por qué los SKU desconocidos se rechazan, no se insertan
- V: Registra los recuentos de cargadas, actualizadas y rechazadas y demuestra que reejecutar no hace nada
- S: Usa parámetros para los datos del archivo e informa los rechazos a compras

**Errores comunes**

- Aplicar el archivo fila a fila en modo autocommit, de modo que un fallo a mitad deje unos precios actualizados y otros no

### MM01-R3 · Una página de historial de pedidos lenta

**Respuesta modelo:** Lea el plan primero: EXPLAIN QUERY PLAN en SQLite y EXPLAIN (ANALYZE) en una copia segura en PostgreSQL. La función sobre ordered_on oculta la columna a un índice (y strftime solo existe en SQLite; PostgreSQL necesitaría extract), así que reescriba el año como un rango semiabierto, ordered_on >= ? AND ordered_on < ?. Cree un índice en (customer_id, ordered_on, order_id): igualdad primero, luego las claves de orden, para que el motor busque un cliente y lea las filas ya ordenadas. Sustituya OFFSET por paginación por clave: guarde el (ordered_on, order_id) de la última fila y pida WHERE (ordered_on, order_id) < (?, ?) ORDER BY ordered_on DESC, order_id DESC LIMIT 20, que lee solo una página y no repite filas cuando llegan pedidos nuevos. Compare planes, tiempos y resultados antes y después, y sopese el coste extra de escritura del índice.

**Respuesta esperada a la profundización:** La paginación por clave no salta a un número de página; ofrezca filtros como un selector de fecha, o mantenga un OFFSET acotado para páginas cercanas y acepte su coste, explicando el compromiso.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Reescribe el predicado, diseña el índice compuesto y usa paginación por clave
- J: Explica el orden de las columnas en el índice y por qué OFFSET repite filas
- V: Compara planes, tiempos y resultados antes y después en ambos motores
- S: Mide en una copia y explica al equipo de producto el compromiso de saltar páginas

**Errores comunes**

- Añadir un índice solo en ordered_on y mantener la función en la cláusula WHERE

## Evaluación humana

Evaluación solo humana. En cada ronda, puntúe C corrección técnica, J justificación y compromisos, V verificación y evidencia, y S seguridad y comunicación con 0 (ausente o erróneo), 1 (parcialmente correcto, con una carencia relevante) o 2 (completo y fundamentado), según las anclas de la ronda. Cada ronda vale 0–8 y la sesión 0–24: 21–24 satisfactorio, 15–20 revisar, 0–14 insuficiente. Una propuesta críticamente insegura, como una escritura no probada o sin protección sobre datos de producción, restaurar sobre producción perdiendo datos, exponer datos personales o un secreto, conceder la propiedad o derechos de superusuario, o presentar evidencias que no se reunieron, hace insuficiente la sesión sea cual sea la puntuación; registre el motivo y la alternativa segura y conserve la puntuación bruta. La apertura, el cierre y las profundizaciones no suman puntos. Es práctica, no un corrector automático, una certificación ni una promesa de contratación.

### Hoja de puntuación

| Ronda | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MM01-R1 |  |  |  |  | /8 |
| MM01-R2 |  |  |  |  | /8 |
| MM01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Retroalimentación

En los minutos de cierre, registre un punto fuerte y una carencia, cada uno con la ronda y el ancla como evidencia; una mejora concreta vinculada a una referencia curricular de arriba; las puntuaciones C/J/V/S, el total y cualquier veto con su alternativa segura; y una fecha para repetir el simulacro con la misma rúbrica y comprobar el progreso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Simulacro Junior](../../../interviews/mocks/junior/README.es.md) · [Siguiente: Simulacro Senior](../../../interviews/mocks/senior/README.es.md)
