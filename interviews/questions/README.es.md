# Preguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar respuestas para 60 preguntas técnicas con rúbricas humanas

## Prerrequisitos

[El dataset de práctica de inventario](../../modules/m00/inventory-dataset/README.es.md)

## Instrucciones y rúbrica humana

Responda cada pregunta en voz alta o por escrito antes de leer la respuesta modelo, que es una buena respuesta, no la única: acepte razonamientos técnicamente equivalentes. Las preguntas se refieren al dataset ficticio de práctica; cualquier SQL que pruebe se ejecuta en una base desechable.

Evaluación solo humana. Puntúe cuatro dimensiones: C corrección técnica, J justificación y compromisos, V verificación y evidencia, S seguridad y comunicación. Para cada una, dé 0 (ausente o erróneo), 1 (parcialmente correcto) o 2 (completo y fundamentado), según el ancla de la pregunta. Total de 0 a 8 por pregunta: 7–8 satisfactorio, 5–6 revisar, 0–4 insuficiente. Una recomendación insegura, como ejecutar escrituras no probadas sobre datos de producción o exponer un secreto, hace insuficiente la respuesta sea cual sea la puntuación. Máximo de 192 puntos Junior, 192 Mid-level y 96 Senior. Las profundizaciones exploran la profundidad y no suman puntos. Es autoevaluación o práctica de entrevista, no un corrector automático, una certificación ni una promesa de contratación.

[Catálogo canónico](../../curriculum/interview-catalog.json) · [Especificación técnica](../../docs/specs/technical-interviews/README.es.md)

## Junior

### TJ01 · Explicar qué añade una base relacional frente a una hoja de cálculo

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Bases de datos y SGBD](../../modules/m00/what-is-a-database/README.es.md) · [Bases de datos relacionales de un vistazo](../../modules/m00/relational-overview/README.es.md)

**Pregunta:** Una pequeña tienda guarda productos y pedidos en una hoja de cálculo compartida. Explique qué cambiaría al pasar a una base relacional como SQLite y qué no resolvería por sí solo.

**Respuesta modelo:** Una base relacional guarda datos en tablas tipadas con claves y restricciones que el SGBD impone en cada escritura, así que duplicados, valores ausentes y referencias rotas se rechazan en lugar de guardarse en silencio. Las consultas SQL combinan tablas de forma declarativa, y las transacciones mantienen los cambios relacionados como todo o nada. No arregla un mal modelo, datos de origen malos ni la falta de copias: el esquema hay que diseñarlo, los datos limpiarlos y las copias probarlas.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Menciona tablas, claves, restricciones impuestas por el SGBD, consultas declarativas y transacciones
- J: Separa lo que garantiza el motor de lo que sigue dependiendo del diseño y del proceso
- V: Propone comprobar los datos migrados, por ejemplo comparando recuentos de filas y filas rechazadas
- S: Menciona practicar sobre una copia y mantener copias de seguridad antes de migrar

**Errores comunes**

- Afirmar que una base vuelve correctos los datos automáticamente

**Profundización:** ¿Qué regla de la hoja convertiría primero en una restricción, y por qué?

### TJ02 · Elegir entre SQLite y PostgreSQL para un primer proyecto

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [SQLite y PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.es.md)

**Pregunta:** Está construyendo una herramienta de inventario de escritorio para un solo usuario. Un colega insiste en PostgreSQL. Explique cómo decidiría entre SQLite y PostgreSQL.

**Respuesta modelo:** SQLite es una biblioteca embebida que guarda toda la base en un archivo, no necesita servidor y sirve para aplicaciones de un usuario o poca concurrencia. PostgreSQL es un sistema cliente-servidor con usuarios, roles, bloqueos a nivel de fila y muchos escritores concurrentes por la red. Para una herramienta de escritorio de un usuario SQLite suele bastar y es más sencillo de distribuir; PostgreSQL pasa a ser mejor cuando varios usuarios o servicios escriben a la vez, o cuando se necesitan roles y acceso en red. El SQL portable mantiene posible una migración futura, pero las reglas de tipos y algunas funciones difieren y hay que probarlas.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Describe archivo único embebido frente a cliente-servidor con escritores concurrentes y roles
- J: Basa la elección en usuarios, concurrencia y despliegue, no en popularidad
- V: Dice que las diferencias entre motores deben probarse en ambos antes de una migración
- S: Explica la elección al colega con criterios concretos en lugar de descartar la sugerencia

**Errores comunes**

- Llamar a SQLite un juguete que no se puede usar en producción
- Suponer que el mismo SQL se comporta igual en ambos motores

**Profundización:** ¿Qué le haría migrar esta herramienta a PostgreSQL más adelante?

### TJ03 · Explicar por qué toda tabla necesita clave primaria

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Claves primarias](../../modules/m01/primary-keys/README.es.md) · [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md)

**Pregunta:** Un compañero creó una tabla customers sin clave primaria porque los nombres son "bastante únicos". Explique el riesgo y qué propondría.

**Respuesta modelo:** Sin clave primaria nada impide filas duplicadas, y otras tablas no pueden referenciar a un cliente de forma fiable. Los nombres cambian y se repiten, así que son malos identificadores. Añada una clave sustituta como customer_id INTEGER PRIMARY KEY e imponga la unicidad natural que de verdad se cumple, como el correo, con UNIQUE. Antes de añadir restricciones a datos existentes, busque duplicados con GROUP BY ... HAVING count(*) > 1 y decida cómo fusionarlos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica que la clave primaria identifica cada fila y es lo que referencian las claves foráneas
- J: Justifica una clave sustituta estable más UNIQUE en las claves naturales reales
- V: Comprueba duplicados en los datos existentes antes de añadir la restricción
- S: Planifica el cambio sobre una copia y no elimina duplicados a ciegas

**Errores comunes**

- Usar el nombre como clave primaria

**Profundización:** ¿Cómo encontraría los duplicados que ya existen?

### TJ04 · Explicar cómo las claves foráneas protegen filas relacionadas

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Claves foráneas y relaciones](../../modules/m01/foreign-keys/README.es.md)

**Pregunta:** Un pedido apunta a customer_id 9, pero ese cliente no existe. Explique cómo pasó y cómo las claves foráneas lo evitarían en SQLite y PostgreSQL.

**Respuesta modelo:** O la columna no tenía restricción REFERENCES o no se imponía, así que una inserción o el borrado del padre dejó un huérfano. Una clave foránea hace que el SGBD rechace una fila hija cuyo padre no existe y, por defecto, bloquee borrar un padre que aún tiene hijos. PostgreSQL siempre impone las claves foráneas declaradas; SQLite solo las impone cuando PRAGMA foreign_keys = ON está activo en cada conexión. Para reparar, busque los huérfanos con un LEFT JOIN donde el padre es NULL, corríjalos o archívelos y luego active la restricción.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica filas hijas rechazadas sin padre y borrados del padre bloqueados por defecto
- J: Indica la diferencia del pragma en SQLite y por qué importa en cada conexión
- V: Encuentra huérfanos con un anti-join antes de activar la restricción
- S: No elimina huérfanos sin acordar qué representan

**Errores comunes**

- Olvidar que SQLite necesita PRAGMA foreign_keys = ON por conexión

**Profundización:** ¿Qué debe pasar con los pedidos cuando se elimina un cliente, y quién lo decide?

### TJ05 · Explicar por qué WHERE columna = NULL no devuelve nada

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md) · [Filtrar valores NULL](../../modules/m02/null-filters/README.es.md)

**Pregunta:** Un informe filtra WHERE discount = NULL y siempre devuelve cero filas, aunque faltan algunos descuentos. Explique por qué y cómo corregirlo.

**Respuesta modelo:** NULL significa desconocido, así que cualquier comparación con NULL, incluido NULL = NULL, da UNKNOWN, y WHERE conserva solo las filas donde la condición es TRUE. Use IS NULL o IS NOT NULL. La misma lógica explica por qué NOT IN con un NULL en la lista no devuelve nada y por qué count(columna) omite los NULL. Cuando un valor por defecto tiene sentido, coalesce(discount, 0) sustituye el NULL en la salida sin cambiar el dato guardado.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica la lógica de tres valores y que WHERE conserva solo TRUE
- J: Elige IS NULL y explica cuándo coalesce es apropiado
- V: Verifica con un recuento de filas IS NULL antes y después de la corrección
- S: No reescribe datos guardados solo para que un filtro funcione

**Errores comunes**

- Guardar el texto 'NULL' o 0 para que la comparación funcione

**Profundización:** ¿Qué devuelve NOT IN cuando la subconsulta contiene un NULL?

### TJ06 · Explicar la afinidad de tipos de SQLite frente a los tipos estrictos de PostgreSQL

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Afinidad de tipos y tablas STRICT en SQLite](../../modules/m01/sqlite-type-affinity/README.es.md) · [Tipos de PostgreSQL](../../modules/m01/postgresql-types/README.es.md)

**Pregunta:** Un script inserta el texto 'abc' en una columna INTEGER. Funciona en SQLite y falla en PostgreSQL. Explique la diferencia y cómo escribir esquemas portables.

**Respuesta modelo:** SQLite usa afinidad de tipos: el tipo declarado es una preferencia, y un valor que no se puede convertir se guarda tal cual, así que 'abc' sigue siendo texto en una columna INTEGER. PostgreSQL impone el tipo declarado y rechaza la inserción. Para la portabilidad, declare tipos claros, añada restricciones CHECK para las reglas de las que depende, o use tablas STRICT de SQLite donde existan, y pruebe las inserciones en ambos motores. typeof() en SQLite muestra lo que realmente se guardó.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Describe la afinidad como preferencia de conversión y PostgreSQL como imposición estricta
- J: Propone restricciones CHECK o tablas STRICT en lugar de confiar en los tipos declarados
- V: Usa typeof() e inserciones en ambos motores como evidencia
- S: Señala los datos malos guardados en silencio como riesgo de calidad

**Errores comunes**

- Decir que SQLite no tiene tipos

**Profundización:** ¿Cómo encontraría filas en SQLite cuyo tipo guardado difiere del declarado?

### TJ07 · Explicar por qué los resultados necesitan ORDER BY

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md) · [LIMIT y OFFSET](../../modules/m02/limit-offset/README.es.md)

**Pregunta:** Una página muestra "los 5 pedidos más recientes" con SELECT ... LIMIT 5 y sin ORDER BY. Parecía correcto en las pruebas. Explique el riesgo y la corrección.

