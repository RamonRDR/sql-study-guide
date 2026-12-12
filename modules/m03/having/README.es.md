# Filtrar grupos con HAVING

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir el filtrado de filas con WHERE del filtrado de grupos con HAVING

## Prerrequisitos

[GROUP BY](../group-by/README.es.md).

## Conceptos

Una consulta se evalúa en un orden lógico: FROM, WHERE, GROUP BY, HAVING, SELECT y por último ORDER BY. WHERE se ejecuta antes del agrupamiento y decide qué filas entran en los grupos, por eso no puede usar agregaciones. HAVING se ejecuta después del agrupamiento y decide qué grupos se quedan, por eso normalmente prueba una agregación.

Pon las condiciones sobre filas individuales en WHERE y las condiciones sobre un grupo entero en HAVING. Una condición de fila escrita en HAVING puede funcionar, pero filtra más tarde y se lee peor. Una agregación escrita en WHERE es un error en ambos motores, con mensajes distintos.

## Ejemplos

Productos con poco stock, clientes con dos o más pedidos no cancelados, proveedores con un producto activo caro y el error de una agregación en WHERE:

```sql
SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY product_id;
SELECT customer_id, COUNT(*) AS orders FROM orders WHERE status <> 'cancelled' GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id;
SELECT supplier_id, COUNT(*) AS products FROM products WHERE active = 1 GROUP BY supplier_id HAVING MAX(unit_price_cents) > 2000 ORDER BY supplier_id;
SELECT category_id, COUNT(*) AS products FROM products WHERE COUNT(*) > 2 GROUP BY category_id;
```

## Resultados esperados

Cuatro productos tienen menos de 20 unidades en stock: el producto 3 con 19, el 4 con 14, el 6 con 8 y el 10 con 11. Los clientes 1 y 2 tienen dos pedidos cada uno. Los proveedores 1 y 3 se mantienen, con 4 y 3 productos activos; el proveedor 2 se elimina porque su producto activo más caro cuesta 1690. La última consulta falla: SQLite informa misuse of aggregate: COUNT() y PostgreSQL informa aggregate functions are not allowed in WHERE.

## Errores comunes

Escribir una agregación en WHERE. Mover un filtro de fila a HAVING y hacer la intención más difícil de leer. Olvidar que WHERE ya eliminó filas cuando HAVING las cuenta, como el pedido cancelado del cliente 3.

## Seguridad

Estas consultas solo leen datos. Cuando un informe apoya una decisión, anota qué filas elimina WHERE antes de formar los grupos.

## Actividad guiada

Encuentra los almacenes cuyo movimiento neto, la suma de quantity, es mayor que 200 unidades. Después cuenta solo los movimientos de venta por almacén y conserva los almacenes con más de tres, decidiendo qué condición va en WHERE y cuál en HAVING.

## Resumen

WHERE filtra filas antes del agrupamiento y HAVING filtra grupos después; las agregaciones van en HAVING, nunca en WHERE.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: GROUP BY](../group-by/README.es.md) · [Siguiente: COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../count-variants/README.es.md)
