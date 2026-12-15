# Quizzes Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar conceptos de nivel Junior con 64 quizzes deterministas

## Prerrequisitos

[El dataset de práctica de inventario](../../modules/m00/inventory-dataset/README.es.md)

## Instrucciones

Responda cada pregunta antes de abrir las respuestas. Una respuesta correcta vale un punto, cualquier otra vale cero; anote su puntuación como x/64. Las respuestas de opción única son letras de opción, las de verdadero o falso son verdadero o falso, y las de texto corto deben coincidir exactamente con un valor aceptado, o sin distinguir mayúsculas y minúsculas cuando las respuestas lo indiquen. Las consultas se refieren al dataset ficticio de práctica en una base desechable. La puntuación es una autoevaluación, no una certificación.

[Catálogo canónico](../../curriculum/assessment-catalog.json) · [Especificación técnica](../../docs/specs/quizzes-exercises/README.es.md)

## Preguntas

### QJ01 · Lo que añade un SGBD

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Bases de datos y SGBD](../../modules/m00/what-is-a-database/README.es.md)

En comparación con un archivo de hoja de cálculo, ¿qué añade un sistema gestor de bases de datos?

- A. Gráficos automáticos para cada tabla
- B. Reglas impuestas, consultas y cambios concurrentes seguros
- C. Datos que nunca se pueden perder
- D. Ninguna necesidad de diseñar tablas

### QJ02 · Filas y columnas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Bases de datos relacionales de un vistazo](../../modules/m00/relational-overview/README.es.md)

En el modelo relacional, ¿qué representa una fila de la tabla products?

- A. Un atributo común a todos los productos
- B. La lista de todos los nombres de productos
- C. Un producto con sus atributos
- D. Una consulta guardada en la base

### QJ03 · Modelo de despliegue de SQLite

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [SQLite y PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.es.md)

¿Cómo accede normalmente una aplicación a una base SQLite?

- A. Mediante una biblioteca que abre un archivo de base local
- B. Mediante un servidor de red en el puerto 5432
- C. Solo mediante un navegador web
- D. Mediante una cuenta en la nube

### QJ04 · Comprobar la versión de SQLite

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [Instalar y abrir SQLite](../../modules/m00/installing-sqlite/README.es.md)

Introduzca la función SQL que devuelve la versión de la biblioteca SQLite dentro de una consulta, sin paréntesis.

### QJ05 · Salir de psql

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Clientes y herramientas SQL](../../modules/m00/sql-clients/README.es.md)

¿Qué metacomando de psql termina la sesión?

- A. `EXIT`
- B. `QUIT SESSION`
- C. `\dt`
- D. `\q`

### QJ06 · Contar las categorías

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [El dataset de práctica de inventario](../../modules/m00/inventory-dataset/README.es.md)

¿Cuántas filas devuelve esta consulta en el dataset de práctica? Introduzca el número.

```sql
SELECT name FROM categories;
```

### QJ07 · Practicar sobre una copia desechable

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [El dataset de práctica de inventario](../../modules/m00/inventory-dataset/README.es.md)

Es seguro ejecutar los ejemplos de UPDATE y DELETE de la guía en una base de producción si piensa deshacerlos.

### QJ08 · Orden de las columnas en una relación

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Tablas, filas y columnas](../../modules/m01/tables-rows-columns/README.es.md)

¿Por qué una consulta debe nombrar sus columnas en lugar de depender de su posición?

- A. Las posiciones son aleatorias en cada consulta
- B. El esquema puede cambiar y las posiciones se desplazan
- C. Los motores rechazan SELECT *
- D. Las columnas nombradas son más rápidas en todos los casos

### QJ09 · Propósito de la clave primaria

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Claves primarias](../../modules/m01/primary-keys/README.es.md)

¿Qué garantiza una clave primaria?

- A. Cada fila puede identificarse de forma única
- B. Las filas se devuelven en orden de clave
- C. Los valores son siempre consecutivos
- D. La tabla no puede usarse en joins

### QJ10 · Claves duplicadas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [Claves primarias](../../modules/m01/primary-keys/README.es.md)

Dos filas de la tabla categories pueden compartir el mismo category_id.

### QJ11 · Lo que impide una clave foránea

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Claves foráneas y relaciones](../../modules/m01/foreign-keys/README.es.md)

products.category_id referencia categories. ¿Qué cambio rechaza la clave foránea?