**Respuesta modelo:** Sin ORDER BY, SQL devuelve las filas en el orden que le convenga al motor; en una tabla pequeña suele parecer el orden de inserción, pero puede cambiar con índices, actualizaciones o planes. LIMIT entonces conserva cinco arbitrarias. Escriba ORDER BY ordered_on DESC, order_id DESC LIMIT 5: la fecha expresa el significado y el ID único desempata para que el resultado sea determinista.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Afirma que el orden de las filas es indefinido sin ORDER BY
- J: Explica el desempate único para páginas deterministas
- V: Observa que una prueba superada con pocos datos no prueba el orden
- S: Comunica el impacto para el usuario de una lista "más recientes" errónea

**Errores comunes**

- Confiar en el orden de inserción o de la clave primaria sin ORDER BY

**Profundización:** ¿Por qué añadir order_id si ordered_on ya ordena por fecha?

### TJ08 · Explicar la precedencia de operadores con AND y OR

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md) · [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

**Pregunta:** Una consulta para listar cables activos o herramientas activas se escribió WHERE active = 1 AND category_id = 1 OR category_id = 2. Devuelve una herramienta inactiva. Explique por qué y corríjala.

**Respuesta modelo:** AND tiene más precedencia que OR, así que la condición queda (active = 1 AND category_id = 1) OR category_id = 2, y toda herramienta pasa sin importar active. Añada paréntesis, active = 1 AND (category_id = 1 OR category_id = 2), o use active = 1 AND category_id IN (1, 2). Verifique con una fila que debería excluirse, como el cúter inactivo.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica que AND se aplica antes que OR
- J: Ofrece paréntesis o IN y dice por qué IN es más claro
- V: Verifica con una fila que debe excluirse
- S: Menciona revisar otros informes que pueden tener el mismo error

**Errores comunes**

- Suponer que las condiciones se evalúan de izquierda a derecha tal como se escriben

**Profundización:** ¿Qué fila de prueba demuestra la corrección?

### TJ09 · Explicar WHERE frente a HAVING

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [GROUP BY](../../modules/m03/group-by/README.es.md) · [Filtrar grupos con HAVING](../../modules/m03/having/README.es.md)

**Pregunta:** Explique la diferencia entre WHERE y HAVING usando la pregunta "clientes con más de un pedido enviado".

**Respuesta modelo:** WHERE filtra filas antes de agrupar; HAVING filtra grupos después de agregar. Aquí WHERE status = 'shipped' conserva los pedidos enviados, GROUP BY customer_id forma un grupo por cliente y HAVING count(*) > 1 conserva los grupos con más de uno. Poner count(*) en WHERE es un error, y poner la prueba de estado en HAVING sería inválido o filtraría lo equivocado. Filtrar primero en WHERE también reduce el trabajo.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Sitúa WHERE antes de agrupar y HAVING después de agregar
- J: Explica por qué cada condición va donde va
- V: Comprueba el resultado contra un recuento manual de un cliente
- S: Explicita la regla de negocio (qué estados cuentan) antes de escribir SQL

**Errores comunes**

- Usar HAVING para todo filtro

**Profundización:** ¿Cómo cambiaría el resultado si los pedidos cancelados también contaran?

### TJ10 · Explicar count(*), count(columna) y count(DISTINCT columna)

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../modules/m03/count-variants/README.es.md) · [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md)

**Pregunta:** Tres paneles muestran números distintos de "clientes" a partir de la tabla orders: 6, 6 y 4. Explique qué recuento usó probablemente cada uno y cuál responde "cuántos clientes hicieron pedidos".

**Respuesta modelo:** count(*) cuenta filas, así que 6 pedidos; count(customer_id) cuenta valores no NULL, también 6 porque la columna es NOT NULL; count(DISTINCT customer_id) cuenta clientes distintos, 4. La pregunta pide clientes distintos, así que count(DISTINCT customer_id) es lo correcto. Las etiquetas deben decir qué se cuenta, y las columnas que admiten NULL harían que count(columna) difiriera de count(*).

**Anclas de evaluación (0–2 puntos cada una)**

- C: Distingue filas, valores no NULL y valores distintos
- J: Asocia el recuento a la pregunta de negocio
- V: Concilia los números con una consulta rápida de cada variante
- S: Recomienda etiquetas claras para que los paneles no se malinterpreten

**Errores comunes**

- Tratar count(columna) y count(*) como siempre iguales

**Profundización:** ¿Cuándo sería count(columna) menor que count(*)?

### TJ11 · Explicar INNER JOIN frente a LEFT JOIN

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [INNER JOIN](../../modules/m04/inner-join/README.es.md) · [LEFT JOIN y coincidencias ausentes](../../modules/m04/left-join/README.es.md)

**Pregunta:** Un informe de clientes hecho con INNER JOIN orders pierde un cliente. Explique por qué y cómo incluir a todos.

**Respuesta modelo:** Un inner join conserva solo los pares que coinciden, así que un cliente sin pedidos desaparece. LEFT JOIN conserva a todos los clientes y rellena las columnas de pedido con NULL cuando no hay coincidencia. Cuente con count(o.order_id), no count(*), para que el cliente sin pedidos muestre 0. Cualquier filtro del lado de los pedidos va en la cláusula ON; en WHERE convertiría el left join otra vez en un inner join.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica filas coincidentes frente a filas de la izquierda conservadas con NULL
- J: Justifica count(o.order_id) y filtros en ON
- V: Comprueba el número total de clientes antes y después
- S: Explica al responsable del informe por qué faltaba un cliente

**Errores comunes**

- Filtrar la tabla de la derecha en WHERE después de un LEFT JOIN

**Profundización:** ¿Dónde pondría un filtro solo para pedidos enviados?

### TJ12 · Explicar por qué un join puede inflar una suma

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Joins con agregación](../../modules/m04/joins-with-aggregation/README.es.md)

**Pregunta:** Los ingresos por cliente se duplicaron después de que alguien hiciera join de stock_movements en el informe de pedidos. Explique la causa y una corrección segura.

**Respuesta modelo:** Unir dos tablas uno a muchos multiplica filas: cada artículo de pedido se repite una vez por movimiento coincidente, así que sum() lo cuenta varias veces. Agregue cada lado por separado en una subconsulta o CTE hasta una fila por clave y después una los resúmenes. Compruebe la granularidad antes de sumar: cuente filas por clave antes y después del join y compare el total con una consulta solo sobre order_items.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Identifica la multiplicación de filas por dos joins uno a muchos
- J: Propone agregar antes del join y explica por qué
- V: Compara totales con una base de una sola tabla
- S: Avisa a los interesados sobre informes ya publicados con el total erróneo

**Errores comunes**

- Corregirlo con DISTINCT dentro de sum

**Profundización:** ¿Por qué sum(DISTINCT ...) no es una corrección fiable?

### TJ13 · Explicar IN, EXISTS y la trampa de NOT IN

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Subconsultas escalares](../../modules/m05/scalar-subqueries/README.es.md) · [Subconsultas con IN y EXISTS](../../modules/m05/in-exists-subqueries/README.es.md)

**Pregunta:** Explique cuándo usaría IN, EXISTS o NOT EXISTS para encontrar clientes con y sin pedidos, y por qué NOT IN puede sorprender.

**Respuesta modelo:** IN compara un valor con una lista o con el resultado de una subconsulta; EXISTS comprueba si una subconsulta correlacionada devuelve alguna fila. Ambos responden "clientes con pedidos" y los planificadores modernos suelen ejecutarlos de forma parecida. Para "sin pedidos", prefiera NOT EXISTS: NOT IN no devuelve ninguna fila si la subconsulta produce un NULL, porque x NOT IN (..., NULL) nunca es TRUE. NOT EXISTS no tiene esa trampa y se lee como un anti-join.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica IN, EXISTS y el efecto del NULL en NOT IN
- J: Prefiere NOT EXISTS para anti-joins con una razón
- V: Propone una prueba mínima con un NULL en la subconsulta
- S: Evita afirmaciones de rendimiento sin plan ni medición

**Errores comunes**

- Decir que EXISTS siempre es más rápido que IN

**Profundización:** ¿Cómo demostraría el comportamiento de NOT IN con un ejemplo pequeño?

### TJ14 · Diseñar restricciones para una tabla nueva

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [CREATE TABLE](../../modules/m06/create-table/README.es.md) · [NOT NULL y DEFAULT](../../modules/m06/not-null-default/README.es.md) · [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

**Pregunta:** Debe crear una tabla warehouses con código, nombre y capacidad. Explique qué restricciones añadiría y por qué.

**Respuesta modelo:** Una clave primaria warehouse_id para identificar filas; code NOT NULL UNIQUE por ser el identificador de negocio; name NOT NULL; capacity INTEGER NOT NULL CHECK (capacity >= 0), quizá con DEFAULT si tiene sentido. Las restricciones mantienen las reglas en la base, así que toda aplicación y edición manual las cumple. Pruébelas con inserciones que deben fallar, como un código duplicado o una capacidad negativa, en ambos motores.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Elige PRIMARY KEY, NOT NULL, UNIQUE y CHECK de forma adecuada
- J: Explica por qué las reglas van en la base además de en la aplicación
- V: Prueba cada restricción con una inserción que debe fallar
- S: Crea y prueba la tabla en una base desechable

**Errores comunes**

- Validar solo en la aplicación

**Profundización:** ¿Qué inserción ejecutaría para demostrar que cada restricción funciona?

### TJ15 · Ejecutar un UPDATE con seguridad

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [INSERT](../../modules/m07/insert/README.es.md) · [UPDATE](../../modules/m07/update/README.es.md) · [DELETE](../../modules/m07/delete/README.es.md)

**Pregunta:** Debe subir un 10 % el precio de los tres productos de cable. Explique cómo lo haría con seguridad.

**Respuesta modelo:** Primero ejecute un SELECT con el mismo WHERE (category_id = 1) y confirme que devuelve exactamente los tres productos. Después, dentro de una transacción, ejecute UPDATE products SET unit_price_cents = round(unit_price_cents * 1.1) WHERE category_id = 1, compruebe el número de filas afectadas y los nuevos valores y haga COMMIT solo si coinciden; si no, ROLLBACK. Decida antes la regla de redondeo, porque los céntimos enteros necesitan un redondeo explícito.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Usa un SELECT equivalente, una transacción y una regla de redondeo explícita
- J: Explica por qué la previsualización y la transacción reducen el riesgo
- V: Comprueba el número de filas afectadas antes del COMMIT
- S: Menciona una copia o los valores antiguos registrados antes de escribir

**Errores comunes**

- Ejecutar UPDATE sin previsualizar el WHERE

**Profundización:** ¿Cómo desharía el cambio si notara un error después del COMMIT?

### TJ16 · Explicar qué garantiza una transacción

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

**Pregunta:** Registrar una venta inserta un pedido, sus artículos y un movimiento de stock. Explique por qué estas sentencias deben ejecutarse en una transacción y qué pasa si falla la segunda inserción.

**Respuesta modelo:** Una transacción hace atómico el grupo: o se confirman todas las sentencias o ninguna. Si falla la inserción de los artículos, la aplicación hace rollback y el pedido y el movimiento también desaparecen, así que los datos nunca muestran una venta sin artículos ni stock. Los cambios confirmados son duraderos, y el aislamiento impide que otras sesiones vean la venta a medias. Sin transacción cada sentencia se confirma sola y un fallo deja datos parciales.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica atomicidad, durabilidad y aislamiento en este escenario
- J: Justifica el agrupamiento por la regla de negocio de que una venta es todo o nada
- V: Prueba un fallo forzado y comprueba que no quedan filas parciales
- S: Mantiene las transacciones cortas y gestiona el error explícitamente

**Errores comunes**

- Suponer que un error deshace automáticamente sentencias anteriores sin transacción

**Profundización:** ¿Cómo queda una transacción de PostgreSQL después de que falla una sentencia?

### TJ17 · Explicar por qué una columna separada por comas es un problema

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Primera forma normal](../../modules/m08/first-normal-form/README.es.md) · [De los requisitos a las entidades](../../modules/m08/requirements-to-entities/README.es.md)

