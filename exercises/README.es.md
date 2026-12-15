# Ejercicios SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resolver 30 ejercicios SQL corregidos por comparación determinista de resultados

## Prerrequisitos

[El dataset de práctica de inventario](../modules/m00/inventory-dataset/README.es.md)

## Instrucciones

Escriba una consulta por ejercicio y ejecútela sobre una copia nueva del dataset de práctica en una base desechable. Es correcta cuando el resultado tiene las columnas esperadas en orden y los mismos valores, comparados como texto, con el mismo orden de filas cuando el ejercicio dice que el orden importa. Cualquier consulta que produzca ese resultado es correcta; la solución de referencia es una opción. Anote su puntuación como x/30.

[Catálogo canónico](../curriculum/assessment-catalog.json) · [Especificación técnica](../docs/specs/quizzes-exercises/README.es.md)

## Ejercicios

### EJ01 · Lista de precios de productos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [SELECT y lista de columnas](../modules/m02/select-columns/README.es.md) · [Ordenar con ORDER BY](../modules/m02/order-by/README.es.md)

Liste SKU, nombre y precio unitario en céntimos de todos los productos, del más barato al más caro. Desempate por SKU.

Columnas esperadas: `sku`, `name`, `unit_price_cents`. El orden de las filas importa.

### EJ02 · Productos inactivos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [Filtrar con WHERE](../modules/m02/where-filters/README.es.md)

Devuelva product_id y nombre de todos los productos inactivos.

Columnas esperadas: `product_id`, `name`. El orden de las filas no importa.

### EJ03 · Cables por prefijo de SKU

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [IN, BETWEEN y LIKE](../modules/m02/in-between-like/README.es.md)

Devuelva SKU y nombre de los productos cuyo SKU empieza por CAB, ordenados por SKU.

Columnas esperadas: `sku`, `name`. El orden de las filas importa.

### EJ04 · Pedidos en un rango de fechas

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [IN, BETWEEN y LIKE](../modules/m02/in-between-like/README.es.md) · [Ordenar con ORDER BY](../modules/m02/order-by/README.es.md)

Devuelva order_id y ordered_on de los pedidos realizados del 2026-01-10 al 2026-01-20 inclusive, por fecha.

Columnas esperadas: `order_id`, `ordered_on`. El orden de las filas importa.

### EJ05 · Pedidos por estado

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [GROUP BY](../modules/m03/group-by/README.es.md) · [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../modules/m03/count-variants/README.es.md)

Cuente los pedidos de cada estado. Devuelva status y order_count, ordenados por estado.

Columnas esperadas: `status`, `order_count`. El orden de las filas importa.

### EJ06 · Estadísticas de precio

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [Funciones de agregación](../modules/m03/aggregate-functions/README.es.md)

Devuelva el precio unitario mínimo y máximo entre los productos activos, como min_price y max_price.

Columnas esperadas: `min_price`, `max_price`. El orden de las filas importa.

### EJ07 · Productos con su categoría

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [INNER JOIN](../modules/m04/inner-join/README.es.md)

Liste el nombre de cada producto con el nombre de su categoría, ordenado por product_id. Nombre las columnas product y category.

Columnas esperadas: `product`, `category`. El orden de las filas importa.

### EJ08 · Productos por proveedor

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [INNER JOIN](../modules/m04/inner-join/README.es.md) · [GROUP BY](../modules/m03/group-by/README.es.md)

Devuelva el nombre de cada proveedor y su número de productos como product_count, ordenado por nombre de proveedor.

Columnas esperadas: `supplier`, `product_count`. El orden de las filas importa.

### EJ09 · Pedidos por cliente, incluido cero

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [LEFT JOIN y coincidencias ausentes](../modules/m04/left-join/README.es.md) · [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../modules/m03/count-variants/README.es.md)

Devuelva el nombre de todos los clientes con su número de pedidos como order_count, incluidos los clientes sin pedidos, ordenado por customer_id.

Columnas esperadas: `name`, `order_count`. El orden de las filas importa.

### EJ10 · Valor de cada pedido

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [Funciones de agregación](../modules/m03/aggregate-functions/README.es.md) · [INNER JOIN](../modules/m04/inner-join/README.es.md)

