# Quizzes Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar conceptos de nivel Senior con 32 quizzes deterministas

## Prerrequisitos

[El dataset de práctica de inventario](../../modules/m00/inventory-dataset/README.es.md)

## Instrucciones

Responda cada pregunta antes de abrir las respuestas. Una respuesta correcta vale un punto, cualquier otra vale cero; anote su puntuación como x/32. Las respuestas de opción única son letras de opción, las de verdadero o falso son verdadero o falso, y las de texto corto deben coincidir exactamente con un valor aceptado, o sin distinguir mayúsculas y minúsculas cuando las respuestas lo indiquen. Las consultas se refieren al dataset ficticio de práctica en una base desechable. La puntuación es una autoevaluación, no una certificación.

[Catálogo canónico](../../curriculum/assessment-catalog.json) · [Especificación técnica](../../docs/specs/quizzes-exercises/README.es.md)

## Preguntas

### QS01 · Write skew

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md)

Dos transacciones REPEATABLE READ comprueban que al menos un almacén sigue abierto y luego cada una cierra uno distinto. ¿Qué nivel impide ambos commits?

- A. `READ UNCOMMITTED`
- B. `READ COMMITTED`
- C. `REPEATABLE READ`
- D. `SERIALIZABLE`

### QS02 · Fallos de serialización

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

Bajo SERIALIZABLE, una transacción falla con un error de serialización. ¿Qué debe hacer la aplicación?

- A. Ignorar el error y hacer commit
- B. Reintentar la transacción completa
- C. Reintentar solo la sentencia fallida
- D. Cambiar a READ UNCOMMITTED

### QS03 · Procesar una cola con SKIP LOCKED

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

Varios workers de PostgreSQL toman pedidos pendientes. ¿Qué añade SELECT ... FOR UPDATE SKIP LOCKED?

- A. Los workers saltan las filas bloqueadas por otros
- B. Las filas se leen sin ningún bloqueo
- C. La tabla se bloquea para escritura
- D. Los deadlocks se vuelven imposibles en cualquier consulta

### QS04 · Prevención de deadlocks

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

Dos transacciones actualizan los productos 1 y 2 en órdenes opuestos y se bloquean mutuamente. ¿Cuál es la prevención habitual?

- A. Usar transacciones más largas
- B. Desactivar claves foráneas
- C. Actualizar filas en un orden de clave coherente
- D. Usar READ UNCOMMITTED

### QS05 · Transacciones largas

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Verdadero o falso.

Referencias curriculares: [Transacciones y ACID](../../modules/m07/transactions/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

Mantener abierta una transacción de PostgreSQL mientras se espera la entrada del usuario es inocuo si solo leyó datos.

### QS06 · Filas estimadas frente a reales

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

EXPLAIN ANALYZE muestra un nodo estimado en 10 filas que devolvió 50.000. ¿Cuál es la primera acción más probable?

- A. Añadir un índice en cada columna
- B. Ejecutar ANALYZE y comparar de nuevo el plan
- C. Aumentar la memoria del servidor
- D. Reescribir la consulta en otro lenguaje

### QS07 · Efectos secundarios de EXPLAIN ANALYZE

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

¿Qué ocurre al ejecutar EXPLAIN ANALYZE DELETE FROM stock_movements; en PostgreSQL?

- A. Las filas se eliminan de verdad
- B. Solo se muestra el plan
- C. Falla porque DELETE no se puede explicar
- D. Las filas se eliminan y luego se restauran

### QS08 · Índice de cobertura

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md) · [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md)

¿Qué hace que un índice cubra una consulta?

- A. Es único
- B. Está en la clave primaria
- C. Incluye todas las columnas que lee la consulta
- D. Fue el último en crearse

### QS09 · Comodín al inicio

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md)

¿Por qué un índice B-tree en name no sirve para WHERE name LIKE '%cable'?

- A. LIKE nunca usa índices
- B. La columna es texto
- C. El índice es demasiado pequeño
- D. El índice se ordena por el inicio del valor

### QS10 · Índices detrás de restricciones

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Texto corto.

Referencias curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md) · [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md)

Además de PRIMARY KEY, ¿qué palabra clave de restricción hace que ambos motores creen un índice automáticamente? Introduzca una palabra.

### QS11 · Índices de clave foránea

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Verdadero o falso.

Referencias curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md) · [Claves foráneas y relaciones](../../modules/m01/foreign-keys/README.es.md)

PostgreSQL indexa automáticamente order_items.order_id por ser una clave foránea.

### QS12 · Paginación por clave con empates

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Paginación por clave](../../modules/m09/keyset-pagination/README.es.md)

Las páginas se ordenan por ordered_on y luego por order_id como desempate único, porque las fechas pueden empatar. ¿Qué condición continúa después de la fila (2026-01-12, 3)?

