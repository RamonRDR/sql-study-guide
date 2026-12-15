# Base de catálogo de inventario

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear un esquema de inventario con restricciones, cargar datos ficticios y responder preguntas básicas

## Prerrequisitos

[Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md) · [Construir informes de resumen](../../modules/m03/summary-reports/README.es.md).

## Escenario

Una pequeña ferretería guarda su catálogo en una hoja de cálculo y no deja de encontrar erratas, precios negativos y códigos duplicados. Diseñarás dos tablas cuyas restricciones hacen imposibles esos errores, cargarás los datos ficticios de la tienda y responderás con SQL a las primeras preguntas del dueño.

## Tareas

1. Crea catalog_brands, con una clave y un nombre único y obligatorio.
2. Crea catalog_items, con una clave, un SKU único de exactamente siete caracteres, un nombre obligatorio, una marca obligatoria que debe existir, un precio en céntimos que no puede ser negativo y un stock con valor por defecto 0 que no puede ser negativo.
3. Carga cuatro marcas, Acorn Tools, Lumen Office, Harbor Storage y Pine Kitchen, y los seis artículos de la solución de referencia.
4. Responde cuatro preguntas: cuántas marcas y artículos hay; cuántos artículos tiene cada marca, incluidas las marcas sin artículos; qué artículos tienen menos de 5 unidades en stock; y el valor total del stock en céntimos.
5. Demuestra que las restricciones funcionan: prueba un precio negativo, un SKU duplicado, una marca inexistente y un SKU corto.

## Resultados esperados

Ejecuta las preguntas:

```sql
SELECT (SELECT COUNT(*) FROM catalog_brands) AS brands, (SELECT COUNT(*) FROM catalog_items) AS items;
SELECT b.name, COUNT(i.item_id) AS items FROM catalog_brands AS b LEFT JOIN catalog_items AS i ON i.brand_id = b.brand_id GROUP BY b.brand_id, b.name ORDER BY b.name;
SELECT sku, stock FROM catalog_items WHERE stock < 5 ORDER BY stock, sku;
SELECT SUM(price_cents * stock) AS stock_value_cents FROM catalog_items;
```

```text
4 | 6

Acorn Tools | 2
Harbor Storage | 2
Lumen Office | 2
Pine Kitchen | 0

LUM-002 | 0
HAR-002 | 2
ACR-002 | 3

72550
```

Cada una de estas sentencias debe fallar sin cambiar los datos:

```sql
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'ACR-003', 'Tape', 1, -100);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'ACR-001', 'Tape', 1, 300);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'PIN-001', 'Tea towel', 9, 450);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'PIN-1', 'Tea towel', 4, 450);
```

En SQLite, las claves foráneas solo se comprueban después de esta sentencia en la misma conexión:

```sql
-- SQLite
PRAGMA foreign_keys = ON;
```

## Validación

Tus tablas superan la validación cuando las cuatro preguntas devuelven exactamente los resultados de arriba y las cuatro sentencias de protección fallan con un error de CHECK, UNIQUE, CHECK y clave foránea respectivamente. SQLite informa CHECK constraint failed, UNIQUE constraint failed: catalog_items.sku y FOREIGN KEY constraint failed; PostgreSQL informa violates check constraint, duplicate key value violates unique constraint y violates foreign key constraint.

## Solución de referencia

Intenta las tareas antes de leer esto. El script elimina primero las tablas del proyecto, así que puede ejecutarse de nuevo:

```sql
DROP TABLE IF EXISTS catalog_items;
DROP TABLE IF EXISTS catalog_brands;
CREATE TABLE catalog_brands (brand_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE catalog_items (item_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE CHECK (length(sku) = 7), name TEXT NOT NULL, brand_id INTEGER NOT NULL REFERENCES catalog_brands (brand_id), price_cents INTEGER NOT NULL CHECK (price_cents >= 0), stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0));
INSERT INTO catalog_brands (brand_id, name) VALUES (1, 'Acorn Tools'), (2, 'Lumen Office'), (3, 'Harbor Storage'), (4, 'Pine Kitchen');
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents, stock) VALUES (1, 'ACR-001', 'Claw hammer', 1, 1890, 12), (2, 'ACR-002', 'Hex key set', 1, 990, 3), (3, 'LUM-001', 'Desk organizer', 2, 1490, 8), (4, 'LUM-002', 'Stapler', 2, 690, 0), (5, 'HAR-001', 'Storage box 10 L', 3, 1290, 20), (6, 'HAR-002', 'Drawer unit', 3, 4590, 2);
```

## Rúbrica

- Corrección, 40%: las cuatro respuestas coinciden exactamente, incluida Pine Kitchen con 0 artículos.
- Integridad, 30%: cada sentencia de protección falla por una restricción, no por una errata.
- Diseño, 20%: se usan claves, NOT NULL, UNIQUE, CHECK y DEFAULT donde las reglas lo piden, y el dinero se guarda en céntimos enteros.
- Repetibilidad, 10%: el script puede ejecutarse dos veces sin errores.

## Seguridad

Trabaja solo en tu base de práctica desechable. El proyecto crea solo las tablas catalog_brands y catalog_items y las elimina primero; las marcas y los artículos son ficticios.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Informes de ventas e inventario](../sales-stock-reports/README.es.md)