**Pregunta:** Una tabla orders tiene una columna products = 'CAB-001,OFF-001'. Explique los problemas y un modelo mejor.

**Respuesta modelo:** La columna incumple la primera forma normal: un campo guarda una lista. No se puede imponer que cada SKU exista, guardar cantidad o precio por producto, indexar los productos ni consultar "pedidos que contienen CAB-001" sin una búsqueda frágil en texto. Modele una tabla order_items separada con order_id y product_id como claves foráneas, cantidad y precio unitario, y una clave primaria compuesta. Migre dividiendo las cadenas en un script probado y comparando recuentos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Identifica la violación de la 1FN y sus consecuencias
- J: Propone una tabla asociativa con claves, cantidad y precio
- V: Planea verificar la migración comparando recuentos
- S: Migra sobre una copia y conserva la columna antigua hasta verificar

**Errores comunes**

- Mantener la lista y buscar con LIKE '%CAB-001%'

**Profundización:** ¿Cuál sería la clave primaria de order_items, y por qué?

### TJ18 · Modelar una relación muchos a muchos

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Relaciones muchos a muchos](../../modules/m08/many-to-many/README.es.md) · [Diagramas ER y cardinalidad](../../modules/m08/er-diagrams/README.es.md)

**Pregunta:** Un producto puede venir de varios proveedores y un proveedor vende muchos productos, cada par con su propio precio. Explique cómo lo modelaría.

**Respuesta modelo:** Cree una tabla asociativa, por ejemplo supplier_products, con product_id y supplier_id como claves foráneas y una clave primaria compuesta (product_id, supplier_id) para que cada par aparezca una vez. Los atributos del par, como el precio del proveedor o el plazo, viven en esa tabla, no en products ni en suppliers. En un diagrama ER la asociativa aparece como el lado muchos de dos relaciones uno a muchos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Diseña una tabla asociativa con dos claves foráneas y clave compuesta
- J: Coloca los atributos del par en la asociativa y explica por qué
- V: Comprueba que se rechazan los pares duplicados
- S: Confirma la regla de negocio (¿un precio por par?) con los interesados

**Errores comunes**

- Guardar el precio en products, perdiendo los precios por proveedor

**Profundización:** ¿Cómo encontraría el proveedor más barato de cada producto?

### TJ19 · Explicar qué hace un índice y cuánto cuesta

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md) · [Cómo se ejecuta una consulta](../../modules/m09/query-execution/README.es.md)

**Pregunta:** Un compañero sugiere crear un índice en todas las columnas "para que las consultas sean rápidas". Explique qué hace un índice y por qué es mala idea.

**Respuesta modelo:** Un índice B-tree guarda una copia ordenada de algunas columnas con punteros a las filas, así que el motor encuentra las filas coincidentes sin recorrer toda la tabla. Cada índice cuesta espacio en disco y debe actualizarse en cada INSERT, UPDATE y DELETE, y los índices sin uso solo añaden coste. Indexe las columnas por las que consultas reales y frecuentes filtran, unen u ordenan, y confirme con EXPLAIN que el plan usa el índice.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica la estructura ordenada, búsquedas más rápidas y el coste de escritura
- J: Elige índices a partir de patrones reales de consulta
- V: Usa EXPLAIN para confirmar que se usa el índice
- S: Discrepa de forma constructiva con evidencia en lugar de opinión

**Errores comunes**

- Creer que los índices no tienen coste

**Profundización:** ¿Cómo comprobaría si una consulta usa un índice nuevo?

### TJ20 · Explicar la inyección SQL y los parámetros

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Inyección SQL](../../modules/m10/sql-injection/README.es.md) · [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md)

**Pregunta:** Un formulario de búsqueda construye el SQL como "SELECT * FROM products WHERE name = '" + texto + "'". Explique el riesgo y la corrección.

**Respuesta modelo:** Concatenar la entrada permite al usuario cambiar la propia sentencia: una comilla en el texto cierra la cadena y el resto se convierte en SQL, que puede leer o modificar otros datos. Use consultas parametrizadas, como marcadores ? en sqlite3 de Python o %s en psycopg, para que el valor se envíe aparte y nunca se interprete como SQL. Ejecute además la aplicación con un rol que tenga solo los privilegios necesarios y pruebe con entradas que contengan comillas.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica cómo la concatenación cambia la sentencia y cómo los parámetros lo impiden
- J: Añade el mínimo privilegio como defensa en profundidad
- V: Prueba con una entrada inofensiva con comillas en una base desechable
- S: No demuestra ataques contra sistemas reales

**Errores comunes**

- Confiar en escapar comillas a mano

**Profundización:** ¿Por qué no se puede pasar un nombre de tabla o columna como parámetro, y qué hacer entonces?

### TJ21 · Gestionar la contraseña de la base en un proyecto

Dificultad: Intermedia · Seniority recomendado: Junior.

Referencias curriculares: [Configuración de conexión y secretos](../../modules/m10/connection-secrets/README.es.md) · [Datos sensibles y privacidad](../../modules/m10/data-privacy/README.es.md)

**Pregunta:** Un proyecto nuevo guarda la contraseña de PostgreSQL en config.py, que está en Git. Explique qué cambiaría.

**Respuesta modelo:** Los secretos no deben estar en el repositorio: cualquiera con acceso, y cada clon y copia, tiene ahora la contraseña. Muévala a una variable de entorno o a un archivo local de secretos ignorado por Git, como un archivo pgpass con permisos estrictos, y documente solo el nombre de la variable. Como la contraseña ya está en el historial, rótela; borrar el archivo en un commit nuevo no la elimina del historial. Nunca imprima el secreto en registros ni errores.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Saca el secreto del código al entorno o a un archivo ignorado
- J: Explica por qué hace falta rotarla después de un commit
- V: Comprueba un error claro sin imprimir el secreto
- S: Comunica la filtración en lugar de ocultarla

**Errores comunes**

- Creer que borrar el archivo resuelve la filtración

**Profundización:** ¿Cómo comprobaría que la aplicación falla de forma clara cuando falta la variable?

### TJ22 · Explicar qué hace fiable una copia de seguridad

Dificultad: Intermedia · Seniority recomendado: Junior.

Referencias curriculares: [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md)

**Pregunta:** Un equipo copia el archivo de SQLite cada noche con la aplicación en marcha y nunca lo ha restaurado. Explique los riesgos y una rutina mejor.

**Respuesta modelo:** Copiar el archivo durante escrituras puede capturar un estado inconsistente, y una copia sin probar es solo una esperanza. Use un método consistente: VACUUM INTO 'backup.db' o la API de copia de SQLite, y pg_dump en PostgreSQL. Guarde las copias lejos del original, conserve varias generaciones y restaure con regularidad en un lugar desechable, luego compruebe la integridad (PRAGMA integrity_check) y los recuentos de filas. Proteja las copias como los datos vivos, porque contienen los mismos datos personales.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Menciona métodos de copia consistentes para ambos motores
- J: Explica generaciones, almacenamiento separado y protección
- V: Restaura en un lugar desechable y comprueba integridad y recuentos
- S: Nunca prueba una restauración sobre la base en uso

**Errores comunes**

- Dar la copia por buena porque el comando de copia terminó sin error

**Profundización:** ¿Con qué frecuencia probaría una restauración, y qué comprobaría?

### TJ23 · Describir un proyecto SQL que mostraría en una entrevista

Dificultad: Intermedia · Seniority recomendado: Junior.

Referencias curriculares: [Base de catálogo de inventario](../../projects/inventory-catalog-database/README.es.md) · [Limpieza y validación de datos](../../projects/data-cleanup-validation/README.es.md)

**Pregunta:** Usando el proyecto de catálogo de inventario o de limpieza de datos, explique qué construyó, una decisión que tomó y cómo comprobó que funcionaba.

**Respuesta modelo:** Una buena respuesta es concreta: nombra las tablas y la pregunta que responde el proyecto, una decisión y la alternativa considerada, por ejemplo una restricción CHECK frente a validar en un script, y la evidencia, como consultas fijas con resultados esperados, filas inválidas rechazadas y recuentos antes y después de una limpieza. También indica una limitación con honestidad, como que los datos son ficticios o que solo se probó en SQLite.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Describe con precisión el esquema y las preguntas que responde
- J: Explica una decisión con su alternativa y su compromiso
- V: Muestra evidencia concreta de corrección
- S: Indica las limitaciones con honestidad y usa solo datos ficticios

**Errores comunes**

- Describir el proyecto solo en términos generales, sin decisión ni evidencia

**Profundización:** ¿Qué cambiaría si empezara el proyecto de nuevo?