- A. Renombrar un producto
- B. Añadir una categoría nueva
- C. Insertar un producto con category_id 99
- D. Cambiar el precio de un producto

### QJ12 · Dinero en centavos enteros

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Tipos de datos esenciales](../../modules/m01/data-types/README.es.md)

¿Por qué el dataset guarda los precios en unit_price_cents como enteros?

- A. Los enteros usan menos disco que cualquier otro tipo
- B. SQL no puede guardar decimales
- C. Los precios son siempre números enteros de unidades monetarias
- D. Para evitar errores de redondeo de coma flotante

### QJ13 · Afinidad de tipo en SQLite

Dificultad: Intermedia · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Afinidad de tipos y tablas STRICT en SQLite](../../modules/m01/sqlite-type-affinity/README.es.md)

En una tabla SQLite común (no STRICT), una columna declarada INTEGER recibe el texto '42'. ¿Qué se almacena?

- A. El texto '42'
- B. El entero 42
- C. Un error
- D. NULL

### QJ14 · Una columna de fecha

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Tipos de PostgreSQL](../../modules/m01/postgresql-types/README.es.md)

orders.ordered_on se declara DATE. ¿Qué hace PostgreSQL con el valor '2026-02-30'?

- A. La rechaza como fecha no válida
- B. La guarda como texto
- C. La redondea a 2026-03-02
- D. Guarda NULL

### QJ15 · NULL comparado con NULL

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md)

¿Qué devuelve esta consulta en ambos motores?

```sql
SELECT CASE WHEN NULL = NULL THEN 'yes' ELSE 'no' END;
```

- A. `yes`
- B. `NULL`
- C. `no`
- D. `an error`

### QJ16 · El marcador de valor ausente

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md)

Introduzca la palabra clave SQL que representa un valor ausente o desconocido.

### QJ17 · Identificadores entre comillas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Nomenclatura e identificadores](../../modules/m01/naming-and-identifiers/README.es.md)

En PostgreSQL, una tabla se creó como "Products" con comillas dobles. ¿Qué consulta la encuentra?

- A. `SELECT * FROM Products`
- B. `SELECT * FROM "Products"`
- C. `SELECT * FROM products`
- D. `SELECT * FROM 'Products'`

### QJ18 · Elegir las columnas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md)

¿Qué consulta devuelve solo el sku y el nombre de todos los productos?

- A. `SELECT sku, name FROM products`
- B. `SELECT * FROM products`
- C. `SELECT * FROM products WHERE sku AND name`
- D. `SELECT products(sku, name)`

### QJ19 · Filtrar con WHERE

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md)

¿Cuántas filas devuelve esta consulta? Introduzca el número.

```sql
SELECT order_id FROM orders WHERE status = 'shipped';
```

### QJ20 · Encontrar valores ausentes

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Filtrar valores NULL](../../modules/m02/null-filters/README.es.md)

¿Qué condición encuentra filas cuya columna discount está ausente?

- A. `WHERE discount = NULL`
- B. `WHERE discount = 0`
- C. `WHERE discount = ''`
- D. `WHERE discount IS NULL`

### QJ21 · BETWEEN es inclusivo

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

¿Cuántos productos cuenta esta consulta? Introduzca el número.

```sql
SELECT count(*) FROM products WHERE unit_price_cents BETWEEN 1290 AND 1990;
```

### QJ22 · Comodines de LIKE

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

¿Qué patrón coincide con cada SKU que empieza por CAB- seguido de exactamente tres caracteres?

- A. `'CAB-%%%'`
- B. `'CAB-*'`
- C. `'CAB-___'`
- D. `'CAB-???'`

### QJ23 · Coincidir con una lista de valores

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

¿Qué condición equivale a status = 'pending' OR status = 'cancelled'?

- A. `status BETWEEN 'pending' AND 'cancelled'`
- B. `status IN ('pending', 'cancelled')`
- C. `status LIKE 'pending, cancelled'`
- D. `status = ('pending', 'cancelled')`

### QJ24 · Dirección por defecto de la ordenación

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md)

ORDER BY unit_price_cents sin ASC ni DESC, ¿cómo ordena?

- A. Ascendente, menor primero
- B. Descendente, mayor primero
- C. En orden de inserción
- D. Al azar

### QJ25 · Orden sin ORDER BY

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md)

Sin ORDER BY, una consulta siempre devuelve las filas en orden de clave primaria.