Devuelva order_id y el total del pedido en céntimos como total_cents (cantidad por precio unitario), ordenado por order_id.

Columnas esperadas: `order_id`, `total_cents`. El orden de las filas importa.

### EJ11 · Clientes con varios pedidos

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [Filtrar grupos con HAVING](../modules/m03/having/README.es.md)

Devuelva el customer_id de los clientes con más de un pedido, con order_count, ordenado por customer_id.

Columnas esperadas: `customer_id`, `order_count`. El orden de las filas importa.

### EJ12 · Franjas de precio

Dificultad: Fundamental · Seniority recomendado: Junior · Formato: Consulta SQL.

Referencias curriculares: [Expresiones CASE](../modules/m02/case-expressions/README.es.md)

Devuelva sku y una columna band: 'low' por debajo de 1000 céntimos, 'mid' de 1000 a 2499, 'high' desde 2500. Ordene por sku.

Columnas esperadas: `sku`, `band`. El orden de las filas importa.

### EM01 · Productos nunca pedidos

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Semi-joins y anti-joins](../modules/m04/semi-anti-joins/README.es.md) · [Subconsultas con IN y EXISTS](../modules/m05/in-exists-subqueries/README.es.md)

Devuelva product_id y nombre de los productos que no aparecen en ningún artículo de pedido.

Columnas esperadas: `product_id`, `name`. El orden de las filas no importa.

### EM02 · Ingresos enviados por categoría

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [LEFT JOIN y coincidencias ausentes](../modules/m04/left-join/README.es.md) · [Agregación condicional](../modules/m03/conditional-aggregation/README.es.md)

Para cada categoría, devuelva name y revenue_cents solo de pedidos enviados, incluido 0 para categorías sin ventas enviadas. Ordene por name.

Columnas esperadas: `name`, `revenue_cents`. El orden de las filas importa.

### EM03 · Stock disponible por almacén

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [GROUP BY](../modules/m03/group-by/README.es.md) · [INNER JOIN](../modules/m04/inner-join/README.es.md)

Devuelva code del almacén, sku y on_hand (suma de cantidades de movimientos) para cada par con stock, ordenado por code y sku.

Columnas esperadas: `code`, `sku`, `on_hand`. El orden de las filas importa.

### EM04 · Producto más caro por categoría

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Fundamentos de window functions](../modules/m05/window-basics/README.es.md) · [Funciones de ranking](../modules/m05/ranking-functions/README.es.md)

Devuelva category_id, sku y unit_price_cents del producto más caro de cada categoría, ordenado por category_id.

Columnas esperadas: `category_id`, `sku`, `unit_price_cents`. El orden de las filas importa.

### EM05 · Ingresos acumulados por fecha

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Totales acumulados y frames](../modules/m05/running-totals/README.es.md)

Para pedidos enviados, devuelva ordered_on, el total del pedido como total_cents y running_cents, la suma acumulada por fecha. Ordene por fecha.

Columnas esperadas: `ordered_on`, `total_cents`, `running_cents`. El orden de las filas importa.

### EM06 · Pedido anterior por cliente

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [LAG, LEAD y comparaciones entre períodos](../modules/m05/lag-lead/README.es.md)

Para los clientes 1 y 2, devuelva customer_id, order_id y previous_order_id (NULL en el primer pedido), ordenado por customer_id y ordered_on.

Columnas esperadas: `customer_id`, `order_id`, `previous_order_id`. El orden de las filas importa.

### EM07 · Clientes por encima del gasto medio

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Common table expressions](../modules/m05/common-table-expressions/README.es.md)

Usando una CTE del gasto no cancelado por cliente, devuelva customer_id y spend_cents de los clientes por encima del gasto medio, ordenado por customer_id.

Columnas esperadas: `customer_id`, `spend_cents`. El orden de las filas importa.

### EM08 · Productos pedidos juntos

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Self joins](../modules/m04/self-join/README.es.md)

Devuelva cada par de product_ids que aparecen en el mismo pedido, una vez por par con first_id < second_id, ordenado por ambos IDs.

Columnas esperadas: `first_id`, `second_id`. El orden de las filas importa.

### EM09 · Pivote de estado de pedido

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Agregación condicional](../modules/m03/conditional-aggregation/README.es.md)

