# Quizzes Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar conceptos de nivel Mid-level con 64 quizzes deterministas

## Prerrequisitos

[El dataset de práctica de inventario](../../modules/m00/inventory-dataset/README.es.md)

## Instrucciones

Responda cada pregunta antes de abrir las respuestas. Una respuesta correcta vale un punto, cualquier otra vale cero; anote su puntuación como x/64. Las respuestas de opción única son letras de opción, las de verdadero o falso son verdadero o falso, y las de texto corto deben coincidir exactamente con un valor aceptado, o sin distinguir mayúsculas y minúsculas cuando las respuestas lo indiquen. Las consultas se refieren al dataset ficticio de práctica en una base desechable. La puntuación es una autoevaluación, no una certificación.

[Catálogo canónico](../../curriculum/assessment-catalog.json) · [Especificación técnica](../../docs/specs/quizzes-exercises/README.es.md)

## Preguntas

### QM01 · Subconsulta escalar con varias filas

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Subconsultas escalares](../../modules/m05/scalar-subqueries/README.es.md)

Una subconsulta escalar devuelve dos filas. ¿Qué ocurre?

- A. Ambos motores devuelven la primera fila
- B. PostgreSQL falla; SQLite usa la primera fila
- C. Ambos motores fallan
- D. Ambos motores devuelven NULL

### QM02 · Producto más caro

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Subconsultas escalares](../../modules/m05/scalar-subqueries/README.es.md)

¿Qué sku devuelve esta consulta?

```sql
SELECT sku FROM products WHERE unit_price_cents = (SELECT max(unit_price_cents) FROM products);
```

### QM03 · NOT IN con un NULL

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Subconsultas con IN y EXISTS](../../modules/m05/in-exists-subqueries/README.es.md)

La subconsulta de WHERE x NOT IN (SELECT y FROM t) devuelve 1 y NULL. ¿Cuántas filas pasan para x = 2?

- A. `0`
- B. `1`
- C. `2`
- D. Un error

### QM04 · Subconsulta correlacionada

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Subconsultas correlacionadas](../../modules/m05/correlated-subqueries/README.es.md)

¿Qué hace que una subconsulta sea correlacionada?

- A. Usa GROUP BY
- B. Aparece en el FROM
- C. Referencia una columna de la consulta externa
- D. Devuelve una fila

### QM05 · Por encima del promedio de la categoría

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Subconsultas correlacionadas](../../modules/m05/correlated-subqueries/README.es.md) · [Semi-joins y anti-joins](../../modules/m04/semi-anti-joins/README.es.md)

¿Qué consulta lista los productos con precio por encima del promedio de su propia categoría?

- A. `SELECT sku FROM products WHERE unit_price_cents > (SELECT avg(unit_price_cents) FROM products)`
- B. `SELECT sku FROM products p WHERE unit_price_cents > (SELECT avg(unit_price_cents) FROM products q WHERE q.category_id = p.category_id)`
- C. `SELECT sku FROM products WHERE EXISTS (SELECT avg(unit_price_cents) FROM products)`
- D. `SELECT sku FROM products WHERE unit_price_cents > avg(unit_price_cents) GROUP BY category_id`

### QM06 · Agregado de agregados

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Tablas derivadas](../../modules/m05/derived-tables/README.es.md)

¿Cómo obtener el mayor total de pedido cuando los totales salen de sum(quantity * unit_price_cents) por pedido?

- A. max(sum(quantity * unit_price_cents)) en un solo SELECT
- B. ORDER BY sum(...) sin GROUP BY
- C. HAVING max(...)
- D. Agrupar en una subconsulta y luego aplicar max

### QM07 · Por qué usar una CTE

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Common table expressions](../../modules/m05/common-table-expressions/README.es.md)

¿Cuál es el principal beneficio de WITH totals AS (...) SELECT ... FROM totals?

- A. Nombra un paso y hace legible la consulta
- B. Guarda el resultado para sesiones futuras
- C. Siempre es más rápida que una subconsulta
- D. Crea un índice

### QM08 · Conteo de CTE recursiva

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.es.md)

¿Cuántas filas devuelve esta consulta?

