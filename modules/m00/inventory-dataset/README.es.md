# El dataset de práctica de inventario

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cargar el dataset ficticio de inventario y describir sus tablas

## Prerrequisitos

[Clientes y herramientas SQL](../sql-clients/README.es.md).

## Conceptos

Toda la guía usa un único dataset ficticio de inventario: categorías, proveedores, almacenes, productos, clientes, pedidos, ítems de pedido y movimientos de stock. Todos los nombres son inventados y los correos usan el dominio reservado example.com.

El dataset tiene dos archivos: [schema.sql](../../../dataset/inventory/schema.sql) crea las tablas y sus reglas, y [seed.sql](../../../dataset/inventory/seed.sql) inserta las filas. El schema empieza eliminando las tablas del dataset, así que cargar ambos archivos de nuevo recrea una copia limpia. Los dos archivos funcionan en SQLite y en PostgreSQL. SQLite solo aplica las claves foráneas después de PRAGMA foreign_keys = ON en cada conexión.

## Ejemplos

Desde la carpeta del repositorio, carga el dataset en un archivo de práctica con sqlite3:

```text
sqlite3 inventory-practice.db
PRAGMA foreign_keys = ON;
.read dataset/inventory/schema.sql
.read dataset/inventory/seed.sql
```

O en la base de práctica de PostgreSQL:

```sh
psql -d sql_guide_practice -f dataset/inventory/schema.sql
psql -d sql_guide_practice -f dataset/inventory/seed.sql
```

Después cuenta las filas de todas las tablas:

```sql
SELECT table_name, row_count FROM (
  SELECT 'categories' AS table_name, COUNT(*) AS row_count FROM categories
  UNION ALL SELECT 'suppliers', COUNT(*) FROM suppliers
  UNION ALL SELECT 'warehouses', COUNT(*) FROM warehouses
  UNION ALL SELECT 'products', COUNT(*) FROM products
  UNION ALL SELECT 'customers', COUNT(*) FROM customers
  UNION ALL SELECT 'orders', COUNT(*) FROM orders
  UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
  UNION ALL SELECT 'stock_movements', COUNT(*) FROM stock_movements
) AS counts ORDER BY table_name;
```

## Resultados esperados

Ocho filas en orden alfabético: categories 4, customers 5, order_items 12, orders 6, products 12, stock_movements 20, suppliers 3, warehouses 2. Cargar los archivos una segunda vez da los mismos conteos.

## Errores comunes

Ejecutar `.read` desde otra carpeta, de modo que no se encuentra la ruta relativa. Cargar seed.sql antes que schema.sql. En PostgreSQL, conectarse a la base equivocada y crear las tablas allí.

## Seguridad

Carga el dataset solo en inventory-practice.db, :memory: o sql_guide_practice. El schema elimina tablas con estos nombres, así que nunca lo ejecutes en una base que guarde algo que quieras conservar.

## Actividad guiada

Carga el dataset, ejecuta la consulta de conteo y compara tus números con los resultados esperados. Después usa `.schema` o `\d` para describir tres tablas y escribe una frase sobre lo que guarda cada una.

## Resumen

Un único dataset ficticio y recreable sostiene todas las lecciones; schema.sql lo define y seed.sql lo llena, en ambos motores.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Clientes y herramientas SQL](../sql-clients/README.es.md) · [Siguiente: Tus primeras consultas](../first-queries/README.es.md)