Devuelva una fila con las columnas shipped, pending y cancelled con el número de pedidos de cada estado.

Columnas esperadas: `shipped`, `pending`, `cancelled`. El orden de las filas importa.

### EM10 · Productos recibidos y vendidos

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [UNION, INTERSECT y EXCEPT](../modules/m04/set-operations/README.es.md)

Devuelva los product_ids con al menos un movimiento de recepción y al menos uno de venta, ordenados por product_id.

Columnas esperadas: `product_id`. El orden de las filas importa.

### EM11 · Lista de SKU por categoría

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [Funciones de texto](../modules/m02/text-functions/README.es.md) · [GROUP BY](../modules/m03/group-by/README.es.md)

Devuelva category_id y los SKU de sus productos en un único texto, ordenados y separados por ', ', como skus. Ordene por category_id.

Columnas esperadas: `category_id`, `skus`. El orden de las filas importa.

### EM12 · Upsert de una categoría

Dificultad: Intermedia · Seniority recomendado: Mid-level · Formato: Consulta SQL.

Referencias curriculares: [UPSERT con ON CONFLICT](../modules/m07/upsert/README.es.md)

En una copia de trabajo, inserte la categoría 4 'Storage Boxes' o renómbrela si el ID existe, devolviendo category_id y name.

Columnas esperadas: `category_id`, `name`. El orden de las filas importa.

### ES01 · Calendario de días de pedido de enero

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Consulta SQL.

Referencias curriculares: [CTEs recursivas](../modules/m05/recursive-ctes/README.es.md)

Genere todas las fechas del 2026-01-05 al 2026-01-12 y devuelva day y order_count (0 cuando no haya), ordenado por day.

Columnas esperadas: `day`, `order_count`. El orden de las filas importa.

### ES02 · Conciliar ventas con stock

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Consulta SQL.

Referencias curriculares: [Informes de ventas e inventario](../projects/sales-stock-reports/README.es.md) · [Joins con agregación](../modules/m04/joins-with-aggregation/README.es.md)

Para pedidos enviados, compare las unidades vendidas por producto con las unidades en los movimientos de venta. Devuelva product_id, sold_units y moved_units donde difieran, ordenado por product_id.

Columnas esperadas: `product_id`, `sold_units`, `moved_units`. El orden de las filas importa.

### ES03 · Participación en ingresos por categoría

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Consulta SQL.

Referencias curriculares: [Funciones de ranking](../modules/m05/ranking-functions/README.es.md) · [Fundamentos de window functions](../modules/m05/window-basics/README.es.md)

Para pedidos no cancelados, devuelva el nombre de la categoría, revenue_cents y share_pct, el porcentaje del ingreso total redondeado a un decimal, ordenado por ingresos descendente.

Columnas esperadas: `name`, `revenue_cents`, `share_pct`. El orden de las filas importa.

### ES04 · Segunda página con paginación por clave

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Consulta SQL.

Referencias curriculares: [Paginación por clave](../modules/m09/keyset-pagination/README.es.md)

Las páginas tienen 3 productos ordenados por unit_price_cents descendente y luego product_id. La última fila de la página 1 fue (2190, 3). Devuelva product_id y unit_price_cents de la página 2.

Columnas esperadas: `product_id`, `unit_price_cents`. El orden de las filas importa.

### ES05 · Clientes con varios cables

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Consulta SQL.

Referencias curriculares: [Relaciones muchos a muchos](../modules/m08/many-to-many/README.es.md) · [Filtrar grupos con HAVING](../modules/m03/having/README.es.md)

Devuelva el customer_id de los clientes que, sumando todos sus pedidos, compraron al menos dos productos distintos de la categoría 1 (Cables). Ordene por customer_id.

Columnas esperadas: `customer_id`. El orden de las filas importa.

### ES06 · Saldo de stock tras cada movimiento

Dificultad: Avanzada · Seniority recomendado: Senior · Formato: Consulta SQL.

Referencias curriculares: [LAG, LEAD y comparaciones entre períodos](../modules/m05/lag-lead/README.es.md) · [Análisis con window functions](../projects/window-analytics/README.es.md)

Para el producto 1 en cualquier almacén, devuelva movement_id, quantity y balance, el stock acumulado tras cada movimiento, ordenado por moved_on y movement_id.