```sql
WITH RECURSIVE n(v) AS (SELECT 1 UNION ALL SELECT v + 1 FROM n WHERE v < 5) SELECT v FROM n;
```

### QM09 · Detener una CTE recursiva

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.es.md)

Una CTE recursiva sin condición de parada se detiene automáticamente tras 100 filas en ambos motores.

### QM10 · Ventana frente a GROUP BY

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md)

¿En qué se diferencia sum(...) OVER (PARTITION BY category_id) de GROUP BY category_id?

- A. Devuelve una fila por categoría
- B. No puede usar sum
- C. Conserva todas las filas y repite el total de la categoría
- D. Exige HAVING

### QM11 · rank frente a dense_rank

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

Los valores 30, 20, 20, 10 se clasifican en orden descendente. ¿Qué devuelve rank() para 10?

- A. `1`
- B. `2`
- C. `3`
- D. `4`

### QM12 · Producto principal por categoría

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

Necesita exactamente un producto más caro por categoría, incluso con empates. ¿Qué función sirve?

- A. `row_number()`
- B. `rank()`
- C. `dense_rank()`
- D. `count(*)`

### QM13 · Marco por defecto de la ventana

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md)

Con ORDER BY y sin cláusula de marco, ¿qué marco usa sum(...) OVER?

- A. `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW`
- B. `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`
- C. `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`
- D. La partición entera, sin orden

### QM14 · Stock acumulado

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md)

¿Cuál es el último valor del total acumulado del producto 7?

```sql
SELECT movement_id, sum(quantity) OVER (ORDER BY movement_id) FROM stock_movements WHERE product_id = 7 ORDER BY movement_id;
```

### QM15 · lag en la primera fila

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [LAG, LEAD y comparaciones entre períodos](../../modules/m05/lag-lead/README.es.md)

¿Qué devuelve lag(ordered_on) OVER (ORDER BY ordered_on) en la primera fila?

- A. La misma fecha
- B. La última fecha
- C. `NULL`
- D. Un error

### QM16 · Filtrar por el resultado de una ventana

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md)

¿Por qué falla WHERE row_number() OVER (ORDER BY sku) = 1?

- A. row_number necesita PARTITION BY
- B. Las ventanas se evalúan después del WHERE
- C. SQLite no tiene row_number
- D. = no compara enteros

### QM17 · Comportamiento de ON DELETE

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md)

order_items referencia orders con ON DELETE CASCADE. ¿Qué ocurre cuando se elimina un pedido?

- A. Sus artículos también se eliminan
- B. Sus artículos quedan con un order_id huérfano
- C. Los artículos reciben order_id NULL
- D. El borrado siempre se rechaza

### QM18 · Añadir una columna obligatoria

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [ALTER TABLE](../../modules/m06/alter-table/README.es.md)

ALTER TABLE products ADD COLUMN weight_g INTEGER NOT NULL; falla en una tabla con filas. ¿Por qué?

- A. INTEGER no se permite en ALTER TABLE
- B. No se pueden añadir columnas a tablas con datos
- C. Las filas existentes quedarían con NULL
- D. El nombre es demasiado largo

### QM19 · Límites de ALTER TABLE en SQLite

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [ALTER TABLE](../../modules/m06/alter-table/README.es.md) · [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md)

SQLite puede añadir una restricción CHECK a una tabla existente con ALTER TABLE ADD CONSTRAINT.

### QM20 · Eliminar una tabla referenciada

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Eliminar objetos de forma segura](../../modules/m06/dropping-safely/README.es.md)

En PostgreSQL, DROP TABLE categories; mientras products la referencia. ¿Qué ocurre?

- A. Se eliminan ambas tablas
- B. El borrado se rechaza
- C. products.category_id pasa a NULL
- D. Solo se eliminan las filas

### QM21 · Lo que guarda una vista

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Vistas](../../modules/m06/views/README.es.md)

¿Qué guarda una vista común?

- A. Una copia de las filas en el momento de crearla
- B. Un índice
- C. Solo permisos
- D. La definición de la consulta

### QM22 · Columnas generadas

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Columnas generadas](../../modules/m06/generated-columns/README.es.md)