### TJ24 · Explicar cómo guardar y comparar fechas de forma portable

Dificultad: Fundamental · Seniority recomendado: Junior.

Referencias curriculares: [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md) · [Tipos de datos esenciales](../../modules/m01/data-types/README.es.md)

**Pregunta:** Un informe filtra los pedidos de enero con WHERE ordered_on LIKE '2026-01%'. Explique cómo se guardan las fechas en SQLite y PostgreSQL y cómo escribiría el filtro.

**Respuesta modelo:** SQLite no tiene tipo fecha: las fechas suelen ser texto ISO 8601 como '2026-01-05', que se ordena y compara correctamente como texto, y las funciones de fecha trabajan con ese formato. PostgreSQL tiene un tipo DATE real con validación. LIKE solo funciona por casualidad sobre el texto de SQLite y no es válido sobre un DATE de PostgreSQL sin conversión. Use un rango semiabierto que funciona en ambos: ordered_on >= '2026-01-01' AND ordered_on < '2026-02-01'. Aprovecha los índices y sirve para meses de cualquier longitud.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica el texto ISO en SQLite y el tipo DATE en PostgreSQL
- J: Prefiere un rango semiabierto portable y que aprovecha índices
- V: Prueba el filtro en ambos motores incluidos los límites del mes
- S: Menciona validar los formatos de fecha cuando los datos vienen de fuera

**Errores comunes**

- Guardar las fechas como texto en un formato local como 05/01/2026

**Profundización:** ¿Por qué un rango semiabierto es más seguro que BETWEEN para marcas de tiempo?

## Mid-level

### TM01 · Explicar cuándo usar una CTE

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Common table expressions](../../modules/m05/common-table-expressions/README.es.md) · [Tablas derivadas](../../modules/m05/derived-tables/README.es.md)

**Pregunta:** Una consulta de informe tiene tres subconsultas anidadas y nadie puede revisarla. Explique cómo podrían ayudar las CTE y qué no cambian.

**Respuesta modelo:** Una CTE da nombre a cada paso con WITH, así que la consulta se lee de arriba abajo, cada paso se puede ejecutar y comprobar por separado y un paso se puede referenciar más de una vez. No hace correcta la consulta ni necesariamente más rápida: ambos motores pueden expandir la CTE o materializarla, y PostgreSQL permite elegir con MATERIALIZED o NOT MATERIALIZED. Refactorice paso a paso y compare el resultado final con el original antes de sustituirlo.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica pasos con nombre, reutilización y que la semántica no cambia
- J: Separa legibilidad de rendimiento y menciona las opciones de materialización
- V: Compara resultados antiguos y nuevos conservando los duplicados, por ejemplo EXCEPT ALL en ambos sentidos en PostgreSQL o recuentos agrupados con EXCEPT en cualquier motor
- S: Propone la refactorización en un cambio revisable en lugar de reescribir sobre la marcha

**Errores comunes**

- Afirmar que las CTE siempre mejoran el rendimiento

**Profundización:** ¿Cómo demostraría que la consulta refactorizada devuelve las mismas filas?

### TM02 · Explicar funciones de ventana frente a GROUP BY

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md) · [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

**Pregunta:** Explique la diferencia entre GROUP BY y una función de ventana usando "cada producto con el precio medio de su categoría".

**Respuesta modelo:** GROUP BY colapsa las filas en una por grupo, así que se pierden los detalles del producto salvo que se una el resumen de vuelta. Una función de ventana como avg(unit_price_cents) OVER (PARTITION BY category_id) calcula el valor del grupo y conserva todas las filas, así que cada producto muestra su precio y la media de su categoría. Las ventanas se ejecutan después de WHERE y GROUP BY, así que para filtrar por su resultado se envuelve la consulta en una subconsulta o CTE.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Contrasta colapsar grupos con conservar filas más un valor de grupo
- J: Explica el orden de evaluación y la necesidad de envolver para filtrar
- V: Comprueba a mano la media de una categoría
- S: Elige la forma más clara para el lector, no la más ingeniosa

**Errores comunes**

- Intentar usar una función de ventana dentro de WHERE

**Profundización:** ¿Cómo conservaría solo los productos por encima de la media de su categoría?

### TM03 · Elegir entre row_number, rank y dense_rank

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

**Pregunta:** Los responsables de producto quieren "los 2 mejores productos por categoría en ingresos". Dos productos empatan. Explique qué función de ranking usaría y por qué.

**Respuesta modelo:** row_number da posiciones únicas, así que exactamente dos filas por categoría, con los empates resueltos por el desempate que añada en ORDER BY; rank da la misma posición a valores iguales y salta la siguiente, así que un empate puede devolver tres filas; dense_rank no salta. La elección es una regla de negocio: pregunte si deben aparecer todos los empatados. Con row_number, añada un desempate único como product_id al ORDER BY de la ventana para que las reejecuciones elijan las mismas filas; con rank o dense_rank, mantenga la ventana ordenada solo por ingresos, porque un desempate único ahí desharía los empates que quería conservar, y use product_id solo en el ORDER BY externo para una presentación estable.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Describe correctamente el comportamiento de las tres con empates
- J: Trata la elección como regla de negocio y la confirma
- V: Prueba con un empate deliberado
- S: Documenta la regla de empate en el informe

**Errores comunes**

- Elegir una función sin preguntar cómo tratar los empates
- Añadir un desempate único al ORDER BY de la ventana de rank o dense_rank, lo que elimina los empates

**Profundización:** ¿Qué resultado daría cada función para los precios 30, 20, 20, 10?

### TM04 · Explicar totales acumulados y comparaciones entre periodos

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md) · [LAG, LEAD y comparaciones entre períodos](../../modules/m05/lag-lead/README.es.md)

**Pregunta:** Finanzas quiere los ingresos diarios, un total acumulado y la variación respecto al día anterior. Explique cómo lo construiría y qué puede salir mal.

**Respuesta modelo:** Agregue primero a una fila por día y luego aplique sum(revenue) OVER (ORDER BY day ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) y revenue - lag(revenue) OVER (ORDER BY day). Trampas: el marco RANGE por defecto agrupa las filas con claves iguales, los días sin ventas no aparecen, así que lag compara con el último día con ventas, y los pedidos cancelados deben excluirse de forma coherente. Una CTE de calendario con LEFT JOIN rellena los huecos cuando se exige el día anterior del calendario.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Usa agregación, marco ROWS y lag correctamente
- J: Explica la elección del marco y el significado de los huecos
- V: Comprueba que el último total acumulado es igual a la suma total
- S: Aclara con finanzas qué pedidos cuentan y cómo se muestran los huecos

**Errores comunes**

- Aplicar la ventana antes de agregar a una fila por día

**Profundización:** ¿Cómo incluiría los días sin ventas?

### TM05 · Explicar una CTE recursiva para una jerarquía

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.es.md)

**Pregunta:** Las categorías tienen ahora parent_id. Explique cómo listaría una categoría y todos sus descendientes, y cómo protegería la consulta de datos malos.

**Respuesta modelo:** Use WITH RECURSIVE: el ancla selecciona la categoría inicial, la parte recursiva une las categorías cuyo parent_id está en el paso anterior y UNION ALL las combina, añadiendo una columna de profundidad. Un ciclo en parent_id entraría en un bucle infinito, y UNION por sí solo no lo impide aquí: elimina solo filas idénticas, y la columna de profundidad, que cambia, convierte cada nueva visita en una fila distinta. Deténgalo con un límite de profundidad o una comprobación de la ruta visitada (la columna o array de ruta no debe contener ya el siguiente id); PostgreSQL ofrece además la cláusula CYCLE. Añada una clave foránea en parent_id y un CHECK de que la categoría no es su propio padre, pero aún permiten un ciclo entre dos categorías, así que la consulta necesita su propia protección de todos modos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Describe ancla, paso recursivo y terminación
- J: Justifica la protección contra ciclos y las restricciones en parent_id
- V: Prueba con un árbol pequeño y un ciclo deliberado
- S: Mantiene un límite de profundidad como red de seguridad en servidores compartidos

**Errores comunes**

- Ignorar la posibilidad de ciclos
- Confiar en UNION para detener un ciclo mientras arrastra una columna de profundidad o ruta

**Profundización:** ¿Cómo mostraría la ruta completa desde la raíz hasta cada categoría?

### TM06 · Añadir una columna NOT NULL a una tabla con datos

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md) · [ALTER TABLE](../../modules/m06/alter-table/README.es.md)

**Pregunta:** Los productos necesitan una nueva columna obligatoria weight_grams. La tabla ya tiene filas. Explique una migración segura en ambos motores.

**Respuesta modelo:** Añadir una columna NOT NULL sin valor por defecto falla en las filas existentes. O se añade con un DEFAULT razonable, o se añade admitiendo NULL, se rellenan los valores reales y después se impone NOT NULL: PostgreSQL permite ALTER COLUMN ... SET NOT NULL, mientras SQLite no puede añadir esa restricción después y necesita la reconstrucción de tabla documentada (crear tabla nueva, copiar, eliminar, renombrar) en una transacción con las claves foráneas comprobadas. Ejecútelo en una copia, verifique recuentos y NULL y mantenga un script de reversión.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica por qué falla el cambio directo y la secuencia ampliar-rellenar-imponer
- J: Indica la limitación de reconstrucción de SQLite y la alternativa de PostgreSQL
- V: Verifica que no quedan NULL y que los recuentos coinciden
- S: Prueba sobre una copia y mantiene un camino de reversión

**Errores comunes**

- Usar un valor por defecto falso como 0 que oculta pesos ausentes

**Profundización:** ¿Por qué un valor por defecto 0 puede ser peor que un NULL temporal?

### TM07 · Decidir entre una vista y una columna generada

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Vistas](../../modules/m06/views/README.es.md) · [Columnas generadas](../../modules/m06/generated-columns/README.es.md)

**Pregunta:** Varios informes repiten quantity * unit_price_cents y los mismos filtros. Explique cuándo usaría una vista y cuándo una columna generada.

**Respuesta modelo:** Una columna generada calcula un valor a partir de otras columnas de la misma fila, como line_total_cents, y lo mantiene coherente automáticamente; sirve para una fórmula simple por fila y se puede indexar (SQLite indexa columnas generadas virtuales o almacenadas; PostgreSQL, solo las almacenadas). Una vista guarda una consulta, así que puede unir tablas y aplicar filtros comunes como excluir pedidos cancelados, dando a los informes una definición única. Ninguna guarda verdad adicional: la vista se recalcula al consultarla, y cambiarla puede afectar a todos los informes que dependen de ella.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Distingue valores calculados por fila de consultas guardadas
- J: Elige cada uno por alcance y coste de mantenimiento
- V: Compara las salidas de los informes antes y después de introducir la vista
- S: Comunica el cambio de la vista a los responsables de los informes dependientes

