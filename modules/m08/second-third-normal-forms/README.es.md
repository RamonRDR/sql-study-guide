# Segunda y tercera formas normales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar dependencias parciales y transitivas

## Prerrequisitos

[Primera forma normal](../first-normal-form/README.es.md).

## Conceptos

Una dependencia funcional A → B significa que cada valor de A determina un único valor de B: un product_id determina un nombre de producto. La segunda forma normal (2FN) prohíbe las dependencias parciales, en las que una columna no clave depende solo de parte de una clave compuesta. La tercera forma normal (3FN) prohíbe las dependencias transitivas, en las que una columna no clave depende de otra columna no clave.

Una tabla plana de líneas de pedido con clave pedido y producto muestra ambas. El nombre del producto depende solo de product_id, que es parte de la clave, y el correo del cliente depende de customer_id, que no es clave de la línea. Cada repetición es una ocasión para una anomalía de actualización: cambia el nombre en una fila y la tabla pasa a tener dos nombres para un producto. Un GROUP BY con COUNT(DISTINCT) encuentra esas violaciones en los datos existentes.

La corrección descompone la tabla, llevando cada dependencia a una tabla cuya clave es su determinante. Una descomposición es sin pérdidas cuando el join de las partes devuelve exactamente las filas originales. El dataset ya está en 3FN; esta lección construye la tabla plana a partir de él a propósito.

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

Reconstruye la tabla plana, lleva los nombres de los productos a su propia tabla y vuelve a unirlas:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
DROP TABLE IF EXISTS line_products;
CREATE TEMP TABLE line_products AS SELECT DISTINCT product_id, product_name FROM order_lines_flat;
SELECT COUNT(*) AS rejoined_rows FROM order_lines_flat AS f JOIN line_products AS lp ON lp.product_id = f.product_id;
```

## Resultados esperados

La tabla plana tiene 12 filas para 11 productos, así que un nombre está guardado dos veces. Ambas comprobaciones de dependencia no devuelven filas al principio. Después del update, el producto 1 tiene 2 nombres distintos, que es la anomalía. La tabla descompuesta vuelve, con el join, a 12 filas, una por línea original.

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
