# Por qué existen los joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar cómo las claves conectan tablas y por qué los datos se dividen entre ellas

## Prerrequisitos

[Claves foráneas y relaciones](../../m01/foreign-keys/README.es.md) y [SELECT y lista de columnas](../../m02/select-columns/README.es.md).

## Conceptos

Una base de datos relacional guarda cada hecho una sola vez, en la tabla a la que pertenece. Una línea de pedido guarda solo el product_id del producto vendido; el sku, el nombre y el precio del producto están en products. Dividir los datos así evita contradicciones, como dos nombres distintos para el mismo producto, pero una pregunta que necesita hechos de ambas tablas tiene que volver a unirlos.

Un join hace exactamente eso: combina las filas de dos tablas cuyos valores de clave coinciden, normalmente una clave foránea en un lado y la clave primaria a la que se refiere en el otro. La cláusula ON indica la condición de coincidencia. Los alias de tabla, como oi para order_items y p para products, acortan la consulta y hacen inequívoca cada referencia de columna.

## Ejemplos

Las claves del pedido 2, los productos a los que se refieren y el join que lee ambos a la vez:

```sql
SELECT order_id, product_id, quantity FROM order_items WHERE order_id = 2 ORDER BY product_id;
SELECT product_id, sku, name FROM products WHERE product_id IN (4, 9) ORDER BY product_id;
SELECT oi.order_id, p.sku, p.name, oi.quantity FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id WHERE oi.order_id = 2 ORDER BY p.sku;
```

## Resultados esperados

El pedido 2 tiene dos líneas: el producto 4 con cantidad 1 y el producto 9 con cantidad 2. El producto 4 es TOL-001, Screwdriver set, y el producto 9 es OFF-003, A4 paper ream. El join devuelve las mismas dos líneas con sku y nombre: OFF-003, A4 paper ream, 2 y TOL-001, Screwdriver set, 1.

## Errores comunes

Copiar nombres en todas las tablas para evitar joins y dejar que las copias diverjan. Unir por columnas que solo parecen relacionadas, como dos columnas llamadas id, en lugar de la clave foránea declarada. Olvidar la cláusula ON.

## Seguridad

Los joins solo leen datos. Las claves foráneas declaradas documentan qué joins tienen sentido; el dataset las declara para todas las relaciones.

## Actividad guiada

Lista las líneas del pedido 5 solo con product_id y busca cada producto a mano en products. Por último escribe el join que devuelve sku, nombre y cantidad del pedido 5 y compáralo con tu búsqueda manual.

## Resumen

Los datos se dividen entre tablas para que cada hecho exista una vez; los joins emparejan valores de clave para volver a combinar esos hechos en una consulta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: INNER JOIN](../inner-join/README.es.md)