**Errores comunes**

- Creer que una vista guarda una copia de los datos

**Profundización:** ¿Qué comprobaciones haría antes de cambiar una vista usada por varios informes?

### TM08 · Explicar un upsert idempotente

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [UPSERT con ON CONFLICT](../../modules/m07/upsert/README.es.md) · [RETURNING](../../modules/m07/returning/README.es.md)

**Pregunta:** Una importación nocturna de precios de proveedores a veces se ejecuta dos veces. Explique cómo cargaría los datos para que una segunda ejecución no cause duplicados ni errores.

**Respuesta modelo:** Dé al destino una clave que identifique la fila, por ejemplo UNIQUE (supplier_id, sku), y use INSERT ... ON CONFLICT (supplier_id, sku) DO UPDATE SET price = excluded.price, que admiten ambos motores. Ejecutarlo otra vez actualiza las filas a los mismos valores en lugar de insertar duplicados. Envuelva el lote en una transacción, use RETURNING o un recuento de cambios para registrar cuántas filas se insertaron o actualizaron y añada un WHERE en el update si no se deben tocar las filas sin cambios.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Usa una clave única con ON CONFLICT DO UPDATE y excluded
- J: Explica la idempotencia y la carrera en comprobar-e-insertar
- V: Ejecuta la importación dos veces en una prueba y compara recuentos
- S: Registra los recuentos de insertadas y actualizadas para los operadores

**Errores comunes**

- Comprobar la existencia con un SELECT y después INSERT, lo que provoca una carrera con concurrencia

**Profundización:** ¿Por qué SELECT-y-después-INSERT es inseguro con dos importadores a la vez?

### TM09 · Explicar savepoints para recuperación parcial

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Savepoints y recuperación de errores](../../modules/m07/savepoints/README.es.md) · [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

**Pregunta:** Una importación de 1.000 filas debe saltar las inválidas pero conservar las válidas en una transacción. Explique cómo ayudan los savepoints y sus límites.

**Respuesta modelo:** Dentro de la transacción externa, ponga un SAVEPOINT antes de cada fila o lote pequeño; ante un error, ROLLBACK TO SAVEPOINT deshace solo esa parte y la transacción puede continuar, algo que PostgreSQL rechazaría después de un error. Registre cada fila rechazada con su motivo. La importación completa sigue confirmándose o deshaciéndose como una unidad. Los savepoints añaden coste, así que validar los datos antes de insertar, o cargar en una tabla de staging, suele ser más simple en lotes grandes.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica savepoint, rollback to savepoint y continuar la transacción
- J: Sopesa savepoints frente a validación o staging
- V: Comprueba filas aceptadas más rechazadas contra la entrada
- S: Informa de las filas rechazadas con motivos en lugar de descartarlas en silencio

**Errores comunes**

- Creer que ROLLBACK TO SAVEPOINT termina la transacción

**Profundización:** ¿Cuándo sería una tabla de staging el mejor diseño?

### TM10 · Explicar una actualización perdida y cómo evitarla

Dificultad: Avanzada · Seniority recomendado: Mid-level.

Referencias curriculares: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

**Pregunta:** Dos dependientes leen stock = 10, cada uno vende 3 unidades y escribe stock = 7. Explique qué salió mal y dos formas de evitarlo en PostgreSQL.

**Respuesta modelo:** Es una actualización perdida: ambos leyeron el mismo valor y la segunda escritura sobrescribió la primera, así que salieron 6 unidades pero el stock muestra 7. Evítelo actualizando respecto al valor actual en una sola sentencia, UPDATE stock SET quantity = quantity - 3 WHERE ... AND quantity >= 3, comprobando las filas afectadas; o bloqueando la fila con SELECT ... FOR UPDATE antes de calcular; o con comprobación optimista mediante una columna de versión. Un CHECK (quantity >= 0) respalda cualquier enfoque.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Nombra la actualización perdida y explica el entrelazado
- J: Compara update atómico, bloqueo de fila y comprobación optimista
- V: Lo reproduce con dos sesiones en una base desechable
- S: Añade una restricción en la base para que los errores fallen de forma visible

**Errores comunes**

- Confiar en READ COMMITTED para evitar la sobrescritura

**Profundización:** ¿Cómo reproduciría el problema con dos sesiones de psql?

### TM11 · Explicar la normalización con una anomalía concreta

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Segunda y tercera formas normales](../../modules/m08/second-third-normal-forms/README.es.md) · [BCNF y cuándo detenerse](../../modules/m08/bcnf-and-limits/README.es.md)

**Pregunta:** Una tabla order_items también guarda customer_name y category_name. Explique las anomalías que causa y cómo las corrige la normalización.

**Respuesta modelo:** customer_name lo determina el cliente (order_id → customer_id → customer_name) y category_name la categoría del producto (product_id → category_id → category_name): ninguno depende de la línea del pedido en sí, así que son dependencias parciales y transitivas. Renombrar un cliente exige actualizar muchas filas (anomalía de actualización), una categoría sin productos no se puede guardar (anomalía de inserción) y borrar la última línea pierde información (anomalía de borrado). Mover cada hecho a la tabla cuya clave lo determina las elimina: el nombre a customers, con orders guardando solo customer_id, y el nombre de la categoría a categories, con products guardando solo category_id. Mover customer_name a orders no bastaría, porque un cliente con varios pedidos seguiría repitiendo el nombre. Los joins reconstruyen el informe.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Identifica las dependencias y las tres anomalías
- J: Mueve cada hecho a la tabla cuya clave lo determina
- V: Comprueba que el informe con joins coincide con el antiguo
- S: Distingue los valores históricos que deben copiarse, como el precio de venta

**Errores comunes**

- Recitar definiciones de formas normales sin ejemplo
- Mover customer_name a orders, lo que aún lo repite en cada pedido del mismo cliente

**Profundización:** ¿Cuándo mantendría un valor copiado a propósito?

### TM12 · Justificar una desnormalización

Dificultad: Avanzada · Seniority recomendado: Mid-level.

Referencias curriculares: [Compromisos de la desnormalización](../../modules/m08/denormalization/README.es.md) · [Revisar un modelo de datos](../../modules/m08/model-review/README.es.md)

**Pregunta:** Un panel lee el stock total por producto miles de veces por minuto y sumar stock_movements es lento. Explique cuándo se justifica una columna de stock desnormalizada y cómo mantenerla correcta.

**Respuesta modelo:** Primero mida: un índice en stock_movements(product_id) o una consulta de resumen pueden bastar. Si no, guarde el stock actual en una columna o tabla resumen y actualícelo en la misma transacción que cada movimiento, para que ambos cambien juntos; un trigger puede imponerlo. Los movimientos siguen siendo la fuente de verdad, así que programe una conciliación que compare el valor guardado con sum(quantity) y avise de las diferencias. Documente el hecho duplicado y quién lo mantiene.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Mantiene los movimientos como fuente de verdad y actualiza la copia de forma transaccional
- J: Justifica el cambio con el coste medido frente a alternativas
- V: Añade una comprobación de conciliación con alertas
- S: Documenta la responsabilidad del valor duplicado

**Errores comunes**

- Desnormalizar antes de medir

**Profundización:** ¿Cómo sería su consulta de conciliación?

### TM13 · Leer un plan de ejecución

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md) · [Cómo se ejecuta una consulta](../../modules/m09/query-execution/README.es.md)

**Pregunta:** Una consulta que filtra pedidos por customer_id es lenta. Explique cómo usaría EXPLAIN en SQLite y PostgreSQL para entender por qué.

**Respuesta modelo:** En SQLite, EXPLAIN QUERY PLAN muestra SCAN orders cuando se lee toda la tabla y SEARCH orders USING INDEX cuando se usa un índice. En PostgreSQL, EXPLAIN muestra nodos como Seq Scan o Index Scan con filas y coste estimados, y EXPLAIN ANALYZE ejecuta la consulta y añade filas y tiempo reales. Un recorrido completo con un filtro selectivo sugiere que falta un índice en customer_id; una gran diferencia entre filas estimadas y reales sugiere estadísticas desactualizadas. Lea el plan desde los nodos más internos hacia fuera.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Lee nodos de recorrido frente a índice en ambos motores
- J: Relaciona la evidencia del plan con una hipótesis, como un índice ausente o estadísticas desactualizadas
- V: Compara filas estimadas y reales con EXPLAIN ANALYZE sobre una copia
- S: Sabe que EXPLAIN ANALYZE ejecuta la sentencia y envuelve las escrituras en un rollback

**Errores comunes**

- Ejecutar EXPLAIN ANALYZE sobre un DELETE en producción para medirlo

**Profundización:** ¿Por qué el planificador podría elegir aún un recorrido completo en una tabla diminuta?

### TM14 · Diseñar un índice compuesto

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md) · [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md)

**Pregunta:** La consulta más frecuente es WHERE customer_id = ? AND ordered_on >= ? ORDER BY ordered_on. Explique el índice que crearía y a qué consultas no ayudaría.

**Respuesta modelo:** Cree un índice en (customer_id, ordered_on): primero las columnas de igualdad, después la de rango u ordenación, para que el motor busque un cliente y lea las fechas ya ordenadas. No ayuda a un filtro solo por ordered_on, porque falta la columna inicial, ni a predicados que envuelven la columna en una función, como date(ordered_on) = ?, salvo que coincida un índice de expresión. Confírmelo con EXPLAIN y elimine un índice de una sola columna en customer_id que pase a ser redundante.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Ordena las columnas con igualdad primero y luego rango u ordenación
- J: Explica la regla del prefijo izquierdo y los predicados con funciones
- V: Lo confirma con EXPLAIN sobre datos representativos
- S: Considera el coste de escritura y elimina índices redundantes

**Errores comunes**

- Poner primero la columna de rango

**Profundización:** ¿Serviría igual (ordered_on, customer_id) para esta consulta? ¿Por qué?

### TM15 · Diagnosticar un problema de consultas N+1

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Consultas N+1 y procesamiento por lotes](../../modules/m09/n-plus-one/README.es.md)

