# CROSS JOIN y productos cartesianos accidentales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer productos cartesianos intencionales y accidentales

## Prerrequisitos

[INNER JOIN](../inner-join/README.es.md).

## Conceptos

CROSS JOIN devuelve todas las combinaciones de filas de ambas tablas: el producto cartesiano. Con 12 productos y 2 almacenes devuelve 24 filas. Es útil a propósito, por ejemplo para construir una cuadrícula de todos los almacenes y categorías antes de contar lo que existe en cada celda.

El mismo producto aparece por accidente cuando falta una condición de join. Listar tablas con comas y olvidar la condición en WHERE, o escribir un ON que no relaciona las tablas, multiplica las filas. Un resultado con muchas más filas que cualquiera de las tablas, o totales demasiado grandes por un factor redondo, es la señal habitual.

## Ejemplos

Un producto intencionado, una cuadrícula de almacenes y categorías, un producto accidental y su corrección:

```sql
SELECT COUNT(*) AS combinations FROM products CROSS JOIN warehouses;
SELECT w.code, c.name AS category FROM warehouses AS w CROSS JOIN categories AS c ORDER BY w.code, c.name;
SELECT COUNT(*) AS rows_returned FROM orders, order_items;
SELECT COUNT(*) AS rows_returned FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id;
```

## Resultados esperados

La primera consulta devuelve 24 combinaciones. La cuadrícula devuelve 8 filas: WH-N y WH-S con Cables, Hand Tools, Office Supplies y Storage. Listar orders y order_items sin condición devuelve 72 filas, 6 pedidos por 12 líneas; unirlos por order_id devuelve las 12 líneas reales.

## Errores comunes

Usar la sintaxis con comas y olvidar la condición de join. Confiar en los totales sin comprobar el número de filas. Añadir DISTINCT para ocultar los duplicados de un producto accidental en lugar de corregir la condición.

## Seguridad

Un producto cartesiano de dos tablas grandes puede devolver millones de filas y sobrecargar el servidor. Cuenta primero las filas en tablas desconocidas y prefiere JOIN explícito con ON a las comas.

## Actividad guiada

Construye con CROSS JOIN la cuadrícula de todos los almacenes y todos los motivos de stock_movements, usando los tres valores de reason. Después predice su número de filas antes de ejecutarla.

## Resumen

CROSS JOIN devuelve todas las combinaciones a propósito; un producto cartesiano accidental viene de una condición de join ausente o equivocada y se nota en recuentos de filas inflados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Self joins](../self-join/README.es.md) · [Siguiente: Semi-joins y anti-joins](../semi-anti-joins/README.es.md)