Columnas esperadas: `movement_id`, `quantity`, `balance`. El orden de las filas importa.

## Respuestas

**EJ01 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT sku, name, unit_price_cents FROM products ORDER BY unit_price_cents, sku;
```

Resultado esperado:

```text
sku | name | unit_price_cents
OFF-001 | Sticky notes pack | 450
STO-003 | Label holder (5) | 540
STO-002 | Shelf divider | 690
OFF-002 | Ballpoint pens (10) | 790
TOL-003 | Utility knife | 890
TOL-002 | Tape measure 5 m | 1150
CAB-001 | USB-C cable 1 m | 1290
CAB-002 | USB-C cable 2 m | 1690
STO-001 | Plastic bin 20 L | 1990
CAB-003 | HDMI cable 2 m | 2190
OFF-003 | A4 paper ream | 2490
TOL-001 | Screwdriver set | 3490
```

Seleccione las tres columnas y ordene por precio, con sku como desempate determinista.

**EJ02 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT product_id, name FROM products WHERE active = 0;
```

Resultado esperado:

```text
product_id | name
6 | Utility knife
```

active se guarda como 0 o 1 en ambos motores, así que compare con 0.

**EJ03 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT sku, name FROM products WHERE sku LIKE 'CAB-%' ORDER BY sku;
```

Resultado esperado:

```text
sku | name
CAB-001 | USB-C cable 1 m
CAB-002 | USB-C cable 2 m
CAB-003 | HDMI cable 2 m
```

LIKE con % al final coincide con el prefijo; los SKU están en mayúsculas, así que la sensibilidad a mayúsculas no importa aquí.

**EJ04 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT order_id, ordered_on FROM orders WHERE ordered_on BETWEEN '2026-01-10' AND '2026-01-20' ORDER BY ordered_on;
```

Resultado esperado:

```text
order_id | ordered_on
3 | 2026-01-12
4 | 2026-01-15
5 | 2026-01-20
```

BETWEEN incluye ambos extremos. Las fechas ISO se comparan correctamente como texto en SQLite y como DATE en PostgreSQL.

**EJ05 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT status, count(*) AS order_count FROM orders GROUP BY status ORDER BY status;
```

Resultado esperado:

```text
status | order_count
cancelled | 1
pending | 2
shipped | 3
```

Agrupe por estado y cuente las filas de cada grupo.

**EJ06 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT min(unit_price_cents) AS min_price, max(unit_price_cents) AS max_price FROM products WHERE active = 1;
```

Resultado esperado:

```text
min_price | max_price
450 | 3490
```

Filtre primero con WHERE y luego agregue las filas restantes en una.

**EJ07 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT p.name AS product, c.name AS category FROM products AS p JOIN categories AS c ON c.category_id = p.category_id ORDER BY p.product_id;
```

Resultado esperado:

```text
product | category
USB-C cable 1 m | Cables
USB-C cable 2 m | Cables
HDMI cable 2 m | Cables
Screwdriver set | Hand Tools
Tape measure 5 m | Hand Tools
Utility knife | Hand Tools
Sticky notes pack | Office Supplies
Ballpoint pens (10) | Office Supplies
A4 paper ream | Office Supplies
Plastic bin 20 L | Storage
Shelf divider | Storage
Label holder (5) | Storage
```

Haga el join por la clave foránea y asigne alias a ambas columnas name para que no choquen.

**EJ08 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT s.name AS supplier, count(*) AS product_count FROM suppliers AS s JOIN products AS p ON p.supplier_id = s.supplier_id GROUP BY s.supplier_id, s.name ORDER BY s.name;
```

Resultado esperado:

```text
supplier | product_count
Atlas Parts Co. | 4
Blue Harbor Supply | 4
Cedar Line Goods | 4
```

Todos los proveedores tienen productos, así que basta un inner join; agrupe por la clave y el nombre.

**EJ09 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT c.name, count(o.order_id) AS order_count FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY c.customer_id;
```

Resultado esperado:

```text
name | order_count
Ana Example | 2
Bruno Sample | 2
Carla Demo | 1
Diego Test | 1
Elena Mock | 0
```

LEFT JOIN conserva a Elena Mock, y count(o.order_id) ignora el NULL, así que obtiene 0; count(*) daría 1.

**EJ10 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT order_id, sum(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
```