- A. `WHERE ordered_on > '2026-01-12'`
- B. `WHERE (ordered_on, order_id) > ('2026-01-12', 3)`
- C. `WHERE order_id > 3`
- D. `WHERE ordered_on >= '2026-01-12'`

### QS13 · Tuplas muertas

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md)

¿Por qué una tabla de PostgreSQL que recibe muchos UPDATE necesita VACUUM?

- A. Los UPDATE dejan versiones antiguas de las filas
- B. Los índices se eliminan al actualizar
- C. Las estadísticas se borran
- D. Las restricciones se desactivan

### QS14 · Resultados materializados

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Compromisos de la desnormalización](../../modules/m08/denormalization/README.es.md) · [Cómo se ejecuta una consulta](../../modules/m09/query-execution/README.es.md)

Una consulta de panel sobre todos los artículos de pedido es lenta pero puede tener minutos de retraso. ¿Qué encaja mejor?

- A. Una vista común
- B. Quitar el ORDER BY
- C. Una tabla resumen o vista materializada actualizada periódicamente
- D. Copiar los datos a una hoja de cálculo

### QS15 · Clave natural o sustituta

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Revisar un modelo de datos](../../modules/m08/model-review/README.es.md) · [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md)

¿Por qué el dataset usa product_id como clave y mantiene sku como UNIQUE?

- A. Los SKU no se pueden indexar
- B. Los enteros son obligatorios en las claves
- C. UNIQUE es más rápido que PRIMARY KEY
- D. Las referencias sobreviven a cambios de SKU y los SKU siguen siendo únicos

### QS16 · Migraciones reversibles

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md) · [Migración y refactorización de esquema](../../projects/schema-migration-refactoring/README.es.md)

Una migración separa una columna en una tabla nueva. ¿Qué la hace segura de revertir?

- A. Conservar los datos antiguos, verificar y probar un script de reversión
- B. Eliminar primero la columna antigua
- C. Ejecutarla dos veces
- D. Desactivar las restricciones durante la migración

### QS17 · DDL transaccional

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Verdadero o falso.

Referencias curriculares: [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md)

En PostgreSQL, un CREATE TABLE fallido dentro de un BEGIN se puede deshacer con el resto de la transacción.

### QS18 · Privilegios por defecto

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

A un rol de solo lectura se le concedió SELECT en todas las tablas actuales. Más tarde se crea una tabla nueva. ¿Qué puede hacer el rol con ella?

- A. Leerla automáticamente
- B. Nada hasta que una concesión o privilegios por defecto la cubran
- C. Escribir en ella
- D. Eliminarla

### QS19 · Seguridad a nivel de fila

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

Cada sesión del portal de clientes solo puede leer sus propios pedidos en PostgreSQL. ¿Qué característica lo impone en la base?

- A. Una restricción UNIQUE
- B. Un índice en customer_id
- C. Políticas de seguridad a nivel de fila
- D. Una restricción CHECK

### QS20 · Columna de ordenación dinámica

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Inyección SQL](../../modules/m10/sql-injection/README.es.md) · [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md)

Los usuarios eligen la columna de ordenación de un informe. ¿Cómo debe construir el código el ORDER BY?

- A. Asignar la elección a una lista permitida de columnas
- B. Pasar el nombre de la columna como parámetro
- C. Escapar comillas en la entrada y concatenar
- D. Ordenar solo en el navegador

### QS21 · Credencial filtrada

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Configuración de conexión y secretos](../../modules/m10/connection-secrets/README.es.md)

Una contraseña de base se subió a un repositorio público y se eliminó en el commit siguiente. ¿Qué debe ocurrir?

- A. Nada, se eliminó
- B. Hacer privado el repositorio
- C. Añadirla a .gitignore
- D. Rotar la contraseña y revisar los accesos

### QS22 · Copia en línea en SQLite

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Texto corto.

Referencias curriculares: [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md)

Introduzca la sentencia SQLite de dos palabras que escribe una copia consistente de la base abierta en un archivo nuevo, sin el nombre del archivo.

### QS23 · Retención

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Datos sensibles y privacidad](../../modules/m10/data-privacy/README.es.md)

Una norma dice que los correos de clientes deben eliminarse 30 días después del cierre de la cuenta. ¿Qué enfoque es más fiable?

- A. Eliminar a mano cuando alguien se acuerde
- B. Una tarea programada y registrada, con copias bajo la misma política
- C. Ocultar la columna en la aplicación
- D. Conservar los datos pero cifrar las copias

### QS24 · ROWS frente a RANGE

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md) · [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md)

Dos filas comparten el mismo valor de ORDER BY. ¿Por qué el total acumulado puede diferir entre marcos ROWS y RANGE?

