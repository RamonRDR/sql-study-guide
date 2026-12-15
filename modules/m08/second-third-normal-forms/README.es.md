# Segunda y tercera formas normales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar dependencias parciales y transitivas

## Prerrequisitos

[Primera forma normal](../first-normal-form/README.es.md).

## Conceptos

Una dependencia funcional A → B significa que cada valor de A determina un único valor de B: un product_id determina un nombre de producto. La segunda forma normal (2FN) prohíbe las dependencias parciales, en las que una columna no clave depende solo de parte de una clave compuesta. La tercera forma normal (3FN) prohíbe las dependencias transitivas, en las que una columna no clave depende de otra columna no clave.

Una tabla plana de líneas de pedido con clave pedido y producto muestra ambas. El nombre del producto depende solo de product_id, que es parte de la clave, y el correo del cliente depende de customer_id, que no es clave de la línea. Cada repetición es una ocasión para una anomalía de actualización: cambia el nombre en una fila y la tabla pasa a tener dos nombres para un producto. Un GROUP BY con COUNT(DISTINCT) encuentra esas violaciones en los datos existentes.

La corrección descompone la tabla, llevando cada dependencia a una tabla cuya clave es su determinante: los nombres de los productos van a una tabla con clave product_id, y las columnas restantes de la línea guardan solo el product_id. Con el nombre guardado una vez, no se puede escribir un segundo nombre para un producto, y un cambio de nombre afecta a todas las líneas a la vez. Una descomposición es sin pérdidas cuando el join de las partes devuelve exactamente las filas originales. La tabla de líneas restante aún lleva las columnas del cliente; sacarlas es la actividad guiada. El dataset ya está en 3FN; esta lección construye la tabla plana a partir de él a propósito.

## Ejemplos

Construye la tabla plana, cuenta sus filas y comprueba ambas dependencias:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
SELECT COUNT(*) AS line_rows, COUNT(DISTINCT product_id) AS products FROM order_lines_flat;
SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1;
SELECT customer_id, COUNT(DISTINCT customer_email) AS emails FROM order_lines_flat GROUP BY customer_id HAVING COUNT(DISTINCT customer_email) > 1;
```

Cambia una copia del nombre de un producto y comprueba de nuevo:

```sql
UPDATE order_lines_flat SET product_name = 'USB-C cable (1 m)' WHERE order_id = 1 AND product_id = 1;
SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1;
```

Reconstruye la tabla plana, divídela en una tabla de productos con clave y en las columnas restantes de la línea, y reconstruye las filas originales a partir de las dos partes:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
DROP TABLE IF EXISTS line_details;
DROP TABLE IF EXISTS line_products;
CREATE TEMP TABLE line_products (product_id INTEGER PRIMARY KEY, product_name TEXT NOT NULL);
INSERT INTO line_products (product_id, product_name) SELECT DISTINCT product_id, product_name FROM order_lines_flat;
CREATE TEMP TABLE line_details (order_id INTEGER NOT NULL, product_id INTEGER NOT NULL REFERENCES line_products (product_id), quantity INTEGER NOT NULL, customer_id INTEGER NOT NULL, customer_email TEXT NOT NULL, PRIMARY KEY (order_id, product_id));
INSERT INTO line_details (order_id, product_id, quantity, customer_id, customer_email) SELECT order_id, product_id, quantity, customer_id, customer_email FROM order_lines_flat;
SELECT COUNT(*) AS rebuilt_rows FROM (SELECT d.order_id, d.product_id, d.quantity, p.product_name, d.customer_id, d.customer_email FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id) AS rebuilt;
SELECT d.order_id, d.product_id, d.quantity, p.product_name, d.customer_id, d.customer_email FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id EXCEPT SELECT order_id, product_id, quantity, product_name, customer_id, customer_email FROM order_lines_flat;
```

Intenta guardar un segundo nombre para el producto 1:

```sql
INSERT INTO line_products (product_id, product_name) VALUES (1, 'USB-C cable (1 m)');
```

Cambia el nombre del producto en su único lugar y comprueba de nuevo:

```sql
UPDATE line_products SET product_name = 'USB-C cable (1 m)' WHERE product_id = 1;
SELECT d.product_id, COUNT(DISTINCT p.product_name) AS names FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id GROUP BY d.product_id HAVING COUNT(DISTINCT p.product_name) > 1;
```

## Resultados esperados

La tabla plana tiene 12 filas para 11 productos, así que un nombre está guardado dos veces. Ambas comprobaciones de dependencia no devuelven filas al principio. Después del update, el producto 1 tiene 2 nombres distintos, que es la anomalía. El join de las dos partes reconstruye 12 filas, y la consulta con EXCEPT no devuelve filas, así que son exactamente las líneas originales. Un segundo nombre para el producto 1 falla con UNIQUE constraint failed: line_products.product_id o duplicate key value violates unique constraint. Después del cambio de nombre, la comprobación de nombres no devuelve filas: la anomalía ya no puede ocurrir.

## Errores comunes

Copiar columnas descriptivas en tablas de líneas por comodidad. Tratar una comprobación de dependencia que pasa hoy como prueba del diseño. Descomponer por una columna que no es determinante, lo que pierde o inventa filas. Normalizar sin conocer las dependencias reales.

## Seguridad

Las tablas plana y descompuesta son copias temporales; el dataset solo se lee.

## Actividad guiada

Escribe la comprobación de dependencia de customer_email en la tabla plana después de cambiar el correo de una fila. Después descompón las columnas del cliente en su propia tabla y demuestra con un join que la descomposición es sin pérdidas.

## Resumen

La 2FN elimina las dependencias parciales y la 3FN las transitivas; descompón cada dependencia en una tabla cuya clave es su determinante y comprueba que el join no pierde filas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Primera forma normal](../first-normal-form/README.es.md) · [Siguiente: BCNF y cuándo detenerse](../bcnf-and-limits/README.es.md)