Resultado esperado:

```text
order_id | total_cents
1 | 4830
2 | 8470
3 | 3310
4 | 7960
5 | 6860
6 | 5430
```

Use el precio guardado en la línea del pedido, que es el precio en el momento de la venta.

**EJ11 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT customer_id, count(*) AS order_count FROM orders GROUP BY customer_id HAVING count(*) > 1 ORDER BY customer_id;
```

Resultado esperado:

```text
customer_id | order_count
1 | 2
2 | 2
```

HAVING filtra grupos después de la agregación; WHERE no puede usar count(*).

**EJ12 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT sku, CASE WHEN unit_price_cents < 1000 THEN 'low' WHEN unit_price_cents < 2500 THEN 'mid' ELSE 'high' END AS band FROM products ORDER BY sku;
```

Resultado esperado:

```text
sku | band
CAB-001 | mid
CAB-002 | mid
CAB-003 | mid
OFF-001 | low
OFF-002 | low
OFF-003 | mid
STO-001 | mid
STO-002 | low
STO-003 | low
TOL-001 | high
TOL-002 | mid
TOL-003 | low
```

CASE devuelve la primera rama que coincide, así que las condiciones solo necesitan los límites superiores.

**EM01 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT p.product_id, p.name FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM order_items AS oi WHERE oi.product_id = p.product_id);
```

Resultado esperado:

```text
product_id | name
6 | Utility knife
```

NOT EXISTS es un anti-join que sigue siendo correcto aunque la subconsulta pudiera devolver NULL, a diferencia de NOT IN.

**EM02 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT c.name, coalesce(sum(CASE WHEN o.status = 'shipped' THEN oi.quantity * oi.unit_price_cents END), 0) AS revenue_cents FROM categories AS c LEFT JOIN products AS p ON p.category_id = c.category_id LEFT JOIN order_items AS oi ON oi.product_id = p.product_id LEFT JOIN orders AS o ON o.order_id = oi.order_id GROUP BY c.category_id, c.name ORDER BY c.name;
```

Resultado esperado:

```text
name | revenue_cents
Cables | 4770
Hand Tools | 5790
Office Supplies | 9600
Storage | 0
```

Poner la prueba de estado en WHERE eliminaría Storage; la agregación condicional conserva todas las categorías, y coalesce convierte la suma vacía en 0.

**EM03 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT w.code, p.sku, sum(m.quantity) AS on_hand FROM stock_movements AS m JOIN warehouses AS w ON w.warehouse_id = m.warehouse_id JOIN products AS p ON p.product_id = m.product_id GROUP BY w.code, p.sku HAVING sum(m.quantity) > 0 ORDER BY w.code, p.sku;
```

Resultado esperado:

```text
code | sku | on_hand
WH-N | CAB-001 | 48
WH-N | CAB-002 | 30
WH-N | OFF-001 | 95
WH-N | OFF-003 | 38
WH-N | STO-003 | 45
WH-N | TOL-001 | 14
WH-S | CAB-003 | 19
WH-S | OFF-002 | 57
WH-S | STO-001 | 11
WH-S | STO-002 | 30
WH-S | TOL-002 | 23
WH-S | TOL-003 | 8
```

Las ventas se guardan como movimientos negativos, así que la suma simple es el saldo; HAVING conserva solo saldos positivos.

**EM04 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents, row_number() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn FROM products) AS ranked WHERE rn = 1 ORDER BY category_id;
```

Resultado esperado:

```text
category_id | sku | unit_price_cents
1 | CAB-003 | 2190
2 | TOL-001 | 3490
3 | OFF-003 | 2490
4 | STO-001 | 1990
```

row_number en una tabla derivada elige una fila por grupo; el desempate por sku mantiene el resultado determinista.

**EM05 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT o.ordered_on, sum(oi.quantity * oi.unit_price_cents) AS total_cents, sum(sum(oi.quantity * oi.unit_price_cents)) OVER (ORDER BY o.ordered_on) AS running_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status = 'shipped' GROUP BY o.order_id, o.ordered_on ORDER BY o.ordered_on;
```

Resultado esperado:

```text
ordered_on | total_cents | running_cents
2026-01-05 | 4830 | 4830
2026-01-07 | 8470 | 13300
2026-01-20 | 6860 | 20160
```

Una ventana sobre un agregado se ejecuta después de GROUP BY, así que sum(sum(...)) OVER acumula los totales por pedido.

**EM06 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT customer_id, order_id, lag(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS previous_order_id FROM orders WHERE customer_id IN (1, 2) ORDER BY customer_id, ordered_on;
```