Una tabla tiene total GENERATED ALWAYS AS (qty * price) STORED. ¿Qué ocurre con UPDATE t SET total = 0?

- A. Un error: las columnas generadas no se pueden asignar
- B. total pasa a 0 hasta la próxima inserción
- C. qty pasa a 0
- D. La sentencia se ignora

### QM23 · Orden de los pasos de migración

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md)

Debe renombrar una columna usada por una aplicación. ¿Qué orden es el más seguro?

- A. Renombrar y luego desplegar el código
- B. Eliminar la columna y recrearla
- C. Añadir la columna nueva, rellenar, cambiar el código, eliminar la antigua
- D. Editar directamente el archivo de la tabla

### QM24 · Nombrar la restricción

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

¿Qué palabra clave de restricción hace que la base rechace un segundo cliente con el mismo correo? Introduzca una palabra.

### QM25 · CHECK y NULL

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

CHECK (quantity > 0) rechaza una fila cuya quantity es NULL.

### QM26 · Destino de ON CONFLICT

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [UPSERT con ON CONFLICT](../../modules/m07/upsert/README.es.md)

¿A qué se refiere la lista de columnas en ON CONFLICT (sku) DO UPDATE?

- A. Columnas a actualizar
- B. Una restricción o índice único cuya violación dispara la actualización
- C. Columnas a devolver
- D. Una clave foránea

### QM27 · excluded en un upsert

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [UPSERT con ON CONFLICT](../../modules/m07/upsert/README.es.md)

En ON CONFLICT (category_id) DO UPDATE SET name = excluded.name, ¿qué es excluded.name?

- A. El nombre de la fila que intentó insertar
- B. El nombre almacenado actualmente
- C. Un nombre eliminado
- D. NULL

### QM28 · RETURNING de la nueva clave

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [RETURNING](../../modules/m07/returning/README.es.md)