- A. ROWS ignora el ORDER BY
- B. RANGE omite NULLs
- C. RANGE suma las filas iguales juntas; ROWS va fila a fila
- D. Nunca difieren

### QS25 · Ciclos en una jerarquía

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.es.md)

Una CTE recursiva recorre enlaces parent_id, y los datos contienen un ciclo. ¿Cómo mantenerla finita?

- A. Seguir la ruta o la profundidad y parar al revisitar
- B. Añadir ORDER BY
- C. Usar un LEFT JOIN
- D. Nada; los motores detectan ciclos

### QS26 · Conciliar dos listas

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Texto corto.

Referencias curriculares: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md) · [Subconsultas con IN y EXISTS](../../modules/m05/in-exists-subqueries/README.es.md)

¿Cuántos IDs de producto aparecen en stock_movements pero en ningún artículo de pedido? Introduzca el número.

```sql
SELECT product_id FROM stock_movements EXCEPT SELECT product_id FROM order_items;
```

### QS27 · Conciliar totales

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Trampas del agrupamiento](../../modules/m03/grouping-pitfalls/README.es.md) · [Informes de ventas e inventario](../../projects/sales-stock-reports/README.es.md)

Un informe de ingresos por categoría y otro por cliente dan totales generales distintos. ¿Cuál es la primera comprobación?

- A. Redondear ambos totales
- B. Confiar en el total mayor
- C. Añadir un índice
- D. Comparar filtros y recuentos de filas de los joins con un total base

### QS28 · Elegir el motor

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [SQLite y PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

Un servicio web tendrá muchos escritores concurrentes en varios servidores. ¿Qué motor encaja mejor y por qué?

- A. SQLite, porque no tiene servidor
- B. PostgreSQL, un servidor con bloqueos a nivel de fila
- C. Cualquiera, se comportan igual
- D. Ninguno soporta escrituras

### QS29 · Ordenación portable de texto

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Verdadero o falso.

Referencias curriculares: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md) · [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md)

ORDER BY name devuelve el texto en el mismo orden en SQLite y en cualquier base PostgreSQL.

### QS30 · Stock nunca por debajo de cero

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Procesamiento de pedidos con transacciones](../../projects/order-processing-transactions/README.es.md)

El procesamiento de pedidos nunca debe dejar el stock por debajo de cero con concurrencia. ¿Qué diseño lo impone de forma más fiable?

- A. Comprobar el stock en la aplicación antes de actualizar
- B. Ejecutar un informe nocturno
- C. Un CHECK (quantity >= 0) en la tabla de stock más una transacción
- D. Un tipo entero mayor

### QS31 · Evidencia de una mejora

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Opción única.

Referencias curriculares: [Optimización del rendimiento de consultas](../../projects/query-performance-tuning/README.es.md)

¿Qué evidencia debe acompañar a un índice añadido para acelerar una consulta?

- A. Mismos resultados, más planes de antes y después con datos realistas
- B. Una única ejecución rápida
- C. El nombre del índice
- D. Menos columnas en la tabla

### QS32 · Suma de ninguna fila

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Texto corto.

Referencias curriculares: [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md) · [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md)

¿Qué devuelve sum() cuando ninguna fila coincide? Introduzca la palabra clave SQL.

```sql
SELECT sum(quantity) FROM order_items WHERE order_id = 99;
```

## Respuestas

**QS01 · Respuesta:** D.

D: SERIALIZABLE de PostgreSQL detecta la dependencia peligrosa de lectura y escritura y aborta una transacción, que debe reintentarse.

**QS02 · Respuesta:** B.

B: los fallos de serialización son esperables en este nivel; reintente la transacción completa desde el principio, con un número limitado de intentos.

**QS03 · Respuesta:** A.

A: cada worker bloquea las filas que toma y salta las ya bloqueadas, así que no se bloquean entre sí ni procesan el mismo pedido. SQLite no tiene bloqueos de fila.

**QS04 · Respuesta:** C.

C: adquirir los bloqueos en un orden coherente, como product_id ascendente, elimina el ciclo.

**QS05 · Respuesta:** falso.

Falso: una instantánea antigua impide que VACUUM elimine filas muertas, y los bloqueos tomados siguen retenidos. Mantenga las transacciones cortas.

**QS06 · Respuesta:** B.

B: una estimación muy errónea suele indicar estadísticas desactualizadas o ausentes; actualícelas y compare de nuevo el plan antes de cambiar el esquema.

**QS07 · Respuesta:** A.

A: ANALYZE ejecuta la sentencia de verdad. Envuélvala en BEGIN y ROLLBACK al medir escrituras.

**QS08 · Respuesta:** C.