**Pregunta:** Una página de lista de pedidos ejecuta una consulta para los pedidos y después una consulta por pedido para sus artículos. Es lenta con 500 pedidos. Explique el problema y la corrección.

**Respuesta modelo:** Es el patrón N+1: 501 viajes de ida y vuelta cuyo coste por consulta domina, aunque cada consulta sea rápida. Obtenga los artículos en una sola consulta, con JOIN o WHERE order_id IN (...) sobre los IDs de la página, y agrúpelos en la aplicación, o agregue en SQL. Mida contando las consultas por petición antes y después, y mantenga la paginación para que la consulta única siga acotada.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica el coste de los viajes de ida y vuelta y la forma N+1
- J: Elige una obtención basada en conjuntos y explica el compromiso con el tamaño de la respuesta
- V: Mide las consultas por petición antes y después
- S: Mantiene los resultados acotados con paginación

**Errores comunes**

- Añadir un índice y mantener las 501 consultas

**Profundización:** ¿Cómo detectaría patrones N+1 antes de que los usuarios lo noten?

### TM16 · Explicar la paginación por OFFSET frente a por clave

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Paginación por clave](../../modules/m09/keyset-pagination/README.es.md)

**Pregunta:** Un feed de actividad usa LIMIT 20 OFFSET n y la página 500 es lenta; los usuarios también ven filas repetidas cuando llegan pedidos nuevos. Explique por qué y proponga un enfoque mejor.

**Respuesta modelo:** OFFSET sigue leyendo y descartando todas las filas anteriores, así que el coste crece con el número de página, y las inserciones desplazan las posiciones, de modo que se repiten o se saltan filas. La paginación por clave recuerda la clave de ordenación de la última fila y pide las filas posteriores, por ejemplo WHERE (ordered_on, order_id) < (?, ?) ORDER BY ordered_on DESC, order_id DESC LIMIT 20, apoyada en un índice sobre esas columnas. No permite saltar a un número de página arbitrario, lo que suele ser aceptable en feeds.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica el coste y la inestabilidad de OFFSET
- J: Diseña una condición por clave con desempate único e índice
- V: Comprueba que las páginas consecutivas no se solapan ni saltan filas
- S: Explica la pérdida del acceso aleatorio al equipo de producto

**Errores comunes**

- Usar paginación por clave sobre una clave no única sin desempate

**Profundización:** ¿Qué cambia si los usuarios ordenan por precio en lugar de por fecha?

### TM17 · Diseñar roles con mínimo privilegio

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

**Pregunta:** Una aplicación y una herramienta de informes se conectan a PostgreSQL como propietario de la base. Explique el riesgo y los roles que crearía en su lugar.

**Respuesta modelo:** El propietario puede eliminar o modificar cualquier tabla, así que un error, una contraseña filtrada o una inyección en cualquiera de las herramientas puede destruir el esquema. Cree un rol propietario usado solo en migraciones, un rol de la aplicación con SELECT, INSERT, UPDATE y DELETE en las tablas que necesita y un rol de informes de solo lectura con SELECT. Conceda mediante roles de grupo, use ALTER DEFAULT PRIVILEGES para cubrir las tablas nuevas y verifique cada rol intentando una acción que no debe poder hacer.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Separa roles propietario, de aplicación y de solo lectura con concesiones adecuadas
- J: Explica el radio de impacto y los privilegios por defecto
- V: Lo verifica con una acción denegada en una base desechable
- S: Mantiene las contraseñas de los roles fuera del código y rota la credencial compartida antigua

**Errores comunes**

- Dar escritura a la herramienta de informes "por si acaso"

**Profundización:** ¿Cómo demostraría que el rol de informes no puede escribir?

### TM18 · Ejecutar SQL con seguridad desde un script

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Módulo sqlite3 de Python (opcional)](../../modules/m10/python-sqlite3/README.es.md) · [Scripts con psql](../../modules/m10/psql-scripting/README.es.md)

**Pregunta:** Una tarea programada ejecuta un script de psql y un script de Python con sqlite3. Ambos fallan a veces a mitad y aun así informan de éxito. Explique cómo los haría fiables.

**Respuesta modelo:** En psql, active ON_ERROR_STOP para que el primer error detenga el script con un estado de salida distinto de cero, use -X para ignorar la configuración personal y envuelva los cambios en una única transacción (BEGIN/COMMIT o --single-transaction). En Python, use parámetros, haga commit explícito o use la conexión como gestor de contexto para que los errores hagan rollback, active las claves foráneas y deje que las excepciones salgan con estado distinto de cero. El planificador debe avisar ante un estado distinto de cero, y los registros deben anotar recuentos de filas sin secretos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Menciona ON_ERROR_STOP, transacciones y el comportamiento de commit o rollback en Python
- J: Explica por qué el estado de salida importa al planificador
- V: Fuerza un error en una prueba y comprueba el estado y los datos
- S: Registra recuentos y errores sin exponer credenciales

**Errores comunes**

- Capturar toda excepción e imprimir "hecho"

**Profundización:** ¿Cómo probaría el camino de fallo?

### TM19 · Compartir datos parecidos a producción para pruebas

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Datos sensibles y privacidad](../../modules/m10/data-privacy/README.es.md) · [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md)

**Pregunta:** Un desarrollador pide una copia de la tabla de clientes para depurar en local. Explique qué proporcionaría y por qué.

**Respuesta modelo:** Los datos personales reales no deben salir del entorno controlado sin necesidad ni aprobación. Prefiera datos ficticios como el dataset de práctica, o un extracto reducido con nombres y correos sustituidos por valores sintéticos (por ejemplo customer_id || '@example.com') y solo las columnas necesarias. Revise el resultado en busca de datos personales restantes, registre quién lo recibió y cuándo debe borrarse y siga las normas de retención de la organización.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Propone datos ficticios o enmascarados limitados a las columnas necesarias
- J: Equilibra la necesidad de depuración con la privacidad y la retención
- V: Revisa el extracto en busca de datos personales restantes
- S: Registra la entrega y la fecha de borrado

**Errores comunes**

- Enviar un volcado completo de producción porque es lo más rápido

**Profundización:** ¿Cómo comprobaría que la copia enmascarada aún reproduce el error?

### TM20 · Diseñar el procesamiento de pedidos como una transacción

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Procesamiento de pedidos con transacciones](../../projects/order-processing-transactions/README.es.md)

**Pregunta:** Explique cómo enviaría un pedido: marcarlo como enviado, registrar movimientos de venta y reducir el stock, de modo que nunca se envíe dos veces ni deje el stock negativo.

**Respuesta modelo:** En una transacción: UPDATE orders SET status = 'shipped' WHERE order_id = ? AND status = 'pending' exigiendo exactamente una fila afectada, lo que hace inocuo un segundo intento; inserte un movimiento de venta por artículo; reduzca el stock con un UPDATE atómico protegido por CHECK (quantity >= 0). Cualquier fallo lo deshace todo. Pruebe los caminos de envío doble y de stock insuficiente y confirme que movimientos y stock coinciden después de cada ejecución.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Usa update de estado condicionado, movimientos y cambio atómico de stock en una transacción
- J: Explica la idempotencia y por qué las restricciones respaldan la lógica
- V: Prueba el envío doble y el stock insuficiente
- S: Devuelve un error claro en lugar de un envío parcial

**Errores comunes**

- Comprobar el estado en la aplicación y después actualizar sin condición

**Profundización:** ¿Qué debe ver quien llama cuando el stock es insuficiente?

### TM21 · Explicar un informe de ingresos a alguien no técnico

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Análisis con window functions](../../projects/window-analytics/README.es.md) · [Informes de ventas e inventario](../../projects/sales-stock-reports/README.es.md)

**Pregunta:** Su informe de participación en ingresos dice que Office Supplies es el 33,2 % de los ingresos. Un responsable pregunta por qué las participaciones suman 99,9 %. Explique su respuesta.

**Respuesta modelo:** Cada participación se redondea a un decimal por separado, así que las partes redondeadas no tienen por qué sumar exactamente 100 %; los valores sin redondear sí. Indique la regla usada (pedidos no cancelados, precios en el momento de la venta), ofrezca valores exactos o un método de redondeo que conserve el total si el informe lo exige y muestre el total base para que el responsable pueda conciliarlo. Evite jerga como funciones de ventana en la explicación.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica correctamente el redondeo independiente
- J: Explicita las reglas de negocio detrás de los números
- V: Proporciona el total base para la conciliación
- S: Comunica con claridad, sin jerga ni ajustes manuales

**Errores comunes**

- Ajustar una categoría a mano para que el total llegue al 100 %

**Profundización:** ¿Cómo comprobaría el informe contra los datos en bruto?

### TM22 · Conciliar dos fuentes de datos con operaciones de conjuntos

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md) · [Semi-joins y anti-joins](../../modules/m04/semi-anti-joins/README.es.md)

**Pregunta:** Los sistemas de almacén y de ventas exportan cada uno una lista de IDs de productos vendidos ayer. Explique cómo encontraría las diferencias en SQL.

**Respuesta modelo:** Cargue ambas en tablas y ejecute EXCEPT en los dos sentidos: ventas EXCEPT almacén muestra productos vendidos pero no movidos, y almacén EXCEPT ventas muestra lo contrario; INTERSECT muestra las coincidencias. EXCEPT elimina duplicados, así que compare cantidades con un FULL JOIN o con recuentos agregados por producto cuando los duplicados importen. NOT EXISTS da el mismo anti-join y permite devolver columnas adicionales.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Usa EXCEPT en ambos sentidos e INTERSECT correctamente
- J: Explica la eliminación de duplicados y cuándo comparar recuentos
- V: Valida con una diferencia conocida introducida en los datos de prueba
- S: Informa de las diferencias a los responsables de ambos sistemas en lugar de corregir un lado en silencio

**Errores comunes**

- Comprobar solo un sentido de la diferencia

**Profundización:** ¿Qué haría si el mismo producto apareciera dos veces en una exportación?

### TM23 · Construir un resumen tipo pivote

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Agregación condicional](../../modules/m03/conditional-aggregation/README.es.md) · [Construir informes de resumen](../../modules/m03/summary-reports/README.es.md)

**Pregunta:** Un responsable quiere una fila por cliente con columnas para los recuentos de pedidos enviados, pendientes y cancelados. Explique cómo lo escribiría de forma portable.

