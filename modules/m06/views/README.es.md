# Vistas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encapsular consultas en vistas y reconocer sus límites

## Prerrequisitos

[Tablas derivadas](../../m05/derived-tables/README.es.md) y [Joins con agregación](../../m04/joins-with-aggregation/README.es.md).

## Conceptos

Una vista es una consulta guardada con un nombre. Seleccionar de ella ejecuta la consulta sobre los datos actuales, así que una vista nunca queda desactualizada y no guarda filas. Las vistas dan un nombre estable a una consulta compleja, ocultan columnas que el lector no necesita y permiten hacer join con una agregación como si fuera una tabla.

Las vistas tienen límites. Cambiar datos a través de una vista solo funciona en algunos casos: PostgreSQL actualiza automáticamente las vistas simples sobre una tabla, pero no las vistas con GROUP BY, DISTINCT o joins; SQLite nunca cambia datos a través de una vista, salvo que escribas triggers INSTEAD OF. Una vista tampoco aporta velocidad por sí sola, porque la consulta se ejecuta cada vez. Como las tablas de este módulo, las vistas de aquí son temporales.

## Ejemplos

Una vista de totales de pedidos, filtrada y unida a orders:

```sql
DROP VIEW IF EXISTS order_totals;
CREATE TEMP VIEW order_totals AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id;
SELECT order_id, total_cents FROM order_totals WHERE total_cents > 6000 ORDER BY order_id;
SELECT o.status, SUM(t.total_cents) AS revenue_cents FROM orders AS o JOIN order_totals AS t ON t.order_id = o.order_id GROUP BY o.status ORDER BY o.status;
```

La vista refleja los datos actuales. Dentro de una transacción, borra los artículos de un pedido y cuenta otra vez; después deshazlo:

```sql
BEGIN;
DELETE FROM order_items WHERE order_id = 6;
SELECT COUNT(*) AS orders_with_items FROM order_totals;
ROLLBACK;
```

Insertar en la vista agregada:

```sql
INSERT INTO order_totals (order_id, total_cents) VALUES (7, 100);
```

Actualizar a través de una vista simple, dentro de una transacción que se deshace:

```sql
DROP VIEW IF EXISTS storage_products;
CREATE TEMP VIEW storage_products AS SELECT product_id, sku, unit_price_cents FROM products WHERE category_id = 4;
BEGIN;
UPDATE storage_products SET unit_price_cents = unit_price_cents + 10 WHERE sku = 'STO-001';
ROLLBACK;
```

## Resultados esperados

Los pedidos 2 (8470), 4 (7960) y 5 (6860) tienen un total superior a 6000. Los ingresos por estado son cancelled 7960, pending 8740 y shipped 20160. Después del delete, la vista cuenta 5 pedidos con artículos; ROLLBACK restaura el pedido 6. Insertar en order_totals falla: SQLite informa cannot modify order_totals because it is a view y PostgreSQL informa cannot insert into view "order_totals". La actualización a través de la vista simple funciona en PostgreSQL y cambia STO-001 en products, y luego ROLLBACK la deshace; SQLite informa cannot modify storage_products because it is a view.

## Errores comunes

Esperar que una vista guarde una instantánea. Escribir a través de una vista y olvidar que el cambio va a la tabla base. Apilar vistas sobre vistas hasta que nadie pueda leer el plan. Usar SELECT * en una vista y esperar que las columnas nuevas aparezcan automáticamente.

## Seguridad

Los dos ejemplos que cambian datos se ejecutan dentro de BEGIN ... ROLLBACK, así que el dataset se restaura. Comprueba siempre qué tabla base cambia una vista escribible antes de ejecutar UPDATE a través de ella.

## Actividad guiada

Crea una vista temporal customer_order_counts con el nombre de cada cliente y su número de pedidos, incluidos los clientes sin ninguno. Consúltala para encontrar clientes sin pedidos y explica por qué la vista sigue respondiendo bien después de insertar un pedido nuevo.

## Resumen

Una vista da nombre a una consulta y siempre lee los datos actuales; no guarda nada, no acelera nada por sí sola y solo es escribible en casos limitados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Eliminar objetos de forma segura](../dropping-safely/README.es.md) · [Siguiente: Columnas generadas](../generated-columns/README.es.md)