¿Qué valor devuelve esta sentencia?

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub') RETURNING code;
```

### QM29 · Actualizar desde otra tabla

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [UPDATE](../../modules/m07/update/README.es.md)

¿Qué UPDATE pone active = 0 en los productos del proveedor 3 de una forma que acepten ambos motores?

- A. `UPDATE products JOIN suppliers USING (supplier_id) SET active = 0`
- B. `UPDATE products SET active = 0 FROM suppliers`
- C. `UPDATE products, suppliers SET active = 0 WHERE supplier_id = 3`
- D. `UPDATE products SET active = 0 WHERE supplier_id = 3`

### QM30 · Savepoints

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Savepoints y recuperación de errores](../../modules/m07/savepoints/README.es.md)

Dentro de una transacción se ejecuta ROLLBACK TO SAVEPOINT s1. ¿Qué se deshace?

- A. La transacción entera
- B. Nada; solo nombra un punto
- C. Los cambios hechos después de s1
- D. Los cambios hechos antes de s1

### QM31 · Aislamiento por defecto de PostgreSQL

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md)

¿Qué nivel de aislamiento usa PostgreSQL por defecto?

- A. `READ UNCOMMITTED`
- B. `READ COMMITTED`
- C. `REPEATABLE READ`
- D. `SERIALIZABLE`

### QM32 · Una lectura no repetible

Dificultad: Avanzada · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md)

En READ COMMITTED, una transacción lee un precio dos veces y obtiene valores distintos. ¿Por qué?

- A. Otra transacción confirmó un cambio entre las lecturas
- B. La primera lectura vio datos no confirmados
- C. El índice se reconstruyó
- D. La consulta usó una caché

### QM33 · Actualización perdida

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

Dos sesiones leen stock 10, cada una resta 1 en la aplicación y escribe 9. ¿Cómo evitar la actualización perdida?

- A. Leer el valor dos veces
- B. Usar un tipo entero mayor
- C. UPDATE ... SET qty = qty - 1 en la base
- D. Añadir un índice en qty

### QM34 · Escritores en SQLite

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

SQLite permite solo un escritor a la vez por archivo de base.

### QM35 · DELETE con subconsulta

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [DELETE](../../modules/m07/delete/README.es.md)

¿Qué sentencia elimina movimientos de stock de productos inactivos?

- A. `DELETE stock_movements JOIN products USING (product_id) WHERE active = 0`
- B. `DELETE FROM stock_movements WHERE product_id IN (SELECT product_id FROM products WHERE active = 0)`
- C. `DELETE FROM stock_movements, products WHERE active = 0`
- D. `DELETE * FROM stock_movements WHERE active = 0`

### QM36 · Sentencia para terminar una transacción

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

Introduzca la sentencia que hace permanentes los cambios de la transacción actual, sin el punto y coma.

### QM37 · Entidad o atributo

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [De los requisitos a las entidades](../../modules/m08/requirements-to-entities/README.es.md)

Los proveedores tienen nombre, país y muchos productos. ¿Cómo debe modelarse el proveedor?

- A. Una tabla referenciada por products
- B. Una columna de texto repetida en products
- C. Una lista separada por comas en products
- D. Una vista

### QM38 · Cardinalidad

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Diagramas ER y cardinalidad](../../modules/m08/er-diagrams/README.es.md)

Un pedido tiene muchos artículos y cada artículo pertenece a un pedido. ¿Dónde va la clave foránea?

- A. orders.item_id
- B. order_items.order_id
- C. Solo en una tabla aparte
- D. En ambas tablas

### QM39 · Muchos a muchos

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Relaciones muchos a muchos](../../modules/m08/many-to-many/README.es.md)

Los productos pueden tener muchas etiquetas y las etiquetas se aplican a muchos productos. ¿Cuál es el diseño habitual?

- A. Una columna tags con una lista
- B. Columnas tag1, tag2, tag3
- C. Una tabla product_tags con (product_id, tag_id) como clave
- D. Una clave foránea de tags a products

### QM40 · Primera forma normal

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Primera forma normal](../../modules/m08/first-normal-form/README.es.md)

¿Qué columna viola la primera forma normal?

- A. `email = 'ana@example.com'`
- B. `unit_price_cents = 1290`
- C. `ordered_on = '2026-01-05'`
- D. `phones = '555-0100, 555-0101'`

### QM41 · Dependencia transitiva

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Segunda y tercera formas normales](../../modules/m08/second-third-normal-forms/README.es.md)

Una tabla products guarda supplier_id y supplier_country. ¿Qué forma normal rompe?

- A. `1NF`
- B. `2NF`
- C. `3NF`
- D. Ninguna

### QM42 · Dependencia parcial

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Segunda y tercera formas normales](../../modules/m08/second-third-normal-forms/README.es.md)

order_items tiene la clave (order_id, product_id) y también guarda product_name. ¿Qué forma se rompe?

- A. `1NF`
- B. `2NF`
- C. `3NF`
- D. `BCNF`

### QM43 · Precio en el momento de la venta

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Segunda y tercera formas normales](../../modules/m08/second-third-normal-forms/README.es.md)

Guardar unit_price_cents en order_items rompe la 3FN porque products ya tiene un precio.

### QM44 · Cuándo desnormalizar

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Compromisos de la desnormalización](../../modules/m08/denormalization/README.es.md)

¿Qué debe ir antes de desnormalizar una tabla por velocidad?

- A. Medir la consulta y probar índices
- B. Eliminar todas las claves foráneas
- C. Convertir todas las columnas en texto
- D. Nada; siempre es más rápido

### QM45 · FNBC

Dificultad: Avanzada · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [BCNF y cuándo detenerse](../../modules/m08/bcnf-and-limits/README.es.md)

¿Qué exige la forma normal de Boyce-Codd además de la 3FN?

- A. Ningún NULL
- B. Una clave sustituta
- C. Solo dos columnas por tabla
- D. Todo determinante es una superclave

### QM46 · Contar las tablas del dataset

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Revisar un modelo de datos](../../modules/m08/model-review/README.es.md)

¿Cuántas tablas define el dataset de práctica? Introduzca el número.

### QM47 · Orden lógico de procesamiento

Dificultad: Fundamental · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Cómo se ejecuta una consulta](../../modules/m09/query-execution/README.es.md)

¿En qué orden lógico se aplican estas cláusulas?

- A. `SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY`
- B. `FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY`
- C. `FROM, SELECT, WHERE, ORDER BY, GROUP BY, HAVING`
- D. `WHERE, FROM, SELECT, GROUP BY, ORDER BY, HAVING`

### QM48 · Lo que cuesta un índice

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md)

¿Cuál es el principal coste de añadir un índice?

- A. Las consultas devuelven filas distintas
- B. Las lecturas se vuelven más lentas
- C. Escrituras más lentas y espacio extra
- D. Las restricciones dejan de funcionar

### QM49 · Columna inicial de un índice

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md)

Existe un índice en (product_id, moved_on). ¿Qué filtro puede usarlo más directamente?

- A. `WHERE product_id = 1 AND moved_on >= '2026-01-03'`
- B. `WHERE moved_on >= '2026-01-03'`
- C. `WHERE quantity > 0`
- D. `WHERE reason = 'sale'`

### QM50 · Función sobre columna indexada

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md)

Existe un índice en customers.email. ¿Por qué WHERE lower(email) = 'ana@example.com' puede no usarlo?

- A. lower no se permite en el WHERE
- B. El índice guarda email, no lower(email)
- C. Los correos no se pueden indexar
- D. La tabla es demasiado pequeña

### QM51 · Planes en tablas pequeñas

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

En una tabla con pocas filas, un recorrido completo en el plan siempre significa que falta un índice.

### QM52 · El patrón N+1

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Consultas N+1 y procesamiento por lotes](../../modules/m09/n-plus-one/README.es.md)

Una aplicación carga 50 pedidos y luego ejecuta una consulta por pedido para sus artículos. ¿Cuál es la corrección habitual?

- A. Añadir más conexiones
- B. Guardar cada resultado en caché para siempre
- C. Ejecutar las consultas en orden aleatorio
- D. Cargar los artículos con una consulta con join o IN

### QM53 · Paginación por clave

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Paginación por clave](../../modules/m09/keyset-pagination/README.es.md)

¿Por qué WHERE order_id > :last ORDER BY order_id LIMIT 20 puede superar a OFFSET en páginas profundas?

- A. Salta las filas omitidas en lugar de leerlas
- B. Devuelve más filas
- C. No necesita índice
- D. Permite saltar a cualquier número de página

### QM54 · Actualizar estadísticas del planificador

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md)

Introduzca el comando SQL que ambos motores usan para actualizar las estadísticas del planificador.

### QM55 · Marcadores para valores

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md)

¿Qué puede sustituir un marcador de parámetro en una sentencia?

- A. Un nombre de tabla
- B. Un nombre de columna en ORDER BY
- C. Un valor, como un correo
- D. Una cláusula WHERE entera

### QM56 · Parámetros en sqlite3 de Python

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Módulo sqlite3 de Python (opcional)](../../modules/m10/python-sqlite3/README.es.md)

¿Qué llamada pasa el correo de forma segura con el módulo sqlite3 de Python?

- A. `cur.execute("SELECT name FROM customers WHERE email = '%s'" % email)`
- B. `cur.execute("SELECT name FROM customers WHERE email = ?", (email,))`
- C. `cur.execute("SELECT name FROM customers WHERE email = ?")`
- D. `cur.execute(f"SELECT name FROM customers WHERE email = '{email}'")`

### QM57 · Detener un script de psql ante un error

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Scripts con psql](../../modules/m10/psql-scripting/README.es.md)

¿Qué configuración de psql hace que un script se detenga en el primer error con un estado de salida distinto de cero?

- A. `\set ON_ERROR_STOP on`
- B. `\timing on`
- C. `\pset null NULL`
- D. `\x on`

### QM58 · Mínimo privilegio

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

Una aplicación de informes solo lee products y orders. ¿Qué concesión encaja?

- A. `ALTER ROLE report_app SUPERUSER`
- B. `GRANT ALL ON ALL TABLES IN SCHEMA public TO report_app`
- C. `ALTER TABLE products OWNER TO report_app`
- D. `GRANT SELECT ON products, orders TO report_app`

### QM59 · Credenciales en el repositorio

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Verdadero o falso.

Referencias curriculares: [Configuración de conexión y secretos](../../modules/m10/connection-secrets/README.es.md)

Hacer commit de una contraseña de base es aceptable si el repositorio es privado.

### QM60 · Una copia en la que confiar

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md)

¿Qué demuestra que una copia de seguridad es utilizable?

- A. El archivo existe
- B. El archivo es grande
- C. Una restauración de prueba seguida de comprobaciones
- D. El comando de copia no mostró error

### QM61 · Minimización de datos

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Datos sensibles y privacidad](../../modules/m10/data-privacy/README.es.md)

Una base de pruebas necesita clientes realistas. ¿Cuál es la fuente más segura?

- A. Una copia de producción
- B. Filas ficticias generadas con dominios reservados
- C. Datos de producción con nombres mezclados
- D. Una filtración pública de datos

### QM62 · Contar filas inyectadas

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Texto corto.

Referencias curriculares: [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md)

Una consulta vulnerable añade una entrada a WHERE email = '...'. La entrada es x' OR '1'='1. ¿Cuántos clientes devuelve la consulta resultante?

```sql
SELECT name FROM customers WHERE email = 'x' OR '1'='1';
```

### QM63 · Soporte de FULL JOIN

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [RIGHT y FULL OUTER JOIN](../../modules/m04/right-full-join/README.es.md)

¿Cuál es la primera versión de SQLite que acepta RIGHT y FULL OUTER JOIN?

- A. `3.25.0`
- B. `3.35.0`
- C. `3.39.0`
- D. `3.44.0`

### QM64 · Multiplicación por join

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Opción única.

Referencias curriculares: [Trampas del agrupamiento](../../modules/m03/grouping-pitfalls/README.es.md) · [Joins con agregación](../../modules/m04/joins-with-aggregation/README.es.md)

Sumar totales de pedidos después de unir orders con order_items y con stock_movements por product_id da demasiado. ¿Por qué?

- A. El join multiplica las filas de artículos por los movimientos
- B. sum ignora NULLs
- C. Desbordamiento de entero
- D. Falta ORDER BY

## Respuestas

**QM01 · Respuesta:** B.

B: PostgreSQL genera un error; SQLite usa la primera fila en silencio, lo que oculta el defecto.

**QM02 · Respuesta:** `TOL-001`.

El juego de destornilladores, a 3490 centavos, tiene el precio máximo.

**QM03 · Respuesta:** A.

A: 2 <> NULL es desconocido, así que NOT IN es desconocido y la fila se filtra. Prefiera NOT EXISTS.

**QM04 · Respuesta:** C.

C: referencia una columna de la consulta externa, así que se evalúa por cada fila externa.

**QM05 · Respuesta:** B.

B correlaciona la subconsulta por category_id. A compara con el promedio global, C no tiene condición y D no es válida.

**QM06 · Respuesta:** D.

D: agregue por pedido en una tabla derivada o CTE y luego tome el max del resultado. Anidar max(sum(...)) no está permitido.

**QM07 · Respuesta:** A.

A: una CTE nombra un paso intermedio para que la consulta se lea de arriba abajo. No guarda datos entre consultas.

**QM08 · Respuesta:** `5`.

El ancla genera 1 y el paso recursivo añade de 2 a 5, y se detiene cuando n llega a 5.

**QM09 · Respuesta:** falso.

Falso: ningún motor tiene ese límite por defecto; la consulta sigue hasta fallar o cancelarse. Escriba siempre una condición de parada.

**QM10 · Respuesta:** C.

C: una función de ventana conserva todas las filas de entrada y añade el valor del grupo a cada una.

**QM11 · Respuesta:** D.

D: rank salta posiciones tras los empates (1, 2, 2, 4); dense_rank devolvería 3.

**QM12 · Respuesta:** A.

A: row_number genera números distintos, así que filtrar por 1 conserva una fila; añada una columna de desempate al ORDER BY para hacerlo determinista.

**QM13 · Respuesta:** B.

B: el valor por defecto es RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, así que las filas con el mismo valor de ORDER BY se suman juntas.

**QM14 · Respuesta:** `95`.

El producto 7 recibió 100 unidades y vendió 5, así que el total acumulado termina en 95.

**QM15 · Respuesta:** C.

C: no hay fila anterior, así que lag devuelve NULL salvo que se dé un valor por defecto como tercer argumento.

**QM16 · Respuesta:** B.

B: las funciones de ventana se calculan después del WHERE; calcúlelas en una subconsulta o CTE y filtre fuera.

**QM17 · Respuesta:** A.

A: CASCADE elimina también las filas dependientes. Sin él, el comportamiento por defecto rechaza el borrado mientras haya artículos.

**QM18 · Respuesta:** C.

C: las filas existentes recibirían NULL, lo que viola NOT NULL. Añada un DEFAULT, o añada la columna opcional, rellénela y luego restrinja.

**QM19 · Respuesta:** falso.

Falso: el ALTER TABLE de SQLite solo admite renombrar y añadir o eliminar columnas. Para añadir una restricción, cree una tabla nueva, copie las filas e intercambie los nombres.

**QM20 · Respuesta:** B.

B: el comportamiento por defecto RESTRICT rechaza el borrado; CASCADE también eliminaría la restricción de clave foránea.

**QM21 · Respuesta:** D.

D: una vista guarda la consulta; sus filas se calculan a partir de las tablas base cada vez que se lee.

**QM22 · Respuesta:** A.

A: una columna generada no se puede escribir directamente; actualice qty o price.

**QM23 · Respuesta:** C.

C: expandir y contraer mantiene ambos nombres funcionando mientras cambia el código y luego elimina el antiguo.

**QM24 · Respuesta:** `unique` (sin distinguir mayúsculas y minúsculas).

UNIQUE rechaza valores duplicados en la columna; el dataset declara customers.email UNIQUE.

**QM25 · Respuesta:** falso.

Falso: NULL > 0 es desconocido, y CHECK solo rechaza falso. Añada NOT NULL para exigir un valor.

**QM26 · Respuesta:** B.

B: el destino del conflicto debe coincidir con un índice o restricción única; las demás violaciones siguen generando errores.

**QM27 · Respuesta:** A.

A: excluded es la fila propuesta para inserción; a la fila existente se refiere por el nombre de la tabla.

**QM28 · Respuesta:** `WH-E`.

RETURNING devuelve las columnas de la fila insertada, aquí el code.

**QM29 · Respuesta:** D.

D filtra con un WHERE simple. B es sintaxis válida en ambos motores pero actualiza todos los productos, y A y C son formas que ningún motor acepta.

**QM30 · Respuesta:** C.

C: solo se deshace el trabajo posterior al savepoint; la transacción sigue abierta y el trabajo anterior se conserva.

**QM31 · Respuesta:** B.

B: READ COMMITTED; cada sentencia ve los datos confirmados antes de empezar.

**QM32 · Respuesta:** A.

A: cada sentencia toma una instantánea nueva, así que un cambio confirmado entre medias se vuelve visible. REPEATABLE READ mantiene una sola instantánea.

**QM33 · Respuesta:** C.

C: un UPDATE atómico calcula a partir del valor actual de la fila, así que se aplican ambos decrementos.

**QM34 · Respuesta:** verdadero.

Verdadero: SQLite serializa las escrituras con un bloqueo a nivel de base; el modo WAL permite que los lectores sigan durante una escritura.

**QM35 · Respuesta:** B.

B filtra con una subconsulta IN, que funciona en ambos motores. El producto 6 es el único inactivo y tiene un movimiento.

**QM36 · Respuesta:** `commit` (sin distinguir mayúsculas y minúsculas).

COMMIT hace los cambios duraderos y visibles para otras sesiones.

**QM37 · Respuesta:** A.

A: tiene atributos y relaciones propios, así que es una entidad referenciada por products.

**QM38 · Respuesta:** B.

B: en una relación uno a muchos el lado muchos guarda la clave del lado uno.

**QM39 · Respuesta:** C.

C: una tabla de unión con una fila por par, con clave en ambos IDs, resuelve el muchos a muchos.

**QM40 · Respuesta:** D.

D: una lista de valores en una columna no es atómica; divídala en filas.

**QM41 · Respuesta:** C.

C: supplier_country depende de supplier_id, no de la clave del producto, lo que es una dependencia transitiva.

**QM42 · Respuesta:** B.

B: product_name depende solo de parte de la clave compuesta, lo que viola la 2FN.

**QM43 · Respuesta:** falso.

Falso: el precio de la línea es un hecho sobre la venta en ese momento y puede diferir del precio actual; no se deriva de la fila del producto.

**QM44 · Respuesta:** A.

A: mida la consulta lenta y pruebe antes índices o cambios en la consulta; desnormalizar añade trabajo de actualización y riesgo de inconsistencia.

**QM45 · Respuesta:** D.

D: en la FNBC el lado izquierdo de toda dependencia funcional no trivial es una superclave.

**QM46 · Respuesta:** `8`.

categories, suppliers, warehouses, products, customers, orders, order_items y stock_movements.

**QM47 · Respuesta:** B.

B: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. Por eso un alias del SELECT no es visible en el WHERE.

**QM48 · Respuesta:** C.

C: cada INSERT, UPDATE y DELETE debe mantener el índice, y ocupa espacio.

**QM49 · Respuesta:** A.

A: el índice se ordena primero por product_id, así que igualdad en él más un rango en moved_on es una búsqueda directa.

**QM50 · Respuesta:** B.

B: el índice guarda email, no lower(email). Guarde valores normalizados o cree un índice de expresión.

**QM51 · Respuesta:** falso.

Falso: en tablas pequeñas un recorrido suele ser el plan más barato. Evalúe los planes con volúmenes de datos realistas.

**QM52 · Respuesta:** D.

D: obtenga los artículos de todos los pedidos en una consulta con join o lista IN, en lugar de 50 viajes.

**QM53 · Respuesta:** A.

A: el índice salta a la última clave vista, mientras OFFSET sigue leyendo y descartando todas las filas saltadas.

**QM54 · Respuesta:** `analyze` (sin distinguir mayúsculas y minúsculas).

ANALYZE recopila las estadísticas que el planificador usa para estimar recuentos de filas.

**QM55 · Respuesta:** C.

C: los marcadores solo llevan valores. Los nombres de tablas o columnas deben venir de una lista fija permitida en el código.

**QM56 · Respuesta:** B.

B enlaza el valor mediante un marcador ? y una tupla. A y D construyen SQL a partir de la entrada, y C no pasa parámetros.

**QM57 · Respuesta:** A.

A: ON_ERROR_STOP se detiene en la primera sentencia fallida; sin él psql continúa y puede salir con 0.

**QM58 · Respuesta:** D.

D concede solo las lecturas necesarias; superusuario o propiedad dejaría que un defecto o una contraseña filtrada cambiara cualquier cosa.

**QM59 · Respuesta:** falso.

Falso: el historial guarda el secreto incluso tras borrarlo y los repositorios cambian de visibilidad. Use variables de entorno o un almacén de secretos y rote los secretos filtrados.

**QM60 · Respuesta:** C.

C: solo una restauración de prueba con comprobaciones sobre los datos restaurados demuestra que la copia funciona.

**QM61 · Respuesta:** B.

B: los datos ficticios generados con dominios reservados como example.com no contienen datos personales reales.

**QM62 · Respuesta:** `5`.

El OR '1'='1' inyectado es verdadero para todas las filas, así que se filtran los cinco clientes. Un parámetro habría comparado la entrada entera como un único correo.

**QM63 · Respuesta:** C.

C: 3.39.0. En versiones anteriores, intercambie las tablas para un LEFT JOIN o combine dos LEFT JOIN con UNION para un full join.

**QM64 · Respuesta:** A.

A: cada fila de artículo se repite una vez por cada movimiento coincidente, así que la suma cuenta líneas varias veces. Agregue cada tabla antes del join.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Quizzes Junior](../../quizzes/junior/README.es.md) · [Siguiente: Quizzes Senior](../../quizzes/senior/README.es.md)