C: cuando el índice contiene todas las columnas que necesita la consulta, el motor puede responder desde el índice sin leer las filas de la tabla.

**QS09 · Respuesta:** D.

D: un B-tree se ordena por el inicio del valor; un prefijo desconocido obliga a recorrer. Los índices de trigramas de PostgreSQL son una alternativa.

**QS10 · Respuesta:** `unique` (sin distinguir mayúsculas y minúsculas).

Las restricciones UNIQUE se imponen con un índice. Las claves foráneas no obtienen índice automático en la columna que referencia.

**QS11 · Respuesta:** falso.

Falso: solo el lado referenciado necesita un índice único. Indexe usted la columna que referencia cuando una por ella o elimine filas padre.

**QS12 · Respuesta:** B.

B: con cada página ordenada por (ordered_on, order_id), comparar ese mismo par no salta ni repite filas. Ambos motores aceptan valores de fila.

**QS13 · Respuesta:** A.

A: MVCC deja versiones antiguas de las filas; VACUUM hace reutilizable su espacio. Autovacuum normalmente lo hace en segundo plano.

**QS14 · Respuesta:** C.

C: una tabla resumen o una vista materializada de PostgreSQL actualizada periódicamente cambia frescura por velocidad de forma explícita.

**QS15 · Respuesta:** D.

D: una clave sustituta se mantiene estable si cambia el código de negocio, mientras UNIQUE sigue imponiendo la clave natural.

**QS16 · Respuesta:** A.

A: conserve los datos antiguos hasta verificar el nuevo camino, ejecute cada paso en una transacción cuando el motor lo permita y pruebe el script de reversión.

**QS17 · Respuesta:** verdadero.

Verdadero: el DDL de PostgreSQL es transaccional, así que una migración puede ejecutarse en una sola transacción. El DDL de SQLite también es transaccional.

**QS18 · Respuesta:** B.

B: las concesiones se aplican a objetos existentes. Use ALTER DEFAULT PRIVILEGES para cubrir las tablas creadas después.

**QS19 · Respuesta:** C.

C: las políticas de seguridad a nivel de fila filtran filas por rol o configuración de sesión, incluso si la consulta olvida el WHERE.

**QS20 · Respuesta:** A.

A: los identificadores no se pueden pasar como parámetros, así que asigne la elección del usuario a un conjunto fijo de columnas conocidas.

**QS21 · Respuesta:** D.

D: el secreto sigue en el historial y puede haberse copiado ya; rótelo y revise los registros de acceso.

**QS22 · Respuesta:** `vacuum into` (sin distinguir mayúsculas y minúsculas).

VACUUM INTO 'file.db' escribe una copia compactada y consistente; copiar el archivo mientras se escribe puede capturar un estado inconsistente.

**QS23 · Respuesta:** B.

B: una tarea programada y registrada, con una consulta probada y copias cubiertas por la misma política, hace verificable la norma.

**QS24 · Respuesta:** C.

C: RANGE incluye todas las filas con el mismo valor, mientras ROWS cuenta filas físicas una a una, en un orden arbitrario entre empates.

**QS25 · Respuesta:** A.

A: seguir la ruta visitada o un límite de profundidad impide volver a visitar nodos. UNION en lugar de UNION ALL también detiene filas repetidas idénticas.

**QS26 · Respuesta:** `1`.

Solo el producto 6, el cúter inactivo, tiene movimientos pero ninguna línea de pedido.

**QS27 · Respuesta:** D.

D: compare el conjunto de filas de cada informe con el total base; un filtro, como excluir pedidos cancelados, o un join que pierde o duplica filas explica la mayoría de las diferencias.

**QS28 · Respuesta:** B.

B: PostgreSQL es un servidor de red con bloqueos a nivel de fila para escritores concurrentes; SQLite es excelente para cargas embebidas y de un solo escritor.

**QS29 · Respuesta:** falso.

Falso: SQLite compara bytes por defecto, mientras PostgreSQL sigue la intercalación de la base, así que mayúsculas y acentos pueden ordenarse de forma distinta.

**QS30 · Respuesta:** C.

C: un CHECK en la base rechaza cualquier escritura que lo viole, haga lo que haga la aplicación, y la transacción se deshace.

**QS31 · Respuesta:** A.

A: resultados idénticos más planes de antes y después, medidos con datos realistas, muestran que el cambio es correcto y útil.

**QS32 · Respuesta:** `null` (sin distinguir mayúsculas y minúsculas).

sum sobre cero filas es NULL, no 0. Envuélvalo en coalesce(sum(...), 0) cuando un informe necesite cero.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Quizzes Mid-level](../../quizzes/mid/README.es.md) · [Siguiente: Ejercicios SQL](../../exercises/README.es.md)