Resultado esperado:

```text
customer_id | order_id | previous_order_id
1 | 1 | NULL
1 | 3 | 1
2 | 2 | NULL
2 | 6 | 2
```

lag lee la fila anterior dentro de cada partición y devuelve NULL cuando no la hay.

**EM07 · Solución de referencia**

SQLite y PostgreSQL:

```sql
WITH spend AS (SELECT o.customer_id, sum(oi.quantity * oi.unit_price_cents) AS spend_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id) SELECT customer_id, spend_cents FROM spend WHERE spend_cents > (SELECT avg(spend_cents) FROM spend) ORDER BY customer_id;
```

Resultado esperado:

```text
customer_id | spend_cents
2 | 13900
```

La CTE se referencia dos veces: una para las filas y otra dentro de la subconsulta escalar de la media.

**EM08 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT DISTINCT a.product_id AS first_id, b.product_id AS second_id FROM order_items AS a JOIN order_items AS b ON b.order_id = a.order_id AND a.product_id < b.product_id ORDER BY first_id, second_id;
```

Resultado esperado:

```text
first_id | second_id
1 | 7
1 | 11
2 | 12
3 | 5
3 | 8
4 | 9
5 | 8
```

Un self-join por order_id empareja las líneas; la condición < elimina pares consigo mismo y duplicados espejados.

**EM09 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END) AS shipped, sum(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending, sum(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled FROM orders;
```

Resultado esperado:

```text
shipped | pending | cancelled
3 | 2 | 1
```

La agregación condicional pivota sin sintaxis específica de motor. PostgreSQL también ofrece count(*) FILTER (WHERE ...), y SQLite admite FILTER desde la 3.30.