### QJ26 · Producto más barato

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md)

¿Qué sku devuelve esta consulta? Introdúzcalo exactamente.

```sql
SELECT sku FROM products ORDER BY unit_price_cents LIMIT 1;
```

### QJ27 · Segunda página de resultados

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [LIMIT y OFFSET](../../modules/m02/limit-offset/README.es.md)

Con páginas de 5 filas, ¿qué cláusula devuelve la segunda página?

- A. `LIMIT 10 OFFSET 5`
- B. `LIMIT 5 OFFSET 5`
- C. `LIMIT 5 OFFSET 10`
- D. `LIMIT 2 OFFSET 5`

### QJ28 · Estados distintos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [DISTINCT y duplicados](../../modules/m02/distinct/README.es.md)

¿Cuántas filas devuelve esta consulta? Introduzca el número.

```sql
SELECT DISTINCT status FROM orders;
```

### QJ29 · CASE sin ELSE

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Expresiones CASE](../../modules/m02/case-expressions/README.es.md)

Una expresión CASE no tiene ELSE y ningún WHEN coincide. ¿Cuál es el resultado?

- A. `0`
- B. `''`
- C. Un error
- D. `NULL`

### QJ30 · Concatenar texto

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

¿Qué operador une dos valores de texto en SQLite y en PostgreSQL?

- A. `+`
- B. `&`
- C. `||`
- D. `.`

### QJ31 · Longitud del texto

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

¿Qué número devuelve esta consulta?

```sql
SELECT length('CAB-001');
```

### QJ32 · Las fechas ISO se ordenan correctamente

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md)

¿Por qué el dataset escribe las fechas como AAAA-MM-DD?

- A. La comparación de texto sigue el orden de las fechas
- B. Es más corto que otros formatos
- C. Es el único formato que acepta SQL
- D. Oculta la zona horaria

### QJ33 · Aritmética en el SELECT

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md)

¿Qué devuelve esta consulta para el pedido 1, producto 1?

```sql
SELECT quantity * unit_price_cents FROM order_items WHERE order_id = 1 AND product_id = 1;
```

- A. `1290`
- B. `2580`
- C. `1292`
- D. `3870`

### QJ34 · AND antes que OR

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md)

Sin paréntesis, ¿cómo se evalúa a OR b AND c?

- A. `(a OR b) AND c`
- B. De izquierda a derecha con igual precedencia
- C. `a OR (b AND c)`
- D. Es un error de sintaxis

### QJ35 · Distinto

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md)

¿Qué operador significa distinto en SQL estándar?

- A. `<>`
- B. `=/=`
- C. `NOT=`
- D. `~=`

### QJ36 · count(*) frente a count(columna)

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../modules/m03/count-variants/README.es.md)

¿Cuál es la diferencia entre count(*) y count(email)?

- A. Ninguna; siempre coinciden
- B. count(email) omite filas en que email es NULL
- C. count(*) omite filas duplicadas
- D. count(email) cuenta correos distintos

### QJ37 · Cantidad total

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md)

¿Qué valor devuelve esta consulta?

```sql
SELECT sum(quantity) FROM order_items;
```

### QJ38 · Una fila por grupo

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [GROUP BY](../../modules/m03/group-by/README.es.md)

¿Cuántas filas devuelve esta consulta?

```sql
SELECT category_id, count(*) FROM products GROUP BY category_id;
```

- A. `1`
- B. `12`
- C. `4`
- D. `3`

### QJ39 · WHERE o HAVING

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Filtrar grupos con HAVING](../../modules/m03/having/README.es.md)

¿Qué cláusula filtra grupos por un agregado como count(*) > 1?

- A. `WHERE`
- B. `ORDER BY`
- C. `GROUP BY`
- D. `HAVING`

### QJ40 · avg ignora NULLs

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md)

avg(columna) trata los valores NULL como cero.

### QJ41 · Clientes que hicieron pedidos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../modules/m03/count-variants/README.es.md)

¿Qué número devuelve esta consulta?

```sql
SELECT count(DISTINCT customer_id) FROM orders;
```

### QJ42 · Una columna fuera del GROUP BY

Dificultad: Intermedia · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Trampas del agrupamiento](../../modules/m03/grouping-pitfalls/README.es.md)

SELECT category_id, name, count(*) FROM products GROUP BY category_id; ¿Qué ocurre?