**Respuesta modelo:** Agrupe por cliente y use agregación condicional: sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END) AS shipped, y lo mismo para los demás estados. Funciona en ambos motores; PostgreSQL y SQLite 3.30+ también aceptan count(*) FILTER (WHERE status = 'shipped'). Empiece por customers con un LEFT JOIN para que los clientes sin pedidos muestren ceros y compruebe que las tres columnas suman el recuento de pedidos por cliente.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Escribe la agregación condicional correctamente y menciona FILTER
- J: Elige la forma portable e incluye clientes sin pedidos
- V: Comprueba que las columnas suman el total por cliente
- S: Avisa de que los estados nuevos exigen un cambio en el informe

**Errores comunes**

- Ejecutar tres consultas separadas y unirlas a mano

**Profundización:** ¿Qué pasa con el informe si se añade un estado nuevo?

### TM24 · Comparar una subconsulta correlacionada con un join

Dificultad: Intermedia · Seniority recomendado: Mid-level.

Referencias curriculares: [Subconsultas correlacionadas](../../modules/m05/correlated-subqueries/README.es.md) · [Joins con agregación](../../modules/m04/joins-with-aggregation/README.es.md)

**Pregunta:** Una consulta lista cada cliente con SELECT name, (SELECT max(ordered_on) FROM orders o WHERE o.customer_id = c.customer_id) FROM customers c. Explique cómo funciona y cuándo la reescribiría.

**Respuesta modelo:** La subconsulta es correlacionada: lógicamente se ejecuta una vez por cliente usando el customer_id de esa fila y devuelve NULL para los clientes sin pedidos. Es clara y correcta, y con un índice en orders(customer_id, ordered_on) cada búsqueda es barata. Cuando se necesitan varios valores por cliente, o el plan muestra recorridos repetidos, un LEFT JOIN con una tabla derivada agregada (una fila por cliente) lo calcula todo en una pasada. Reescríbala solo con evidencia del plan y compruebe que los resultados coinciden, incluidos los clientes sin pedidos.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica la evaluación por fila y el NULL para clientes sin pedidos
- J: Compara legibilidad, indexación y una reescritura en una pasada
- V: Usa el plan y una comparación de resultados como evidencia
- S: Evita reescrituras prematuras de consultas claras y correctas

**Errores comunes**

- Reescribir con INNER JOIN y perder a los clientes sin pedidos

**Profundización:** ¿Qué índice haría eficiente la versión correlacionada?

## Senior

### TS01 · Elegir una estrategia de aislamiento para una regla de reserva

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

**Pregunta:** Una regla dice que al menos un almacén debe seguir abierto. Dos responsables cierran almacenes distintos en el mismo instante y ambos tienen éxito. Explique la anomalía y cómo impondría la regla en PostgreSQL.

**Respuesta modelo:** Es write skew: cada transacción lee una instantánea con dos almacenes abiertos, escribe una fila distinta, y no se detecta ningún conflicto de fila con READ COMMITTED ni REPEATABLE READ. Opciones: ejecutar la comprobación y el update con SERIALIZABLE y reintentar ante un fallo de serialización; bloquear las filas de las que depende la comprobación con SELECT ... FOR UPDATE sobre todos los almacenes abiertos; o serializar la operación con un advisory lock o una única fila de guarda. Elija según la contención y la complejidad, y pruebe con dos sesiones concurrentes.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Nombra el write skew y por qué el aislamiento por instantánea no lo detecta
- J: Compara SERIALIZABLE con reintentos, bloqueos explícitos y fila de guarda
- V: Reproduce la carrera con dos sesiones antes y después de la corrección
- S: Limita los reintentos e informa de un conflicto claro al usuario

**Errores comunes**

- Suponer que REPEATABLE READ evita toda anomalía

**Profundización:** ¿Qué debe hacer la aplicación cuando SERIALIZABLE aborta una transacción?

### TS02 · Investigar una consulta que se volvió lenta de un día para otro

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md) · [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

**Pregunta:** Un informe de PostgreSQL que tardaba 200 ms ahora tarda 20 s después de una carga grande de datos. Nada del código cambió. Explique cómo lo investigaría y corregiría.

**Respuesta modelo:** Compare el plan actual con uno bueno conocido usando EXPLAIN (ANALYZE, BUFFERS) en una copia o en una consulta segura de solo lectura. Tras una carga masiva las estadísticas suelen estar desactualizadas, así que las estimaciones se alejan de las filas reales y el planificador elige un join o un recorrido malo; ejecutar ANALYZE sobre las tablas afectadas suele restaurar el plan. Revise también la hinchazón de las tablas y la actividad de autovacuum, nuevos sesgos en los datos e índices ausentes. Cambie una cosa cada vez, vuelva a medir y añada ANALYZE al procedimiento de carga para que no se repita.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Relaciona los errores de estimación con estadísticas desactualizadas y cambios de plan
- J: Prioriza hipótesis y cambia una variable cada vez
- V: Mide antes y después con la misma consulta y los mismos datos
- S: Corrige el proceso, no solo el incidente, y comunica la causa

**Errores comunes**

- Añadir índices al azar hasta que vaya más rápido

**Profundización:** ¿Cómo evitaría la misma regresión después de la próxima carga?

### TS03 · Planificar un cambio de esquema sin parada

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Migración y refactorización de esquema](../../projects/schema-migration-refactoring/README.es.md) · [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md)

**Pregunta:** Debe renombrar customers.name a full_name en PostgreSQL mientras dos versiones de la aplicación se ejecutan durante un despliegue gradual. Explique su plan.

**Respuesta modelo:** Un renombrado directo rompe la versión antigua al instante. Use ampliar y contraer: añada full_name y manténgala sincronizada con name para todos los escritores, incluidas las instancias antiguas que no conocen full_name: un trigger que copia name en inserciones y actualizaciones lo logra, mientras que las escrituras dobles solo desde la nueva versión dejan sin sincronizar las inserciones y actualizaciones de la versión antigua. Rellene las filas existentes por lotes, concilie las filas que aún difieran y luego cambie las lecturas a full_name y, cuando ya no se ejecute ninguna versión antigua, deje de escribir name y elimínela en una versión posterior. Cada paso es compatible con el anterior y reversible, usa bloqueos cortos y se verifica comparando ambas columnas antes del paso de contracción.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Describe los pasos de ampliar, migrar, cambiar y contraer
- J: Explica la compatibilidad entre versiones y la duración de los bloqueos
- V: Verifica que las columnas coinciden antes de eliminar la antigua
- S: Mantiene cada paso reversible y coordinado con el despliegue

**Errores comunes**

- Renombrar y desplegar a la vez, aceptando errores durante el despliegue
- Escribir en doble solo desde la nueva versión y cambiar las lecturas mientras las instancias antiguas aún escriben

**Profundización:** ¿Cómo rellenaría una tabla grande sin bloqueos largos?

### TS04 · Demostrar una mejora de rendimiento

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Optimización del rendimiento de consultas](../../projects/query-performance-tuning/README.es.md) · [Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md)

**Pregunta:** Un pull request reescribe una consulta de informe y añade dos índices, afirmando que es 10× más rápida. Como revisor, explique qué evidencia pediría antes de aprobar.

**Respuesta modelo:** Primero, corrección: la consulta nueva debe devolver exactamente las mismas filas sobre datos representativos, comprobadas de forma que se conserven los duplicados, porque el EXCEPT simple los elimina y aceptaría una reescritura que cambia cuántas veces aparece una fila: use EXCEPT ALL en ambos sentidos en PostgreSQL o, en cualquier motor, agrupe cada resultado por todas sus columnas con count(*) y compare esas filas agrupadas con EXCEPT en ambos sentidos, o compare las salidas completas ordenadas. Incluya casos límite como NULL y empates. Después, rendimiento: planes y tiempos de antes y después con volúmenes realistas, ejecuciones repetidas con caché caliente y fría y el coste de escritura de los índices nuevos en las inserciones. Pregunte qué índice ayuda de verdad, elimine el otro y registre el método de medición para que se pueda repetir.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Exige equivalencia de resultados más planes y tiempos
- J: Sopesa las ganancias de lectura frente al coste de escritura y mantenimiento
- V: Pide mediciones repetibles con datos realistas
- S: Da comentarios de revisión accionables en lugar de un rechazo genérico

**Errores comunes**

- Aprobar basándose en un único tiempo medido en el portátil del desarrollador
- Demostrar la equivalencia con EXCEPT simple, que oculta un cambio en el número de duplicados

**Profundización:** ¿Cómo comprobaría que los índices nuevos no ralentizan la tarea de importación?

### TS05 · Diseñar una capa segura de acceso a datos

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Capa segura de acceso a datos](../../projects/secure-data-access-layer/README.es.md) · [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

**Pregunta:** Está diseñando cómo tres servicios acceden a una base PostgreSQL con datos de clientes. Explique los controles que pondría.

**Respuesta modelo:** Un rol por servicio con solo las concesiones necesarias, objetos propiedad de un rol de migración separado y ningún superusuario compartido. Las aplicaciones usan solo consultas parametrizadas; los identificadores dinámicos vienen de listas permitidas. Las credenciales vienen de un almacén de secretos, se rotan y nunca aparecen en registros. Las tablas sensibles pueden usar vistas o seguridad a nivel de fila para limitar columnas y filas. Las conexiones usan TLS, los accesos se registran, las copias se protegen y prueban, y cada control se comprueba con una prueba de que una acción denegada falla de verdad.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Cubre roles, parámetros, secretos, límites de filas o columnas y transporte
- J: Explica la defensa en profundidad y el mínimo privilegio
- V: Prueba cada control con una acción que debe denegarse
- S: Incluye auditoría, rotación y respuesta a incidentes

**Errores comunes**

- Confiar en el perímetro de red y compartir un rol con muchos permisos

**Profundización:** ¿Cómo limitaría qué columnas puede leer el servicio de soporte?

### TS06 · Definir una estrategia de copia y recuperación

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md) · [Datos sensibles y privacidad](../../modules/m10/data-privacy/README.es.md)

**Pregunta:** El negocio dice que perder más de una hora de pedidos es inaceptable y que el sistema debe volver en un máximo de cuatro horas. Explique la estrategia de copia y recuperación que propondría para PostgreSQL.

