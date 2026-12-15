# Migración y refactorización de esquema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Normalizar un esquema defectuoso mediante migraciones ordenadas con script de reversión

## Prerrequisitos

[Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md) · [Segunda y tercera formas normales](../../modules/m08/second-third-normal-forms/README.es.md).

## Escenario

Una tabla antigua de ventas repite los nombres de clientes y productos en cada fila; renombrar un producto obliga a actualizar muchas filas, y olvidar una crea datos incoherentes. La normalizarás mediante migraciones ordenadas, demostrarás que no se perdió nada y mantendrás un script de reversión que restaura el diseño original.

## Tareas

1. Ejecuta el script inicial, que crea legacy_sales con cinco ventas.
2. Comprueba las premisas de la migración: cada email tiene un único nombre y cada SKU un único nombre de producto.
3. Escribe la migración 001 para crear shop_customers, shop_products y shop_sales, la 002 para copiar los datos y la 003 para conservar la tabla antigua como legacy_sales_archive en lugar de borrarla.
4. Demuestra que la migración no pierde datos y muestra que renombrar un producto ahora cambia una sola fila.
5. Escribe el script de reversión, ejecútalo y comprueba que la tabla original ha vuelto y que las tablas nuevas han desaparecido.

## Resultados esperados

Script inicial:

```sql
DROP TABLE IF EXISTS shop_sales;
DROP TABLE IF EXISTS shop_products;
DROP TABLE IF EXISTS shop_customers;
DROP TABLE IF EXISTS legacy_sales_archive;
DROP TABLE IF EXISTS legacy_sales;
CREATE TABLE legacy_sales (sale_id INTEGER PRIMARY KEY, customer_email TEXT NOT NULL, customer_name TEXT NOT NULL, sku TEXT NOT NULL, product_name TEXT NOT NULL, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL);
INSERT INTO legacy_sales (sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents) VALUES (1, 'mara@example.com', 'Mara Sample', 'KIT-001', 'Tea kettle', 1, 3290), (2, 'mara@example.com', 'Mara Sample', 'KIT-002', 'Mug set', 2, 1890), (3, 'noel@example.com', 'Noel Demo', 'KIT-001', 'Tea kettle', 1, 3290), (4, 'otto@example.com', 'Otto Test', 'KIT-003', 'Bread bin', 1, 2590), (5, 'noel@example.com', 'Noel Demo', 'KIT-002', 'Mug set', 1, 1890);
```

Comprobaciones previas, que no deben devolver filas:

```sql
SELECT customer_email FROM legacy_sales GROUP BY customer_email HAVING COUNT(DISTINCT customer_name) > 1;
SELECT sku FROM legacy_sales GROUP BY sku HAVING COUNT(DISTINCT product_name) > 1;
```

Después de las tres migraciones:

```sql
SELECT (SELECT COUNT(*) FROM shop_customers) AS customers, (SELECT COUNT(*) FROM shop_products) AS products, (SELECT COUNT(*) FROM shop_sales) AS sales;
SELECT s.sale_id, c.email, c.name, p.sku, p.name, s.quantity, s.unit_price_cents FROM shop_sales AS s JOIN shop_customers AS c ON c.customer_id = s.customer_id JOIN shop_products AS p ON p.product_id = s.product_id EXCEPT SELECT sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents FROM legacy_sales_archive;
UPDATE shop_products SET name = 'Tea kettle 1.5 L' WHERE sku = 'KIT-001';
SELECT DISTINCT p.name FROM shop_sales AS s JOIN shop_products AS p ON p.product_id = s.product_id WHERE p.sku = 'KIT-001';
```

```text
3 | 3 | 5

(ninguna fila)

Tea kettle 1.5 L
```

Después de la reversión, la primera consulta devuelve 5 y la segunda falla porque shop_sales ya no existe:

```sql
SELECT COUNT(*) AS sales FROM legacy_sales;
SELECT COUNT(*) FROM shop_sales;
```

## Validación

La migración supera la validación cuando los recuentos son 3 clientes, 3 productos y 5 ventas, la consulta con EXCEPT no devuelve filas, es decir, cada fila original puede reconstruirse a partir de las tablas nuevas, y un único UPDATE renombra el hervidor en todas las ventas. La reversión supera la validación cuando legacy_sales vuelve a tener sus 5 filas y consultar shop_sales falla con no such table en SQLite o does not exist en PostgreSQL.

## Solución de referencia

Intenta las tareas antes de leer esto. Ejecuta las migraciones en orden:

```sql
-- 001_create_tables.sql
CREATE TABLE shop_customers (customer_id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL);
CREATE TABLE shop_products (product_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, name TEXT NOT NULL);
CREATE TABLE shop_sales (sale_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES shop_customers (customer_id), product_id INTEGER NOT NULL REFERENCES shop_products (product_id), quantity INTEGER NOT NULL CHECK (quantity > 0), unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0));
```

```sql
-- 002_backfill.sql
INSERT INTO shop_customers (customer_id, email, name) SELECT ROW_NUMBER() OVER (ORDER BY customer_email), customer_email, customer_name FROM (SELECT DISTINCT customer_email, customer_name FROM legacy_sales) AS d;
INSERT INTO shop_products (product_id, sku, name) SELECT ROW_NUMBER() OVER (ORDER BY sku), sku, product_name FROM (SELECT DISTINCT sku, product_name FROM legacy_sales) AS d;
INSERT INTO shop_sales (sale_id, customer_id, product_id, quantity, unit_price_cents) SELECT s.sale_id, c.customer_id, p.product_id, s.quantity, s.unit_price_cents FROM legacy_sales AS s JOIN shop_customers AS c ON c.email = s.customer_email JOIN shop_products AS p ON p.sku = s.sku;
```

```sql
-- 003_archive_legacy.sql
ALTER TABLE legacy_sales RENAME TO legacy_sales_archive;
```

```sql
-- rollback.sql
ALTER TABLE legacy_sales_archive RENAME TO legacy_sales;
DROP TABLE shop_sales;
DROP TABLE shop_products;
DROP TABLE shop_customers;
```

## Rúbrica

- Migración sin pérdidas, 35%: los recuentos coinciden y la comprobación con EXCEPT está vacía.
- Orden y seguridad, 25%: las comprobaciones previas van primero, las migraciones están numeradas y la tabla antigua se archiva en lugar de borrarse.
- Reversión, 25%: la reversión restaura exactamente el estado inicial.
- Diseño, 15%: las tablas nuevas tienen claves, claves foráneas y checks.

## Seguridad

Trabaja solo en tu base de práctica desechable. El script inicial elimina primero todas las tablas del proyecto. Nunca pruebes una migración con datos que no puedes restaurar.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Análisis con window functions](../window-analytics/README.es.md) · [Siguiente: Optimización del rendimiento de consultas](../query-performance-tuning/README.es.md)