- A. PostgreSQL la rechaza; SQLite devuelve un nombre arbitrario por grupo
- B. Ambos motores devuelven el primer nombre en orden alfabético
- C. Ambos motores la rechazan
- D. Ambos motores listan todos los nombres

### QJ43 · Contar con una condición

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Agregación condicional](../../modules/m03/conditional-aggregation/README.es.md)

¿Qué expresión cuenta solo los pedidos enviados dentro de una consulta de agregación?

- A. `count(status = 'shipped')`
- B. `sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END)`
- C. `count(*) WHERE status = 'shipped'`
- D. `max(status = 'shipped')`

### QJ44 · Redondear un valor de informe

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Construir informes de resumen](../../modules/m03/summary-reports/README.es.md)

¿Por qué un informe debe dividir el dinero en centavos solo al final, después de sumar?

- A. La división no está permitida en GROUP BY
- B. Los enteros no se pueden dividir
- C. Los errores de redondeo no se acumulan fila a fila
- D. Lo exige el estándar SQL

### QJ45 · Clientes con varios pedidos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [Filtrar grupos con HAVING](../../modules/m03/having/README.es.md)

¿Cuántas filas devuelve esta consulta? Introduzca el número.

```sql
SELECT customer_id FROM orders GROUP BY customer_id HAVING count(*) > 1;
```

### QJ46 · Resultado del inner join

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [INNER JOIN](../../modules/m04/inner-join/README.es.md)

customers JOIN orders ON orders.customer_id = customers.customer_id. ¿Qué clientes aparecen?

- A. Solo clientes con al menos un pedido
- B. Todos los clientes, con NULL para pedidos ausentes
- C. Solo clientes sin pedidos
- D. Cada cliente combinado con cada pedido

### QJ47 · Left join conserva todos los clientes

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [LEFT JOIN y coincidencias ausentes](../../modules/m04/left-join/README.es.md)