**EM10 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT product_id FROM stock_movements WHERE reason = 'receipt' INTERSECT SELECT product_id FROM stock_movements WHERE reason = 'sale' ORDER BY product_id;
```

Resultado esperado:

```text
product_id
1
3
4
5
7
8
9
```

INTERSECT devuelve filas distintas presentes en ambas entradas; ORDER BY se aplica a toda la consulta compuesta.

**EM11 · Solución de referencia**

SQLite:

```sql
SELECT category_id, group_concat(sku, ', ') AS skus FROM (SELECT category_id, sku FROM products ORDER BY category_id, sku) AS s GROUP BY category_id ORDER BY category_id;
```

PostgreSQL:

```sql
SELECT category_id, string_agg(sku, ', ' ORDER BY sku) AS skus FROM products GROUP BY category_id ORDER BY category_id;
```

Resultado esperado:

```text
category_id | skus
1 | CAB-001, CAB-002, CAB-003
2 | TOL-001, TOL-002, TOL-003
3 | OFF-001, OFF-002, OFF-003
4 | STO-001, STO-002, STO-003
```

La función difiere: SQLite tiene group_concat y PostgreSQL tiene string_agg con ORDER BY dentro de la llamada. En SQLite antes de la 3.44, alimentar group_concat con una subconsulta ordenada sigue ese orden en la práctica, pero sin garantía; SQLite 3.44+ acepta group_concat(sku, ', ' ORDER BY sku), que sí lo garantiza.

**EM12 · Solución de referencia**

SQLite y PostgreSQL:

```sql
INSERT INTO categories (category_id, name) VALUES (4, 'Storage Boxes') ON CONFLICT (category_id) DO UPDATE SET name = excluded.name RETURNING category_id, name;
```

Resultado esperado:

```text
category_id | name
4 | Storage Boxes
```

ON CONFLICT ... DO UPDATE con excluded es común a ambos motores; RETURNING muestra la fila final.

**ES01 · Solución de referencia**

SQLite:

```sql
WITH RECURSIVE days(day) AS (SELECT '2026-01-05' UNION ALL SELECT date(day, '+1 day') FROM days WHERE day < '2026-01-12') SELECT d.day, count(o.order_id) AS order_count FROM days AS d LEFT JOIN orders AS o ON o.ordered_on = d.day GROUP BY d.day ORDER BY d.day;
```

PostgreSQL:

```sql
WITH RECURSIVE days(day) AS (SELECT DATE '2026-01-05' UNION ALL SELECT day + 1 FROM days WHERE day < DATE '2026-01-12') SELECT d.day, count(o.order_id) AS order_count FROM days AS d LEFT JOIN orders AS o ON o.ordered_on = d.day GROUP BY d.day ORDER BY d.day;
```

Resultado esperado:

```text
day | order_count
2026-01-05 | 1
2026-01-06 | 0
2026-01-07 | 1
2026-01-08 | 0
2026-01-09 | 0
2026-01-10 | 0
2026-01-11 | 0
2026-01-12 | 1
```

Una CTE recursiva construye el calendario y un LEFT JOIN rellena los huecos con 0. La aritmética de fechas difiere: SQLite usa date(day, '+1 day'), PostgreSQL suma un entero a un DATE.

**ES02 · Solución de referencia**

SQLite y PostgreSQL:

```sql
WITH sold AS (SELECT oi.product_id, sum(oi.quantity) AS units FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status = 'shipped' GROUP BY oi.product_id), moved AS (SELECT product_id, -sum(quantity) AS units FROM stock_movements WHERE reason = 'sale' GROUP BY product_id) SELECT s.product_id, s.units AS sold_units, coalesce(m.units, 0) AS moved_units FROM sold AS s LEFT JOIN moved AS m ON m.product_id = s.product_id WHERE s.units <> coalesce(m.units, 0) ORDER BY s.product_id;
```

Resultado esperado:

```text
product_id | sold_units | moved_units
(ninguna fila)
```

Agregue cada lado antes del join, para que ninguna suma multiplique a la otra. El dataset es coherente, así que el resultado esperado está vacío: una conciliación vacía es el caso de éxito.

**ES03 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT c.name, sum(oi.quantity * oi.unit_price_cents) AS revenue_cents, round(100.0 * sum(oi.quantity * oi.unit_price_cents) / sum(sum(oi.quantity * oi.unit_price_cents)) OVER (), 1) AS share_pct FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.category_id, c.name ORDER BY revenue_cents DESC;
```

Resultado esperado:

```text
name | revenue_cents | share_pct
Office Supplies | 9600 | 33.2
Cables | 7750 | 26.8
Hand Tools | 5790 | 20.0
Storage | 5760 | 19.9
```

Una ventana OVER () vacía da el total general junto a cada grupo. Multiplique por 100.0 para evitar la división entera; round(numeric, 1) funciona en ambos motores.

**ES04 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT product_id, unit_price_cents FROM products WHERE unit_price_cents < 2190 OR (unit_price_cents = 2190 AND product_id > 3) ORDER BY unit_price_cents DESC, product_id LIMIT 3;
```

Resultado esperado:

```text
product_id | unit_price_cents
10 | 1990
2 | 1690
1 | 1290
```

Con direcciones de ordenación mixtas no sirve la comparación de valores de fila, así que escriba la condición completa: precio menor, o mismo precio con ID mayor.

**ES05 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT o.customer_id FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE p.category_id = 1 GROUP BY o.customer_id HAVING count(DISTINCT oi.product_id) >= 2 ORDER BY o.customer_id;
```

Resultado esperado:

```text
customer_id
1
```

count(DISTINCT ...) en HAVING cuenta productos distintos entre pedidos, así que comprar el mismo cable dos veces no cuenta dos veces.

**ES06 · Solución de referencia**

SQLite y PostgreSQL:

```sql
SELECT movement_id, quantity, sum(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id;
```

Resultado esperado:

```text
movement_id | quantity | balance
1 | 50 | 50
12 | -2 | 48
```

Un marco ROWS con una ordenación única hace que cada saldo dependa exactamente de las filas anteriores, aunque dos movimientos compartan fecha.

## Navegación

[Guía](../docs/localized/README.es.md) · [Anterior: Quizzes Senior](../quizzes/senior/README.es.md) · [Siguiente: Preguntas de entrevista técnica](../interviews/questions/README.es.md)