**Respuesta modelo:** Traduzca los requisitos en objetivos: objetivo de punto de recuperación de una hora y objetivo de tiempo de recuperación de cuatro horas. Un pg_dump nocturno por sí solo no cumple un RPO de una hora, así que añada copias base conservadas con archivado continuo de WAL para recuperación a un punto en el tiempo, guardadas fuera del servidor y cifradas; así puede restaurar hasta justo antes de un DELETE accidental. Una réplica por streaming ayuda al RTO de cuatro horas como medida de disponibilidad, pero no es una copia de seguridad: repite el mismo error en segundos, así que complementa el archivo y nunca lo sustituye. Documente el procedimiento de restauración, ensáyelo con regularidad en un servidor desechable y cronométrelo, supervise las tareas de copia y aplique normas de retención y privacidad a las copias.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Asocia los requisitos a RPO y RTO y a técnicas adecuadas
- J: Explica por qué volcados, archivado de WAL y réplicas sirven a objetivos distintos
- V: Ensaya y cronometra restauraciones para demostrar el RTO
- S: Protege y conserva las copias según la política

**Errores comunes**

- Tratar una réplica como copia que protege contra borrados accidentales

**Profundización:** ¿Por qué una réplica no le protege de un DELETE por error?

### TS07 · Revisar un modelo de datos para una funcionalidad nueva

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Revisar un modelo de datos](../../modules/m08/model-review/README.es.md) · [De los requisitos a las entidades](../../modules/m08/requirements-to-entities/README.es.md)

**Pregunta:** Un equipo propone añadir devoluciones: una tabla returns con order_id, una columna de artículos en texto libre y un importe de reembolso. Explique cómo revisaría este modelo.

**Respuesta modelo:** Empiece por las preguntas que el negocio debe responder: qué unidades de qué líneas de pedido se devolvieron, por qué, cuándo y cuánto se reembolsó. Los artículos en texto libre no se pueden validar ni usar en informes, así que modele return_items referenciando la línea del pedido (order_id, product_id) con cantidad, más restricciones de que la cantidad devuelta no supera la vendida y de que los reembolsos no son negativos. Decida cómo afectan las devoluciones a los movimientos de stock, registre los motivos como lista controlada y pruebe el modelo con consultas de ejemplo antes de aprobar.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Propone artículos de devolución por línea con claves y restricciones
- J: Deriva el modelo de las preguntas de negocio y del impacto en el stock
- V: Prueba el modelo con consultas de ejemplo e inserciones inválidas
- S: Da al equipo comentarios constructivos y priorizados

**Errores comunes**

- Revisar solo nombres y tipos, no las preguntas que el modelo debe responder

**Profundización:** ¿Qué regla de aquí no se puede expresar como un CHECK simple, y cómo la impondría?

### TS08 · Planificar una migración de SQLite a PostgreSQL

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [SQLite y PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.es.md) · [Módulo sqlite3 de Python (opcional)](../../modules/m10/python-sqlite3/README.es.md)

**Pregunta:** Una aplicación se quedó pequeña para SQLite y debe pasar a PostgreSQL. Explique los riesgos que buscaría y cómo validaría la migración.

**Respuesta modelo:** Busque valores que SQLite aceptó y PostgreSQL rechaza (afinidad de tipos, texto en columnas numéricas, fechas inválidas), restricciones declaradas pero no impuestas, como claves foráneas sin el pragma, diferencias en funciones y manejo de fechas, LIKE sensible a mayúsculas e intercalación, división entera y AUTOINCREMENT frente a columnas identity. Analice primero los datos, convierta con un script explícito, ejecute las consultas de la aplicación en ambos motores comparando resultados, concilie recuentos y sumas de verificación por tabla y planifique un ensayo y una ventana de reversión.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Enumera diferencias concretas entre motores que afectan a datos y consultas
- J: Planifica el análisis de datos, la conversión explícita y un ensayo
- V: Valida con comparación de resultados y conciliación por tabla
- S: Mantiene un camino de reversión y comunica el plan de corte

**Errores comunes**

- Suponer que un volcado de un motor se carga sin cambios en el otro

**Profundización:** ¿Qué consulta ejecutaría primero para encontrar datos que PostgreSQL rechazará?

### TS09 · Gestionar deadlocks en producción

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md) · [Procesamiento de pedidos con transacciones](../../projects/order-processing-transactions/README.es.md)

**Pregunta:** Los registros de PostgreSQL muestran deadlocks ocasionales entre la tarea de envío de pedidos y una tarea de actualización de precios. Explique cómo los diagnosticaría y reduciría.

**Respuesta modelo:** La entrada de deadlock en el registro nombra ambos procesos, las sentencias y las filas bloqueadas; úsela para averiguar qué filas bloquea cada tarea y en qué orden. Los deadlocks surgen al adquirir los mismos bloqueos en órdenes opuestos, así que haga que ambas tareas bloqueen las filas en un orden coherente, como product_id ascendente, mantenga las transacciones cortas y divida los updates grandes en lotes. PostgreSQL aborta una de las transacciones, así que la aplicación debe reintentarla un número limitado de veces. Supervise el recuento de deadlocks para confirmar la corrección.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica el orden de los bloqueos como causa y lee el registro de deadlock
- J: Propone orden coherente, transacciones cortas y lotes
- V: Supervisa la tasa de deadlocks antes y después del cambio
- S: Añade reintentos limitados y evita enmascarar el problema

**Errores comunes**

- Aumentar los tiempos de espera de bloqueo y esperar que desaparezcan los deadlocks

**Profundización:** ¿Cómo reproduciría el deadlock en una prueba?

### TS10 · Resolver cifras contradictorias entre dos informes

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Trampas del agrupamiento](../../modules/m03/grouping-pitfalls/README.es.md) · [Informes de ventas e inventario](../../projects/sales-stock-reports/README.es.md)

**Pregunta:** Finanzas y Ventas presentan totales de ingresos distintos para enero a partir de la misma base. Explique cómo encontraría la causa y llegaría a una cifra única.

**Respuesta modelo:** Obtenga ambas consultas y compare sus definiciones: qué estados cuentan, si las fechas usan la fecha del pedido o del envío, precio de venta frente a precio actual, zona horaria y límites del periodo, y joins que pierden o duplican filas. Concilie paso a paso desde un total base común, por ejemplo calculando ambos totales por pedido y listando los pedidos en que difieren. Acuerde una definición documentada con ambos equipos, impleméntela una vez, por ejemplo como vista, y mantenga una comprobación de conciliación.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Enumera las diferencias de definición que suelen explicar las diferencias
- J: Concilia por pedido desde una base común
- V: Mantiene una comprobación automática de conciliación tras el acuerdo
- S: Facilita el acuerdo y documenta la definición de forma neutral

**Errores comunes**

- Elegir la cifra del equipo con más rango

**Profundización:** ¿Cómo evitaría que las definiciones vuelvan a divergir?

### TS11 · Eliminar con seguridad una tabla sin uso

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Eliminar objetos de forma segura](../../modules/m06/dropping-safely/README.es.md) · [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md)

**Pregunta:** Una tabla heredada parece no usarse y el equipo quiere eliminarla hoy. Explique el proceso que seguiría.

**Respuesta modelo:** Demuestre que no se usa antes de borrar nada: busque en el código y los scripts, compruebe vistas, claves foráneas y funciones dependientes (PostgreSQL rechaza DROP sin CASCADE cuando hay objetos dependientes) y observe estadísticas de acceso o registros durante un ciclo completo de negocio. Después haga una copia de la tabla, revoque el acceso o renómbrela durante un periodo de gracia para que cualquier usuario oculto falle de forma visible y elimínela en una migración revisada tras ese periodo. Nunca use CASCADE sin leer lo que eliminaría.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Comprueba código, dependencias y evidencias de acceso antes de eliminar
- J: Usa un periodo de gracia reversible en lugar de eliminar al instante
- V: Conserva una copia y verifica que nada se rompe durante el periodo de gracia
- S: Cuestiona el plazo con un plan claro y de bajo riesgo

**Errores comunes**

- Eliminar con CASCADE para saltarse el error de dependencia

**Profundización:** ¿Qué evidencia le convencería de que la tabla realmente no se usa?

### TS12 · Hacer que una búsqueda lenta escale

Dificultad: Avanzada · Seniority recomendado: Senior.

Referencias curriculares: [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md) · [Índices B-tree](../../modules/m09/btree-indexes/README.es.md)

**Pregunta:** Soporte busca productos con WHERE lower(name) LIKE '%' || ? || '%' y la búsqueda se vuelve más lenta a medida que crece el catálogo. Explique sus opciones en SQLite y PostgreSQL.

**Respuesta modelo:** Un comodín al inicio y una función sobre la columna impiden que un índice B-tree normal acote la búsqueda, así que se recorren todas las filas. Si la búsqueda por prefijo es aceptable, indexe la expresión lower(name): PostgreSQL puede usarla en lower(name) LIKE 'abc%' cuando el índice usa text_pattern_ops o intercalación C, mientras que SQLite la usa en el rango lower(name) >= 'abc' AND lower(name) < 'abd', pero no con LIKE. Para mantener el comportamiento actual de subcadena arbitraria, use indexación por trigramas: pg_trgm con un índice GIN en PostgreSQL y una tabla FTS5 con tokenize='trigram' en SQLite (3.34+, patrones de al menos tres caracteres). La búsqueda de texto completo por tokens (tsvector, o FTS5 con el tokenizador por defecto) es otro comportamiento: coincide con palabras, así que 'abl' no encuentra 'cable'; ofrézcala solo si soporte acepta que la búsqueda por palabras es lo que necesita. Elija según el comportamiento de búsqueda que de verdad necesitan los usuarios y compare planes y tiempos con un tamaño realista.

**Anclas de evaluación (0–2 puntos cada una)**

- C: Explica por qué el predicado impide usar un índice B-tree
- J: Compara por motor las opciones de expresión, trigramas y tokens y su comportamiento
- V: Mide planes y tiempos con un tamaño realista
- S: Aclara las necesidades de los usuarios y mantiene la consulta parametrizada

**Errores comunes**

- Añadir un índice simple en name y esperar que la búsqueda de subcadenas lo use
- Sustituir la búsqueda por subcadena por búsqueda de texto completo por tokens sin avisar a los usuarios de que el comportamiento cambia

**Profundización:** ¿Qué preguntaría a soporte antes de elegir entre búsqueda por prefijo y por subcadena?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Ejercicios SQL](../../exercises/README.es.md) · [Siguiente: Simulacro Junior](../../interviews/mocks/junior/README.es.md)