¿Cuántas filas devuelve esta consulta? Introduzca el número.

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id;
```

### QJ48 · Dónde filtrar en un left join

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [LEFT JOIN y coincidencias ausentes](../../modules/m04/left-join/README.es.md)

Un LEFT JOIN de customers a orders recibe WHERE o.status = 'pending'. ¿Qué pasa con los clientes sin pedidos?

- A. Se mantienen con NULLs
- B. Aparecen dos veces
- C. El WHERE los elimina
- D. La consulta falla

### QJ49 · Condición de unión ausente

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Texto corto.

Referencias curriculares: [CROSS JOIN y productos cartesianos accidentales](../../modules/m04/cross-join/README.es.md)

¿Cuántas filas devuelve esta consulta? Introduzca el número.

```sql
SELECT p.sku, c.name FROM products p, categories c;
```

### QJ50 · Unir una tabla consigo misma

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Self joins](../../modules/m04/self-join/README.es.md)

¿Qué se necesita para unir products consigo misma?

- A. Una palabra clave especial SELF JOIN
- B. Dos alias diferentes para la misma tabla
- C. Una copia temporal de la tabla
- D. Una clave foránea a sí misma

### QJ51 · UNION o UNION ALL

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md)

¿Qué afirmación sobre UNION y UNION ALL es correcta?

- A. UNION ALL elimina duplicados
- B. Solo difieren en velocidad
- C. UNION exige la misma tabla en ambos lados
- D. UNION elimina duplicados y UNION ALL los conserva

### QJ52 · Columnas compatibles

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md)

Las dos consultas de un UNION deben devolver el mismo número de columnas.

### QJ53 · Clientes sin pedidos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Semi-joins y anti-joins](../../modules/m04/semi-anti-joins/README.es.md)

¿Qué consulta lista los clientes que nunca hicieron pedidos?

- A. `SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL`
- B. `SELECT c.name FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL`
- C. `SELECT c.name FROM customers c JOIN orders o ON o.customer_id <> c.customer_id`
- D. `SELECT name FROM customers WHERE customer_id = NULL`

### QJ54 · Contar después de un join

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Joins con agregación](../../modules/m04/joins-with-aggregation/README.es.md)

customers LEFT JOIN orders, agrupado por cliente. ¿Qué agregado muestra 0 para un cliente sin pedidos?

- A. `count(*)`
- B. `sum(1)`
- C. `count(o.order_id)`
- D. `count(c.customer_id)`

### QJ55 · Crear una tabla

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [CREATE TABLE](../../modules/m06/create-table/README.es.md)

¿Qué sentencia crea una tabla con clave primaria y nombre obligatorio?

- A. `ALTER TABLE tags ADD COLUMN name TEXT`
- B. `CREATE TABLE tags (tag_id INTEGER PRIMARY KEY, name TEXT NOT NULL)`
- C. `CREATE INDEX tags ON products (name)`
- D. `INSERT INTO tags (tag_id, name) VALUES (1, 'new')`

### QJ56 · Valores por defecto

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [NOT NULL y DEFAULT](../../modules/m06/not-null-default/README.es.md)

products.active se declara NOT NULL DEFAULT 1. Un INSERT omite active. ¿Qué se almacena?

- A. `1`
- B. `NULL`
- C. `0`
- D. Un error

### QJ57 · Una restricción CHECK

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

¿Qué restricción rechaza un precio negativo?

- A. `UNIQUE (unit_price_cents)`
- B. `NOT NULL`
- C. `DEFAULT 0`
- D. `CHECK (unit_price_cents >= 0)`

### QJ58 · UNIQUE y NULL

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

Una columna UNIQUE acepta varias filas con NULL en SQLite y en PostgreSQL por defecto.

### QJ59 · Insertar con columnas explícitas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [INSERT](../../modules/m07/insert/README.es.md)

¿Por qué listar las columnas en INSERT INTO warehouses (warehouse_id, code, name) VALUES (...)?

- A. Lo exige SQLite
- B. Hace la inserción más rápida
- C. Resiste a la reordenación de columnas y permite valores por defecto
- D. Omite las comprobaciones de restricciones

### QJ60 · UPDATE sin WHERE

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Verdadero o falso.

Referencias curriculares: [UPDATE](../../modules/m07/update/README.es.md)

UPDATE products SET active = 0; cambia solo el primer producto.

### QJ61 · Comprobar antes de eliminar

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [DELETE](../../modules/m07/delete/README.es.md)

¿Cuál es el primer paso más seguro antes de DELETE FROM stock_movements WHERE reason = 'adjustment'?

- A. Eliminar las claves foráneas
- B. Ejecutar SELECT con el mismo WHERE
- C. Eliminar sin WHERE y recargar
- D. Desactivar las restricciones

### QJ62 · Deshacer una transacción

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

Dentro de un BEGIN, un UPDATE cambió las filas equivocadas. ¿Qué sentencia lo descarta?

- A. `COMMIT`
- B. `END`
- C. `UNDO`
- D. `ROLLBACK`

### QJ63 · Atomicidad

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

La inserción de un pedido y la actualización de stock se ejecutan en una transacción, y la segunda falla. ¿Qué garantiza la atomicidad?

- A. O persisten ambos cambios o ninguno
- B. El primer cambio siempre se conserva
- C. La sentencia fallida se reintenta
- D. Otros usuarios ven el primer cambio

### QJ64 · Detectar un riesgo de inyección

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Opción única.

Referencias curriculares: [Inyección SQL](../../modules/m10/sql-injection/README.es.md)

Una aplicación construye "SELECT * FROM customers WHERE email = '" + input + "'". ¿Cuál es el riesgo?

- A. Solo consultas lentas
- B. Ninguno si la entrada es corta
- C. La entrada puede reescribir la consulta
- D. El archivo de la base crece

## Respuestas

**QJ01 · Respuesta:** B.

B es correcta: el SGBD impone reglas, responde consultas y coordina cambios concurrentes. A, C y D describen cosas que un SGBD no garantiza.

**QJ02 · Respuesta:** C.

C: una fila es un hecho sobre un producto, y cada columna guarda un atributo suyo.

**QJ03 · Respuesta:** A.

A: SQLite es una biblioteca embebida que lee y escribe un archivo local; PostgreSQL es un servidor al que se accede por una conexión.

**QJ04 · Respuesta:** `sqlite_version` (sin distinguir mayúsculas y minúsculas).

SELECT sqlite_version(); devuelve la versión de la biblioteca que ejecuta la consulta, que puede diferir de la herramienta de línea de comandos instalada por separado.

**QJ05 · Respuesta:** D.

D: los comandos con barra invertida los maneja psql, no se envían al servidor; \q sale.

**QJ06 · Respuesta:** `4`.

El dataset tiene cuatro categorías: Cables, Hand Tools, Office Supplies y Storage.

**QJ07 · Respuesta:** falso.

Falso: practique solo en una base desechable con el dataset ficticio; un plan para deshacer no sustituye el aislamiento.

**QJ08 · Respuesta:** B.

B: nombrar las columnas mantiene la consulta correcta cuando se añaden o reordenan columnas.

**QJ09 · Respuesta:** A.

A: la clave identifica cada fila de forma única; no dice nada sobre el orden ni el significado.

**QJ10 · Respuesta:** falso.

Falso: category_id es la clave primaria, así que insertar un duplicado falla en ambos motores.

**QJ11 · Respuesta:** C.

C: un producto no puede apuntar a una categoría inexistente. SQLite solo lo impone con PRAGMA foreign_keys = ON.

**QJ12 · Respuesta:** D.

D: la coma flotante binaria no representa exactamente la mayoría de las fracciones decimales; los centavos enteros son exactos en ambos motores.

**QJ13 · Respuesta:** B.

B: la afinidad INTEGER convierte texto que parece un entero. Un texto como 'abc' se guardaría como texto; las tablas STRICT lo rechazan.

**QJ14 · Respuesta:** A.

A: PostgreSQL valida las fechas y rechaza el 30 de febrero. SQLite no tiene tipo fecha y guardaría el texto salvo que un CHECK lo rechace.

**QJ15 · Respuesta:** C.

C: NULL = NULL es desconocido, no verdadero, así que CASE toma la rama ELSE.

**QJ16 · Respuesta:** `null` (sin distinguir mayúsculas y minúsculas).

NULL marca un valor ausente o desconocido; no es cero ni texto vacío.

**QJ17 · Respuesta:** B.

B: los identificadores entre comillas mantienen las mayúsculas exactas; los nombres sin comillas pasan a minúsculas. Prefiera nombres snake_case sin comillas.

**QJ18 · Respuesta:** A.

A lista las dos columnas en el SELECT. B devuelve todas las columnas, C filtra filas y D no es SQL válido.

**QJ19 · Respuesta:** `3`.

Los pedidos 1, 2 y 5 están enviados.

**QJ20 · Respuesta:** D.

D: solo IS NULL comprueba NULL; = NULL nunca es verdadero y las otras opciones comparan con valores reales.

**QJ21 · Respuesta:** `3`.

BETWEEN incluye ambos límites: 1290, 1690 y 1990 están dentro, y 2190 está por encima del rango.

**QJ22 · Respuesta:** C.

C: _ coincide con exactamente un carácter, así que tres guiones bajos coinciden con tres. % coincidiría con cualquier longitud.

**QJ23 · Respuesta:** B.

B: IN comprueba la pertenencia a la lista. BETWEEN compara un rango de textos, que no es lo mismo.

**QJ24 · Respuesta:** A.

A: ascendente es el valor por defecto. Use DESC para el mayor primero.

**QJ25 · Respuesta:** falso.

Falso: sin ORDER BY el orden no está garantizado y puede cambiar con planes, índices o versiones.

**QJ26 · Respuesta:** `OFF-001`.

OFF-001, el paquete de notas adhesivas a 450 centavos, es el producto más barato.

**QJ27 · Respuesta:** B.

B: OFFSET salta las 5 primeras filas y LIMIT toma las 5 siguientes. Mantenga un ORDER BY para que las páginas sean estables.

**QJ28 · Respuesta:** `3`.

Seis pedidos usan tres estados diferentes: shipped, pending y cancelled.

**QJ29 · Respuesta:** D.

D: un CASE sin ELSE da NULL cuando nada coincide.

**QJ30 · Respuesta:** C.

C: || es el operador estándar de concatenación. + es aritmético, y & es un operador a nivel de bits en PostgreSQL.

**QJ31 · Respuesta:** `7`.

length cuenta caracteres: CAB-001 tiene siete.

**QJ32 · Respuesta:** A.

A: en SQLite las fechas son texto, y el texto ISO 8601 se ordena y compara en orden de fecha; PostgreSQL también lo lee sin ambigüedad.

**QJ33 · Respuesta:** B.

B: cantidad 2 por 1290 centavos es 2580.

**QJ34 · Respuesta:** C.

C: AND tiene mayor precedencia que OR. Escriba los paréntesis para dejar clara la intención.

**QJ35 · Respuesta:** A.

A: <> es estándar; ambos motores también aceptan !=.

**QJ36 · Respuesta:** B.

B: count(*) cuenta filas; count(columna) cuenta solo filas en que la columna no es NULL.

**QJ37 · Respuesta:** `31`.

Las doce líneas de pedido suman 31 unidades.

**QJ38 · Respuesta:** C.

C: GROUP BY devuelve una fila por category_id distinto, y son cuatro.

**QJ39 · Respuesta:** D.

D: WHERE filtra filas antes de agrupar y no puede usar agregados; HAVING filtra grupos después.

**QJ40 · Respuesta:** falso.

Falso: las funciones de agregación, salvo count(*), omiten los NULL, así que el promedio usa solo los valores conocidos.

**QJ41 · Respuesta:** `4`.

Los clientes 1, 2, 3 y 4 hicieron pedidos; Elena (5) no.

**QJ42 · Respuesta:** A.

A: PostgreSQL exige que name se agrupe o se agregue; SQLite lo acepta y devuelve el nombre de alguna fila de cada grupo.

**QJ43 · Respuesta:** B.

B suma 1 por cada pedido enviado y 0 en los demás. count(status = 'shipped') contaría verdadero y falso por igual, porque ninguno es NULL.

**QJ44 · Respuesta:** C.

C: sumar enteros exactos y convertir una vez evita acumular redondeo en cada fila.

**QJ45 · Respuesta:** `2`.

Ana y Bruno tienen dos pedidos cada uno; los demás tienen uno o ninguno.

**QJ46 · Respuesta:** A.

A: un inner join conserva solo los pares que coinciden, así que los clientes sin pedidos desaparecen.

**QJ47 · Respuesta:** `7`.

Seis pedidos generan seis filas, y Elena, que no tiene pedidos, añade una fila con NULLs.

**QJ48 · Respuesta:** C.

C: su o.status es NULL, así que el WHERE los elimina. Ponga la condición en ON para conservar a todos los clientes.

**QJ49 · Respuesta:** `48`.

Sin condición de unión, cada uno de los 12 productos se combina con cada una de las 4 categorías: 48 filas.

**QJ50 · Respuesta:** B.

B: dos alias permiten que la consulta se refiera a cada copia de la tabla por separado.

**QJ51 · Respuesta:** D.

D: UNION elimina filas duplicadas, lo que cuesta trabajo extra; UNION ALL conserva todas las filas.

**QJ52 · Respuesta:** verdadero.

Verdadero: las operaciones de conjunto combinan filas columna a columna, así que el número de columnas debe coincidir y los tipos deben ser compatibles.

**QJ53 · Respuesta:** A.

A: el LEFT JOIN conserva todos los clientes e IS NULL conserva los que no tienen coincidencia. Elena Mock es la única.

**QJ54 · Respuesta:** C.

C: count(o.order_id) omite el NULL producido por el left join; count(*) contaría esa fila como 1.

**QJ55 · Respuesta:** B.

B declara la clave y NOT NULL. A añade una columna a una tabla existente, C crea un índice y D inserta una fila.

**QJ56 · Respuesta:** A.

A: el valor por defecto rellena la columna omitida, así que la restricción NOT NULL se cumple.

**QJ57 · Respuesta:** D.

D: CHECK rechaza las filas para las que la condición es falsa.

**QJ58 · Respuesta:** verdadero.

Verdadero: los NULL no son iguales entre sí, así que no chocan. PostgreSQL 15 añadió UNIQUE NULLS NOT DISTINCT para cambiarlo.

**QJ59 · Respuesta:** C.

C: nombrar las columnas hace la sentencia independiente del orden de las columnas y permite que las omitidas tomen el valor por defecto.

**QJ60 · Respuesta:** falso.

Falso: sin WHERE cambian todas las filas. Ejecute antes el WHERE como SELECT.

**QJ61 · Respuesta:** B.

B: ejecutar el mismo WHERE como SELECT muestra exactamente qué filas se eliminarían.

**QJ62 · Respuesta:** D.

D: ROLLBACK descarta todos los cambios desde el BEGIN; COMMIT los haría permanentes.

**QJ63 · Respuesta:** A.

A: tras un rollback no queda ninguno de los cambios, así que los datos nunca quedan a medias.

**QJ64 · Respuesta:** C.

C: la entrada concatenada puede cambiar el significado del SQL. Use parámetros.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Quizzes Mid-level](../../quizzes/mid/README.es.md)
