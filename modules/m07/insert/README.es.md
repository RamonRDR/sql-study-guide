# INSERT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Insertar una o varias filas con lista explícita de columnas

## Prerrequisitos

[NOT NULL y DEFAULT](../../m06/not-null-default/README.es.md) y [Declarar claves primarias y foráneas](../../m06/key-constraints/README.es.md).

## Conceptos

INSERT añade filas. Nombra siempre las columnas de destino: INSERT INTO tabla (columnas) VALUES (valores). La lista documenta la intención, sigue funcionando cuando se añaden columnas y deja que las columnas omitidas reciban sus defaults. Sin ella, los valores se asocian a las columnas por posición, lo que se rompe, en silencio o con un error, cuando la tabla cambia. Un solo VALUES puede contener varias filas separadas por comas, e INSERT ... SELECT inserta las filas que devuelve una consulta.

Todo insert debe cumplir las restricciones de la tabla: NOT NULL, UNIQUE, CHECK y claves foráneas. Una fila que viola alguna se rechaza, y la sentencia no cambia nada.

A partir de este módulo, los ejemplos cambian las tablas del dataset. Cada uno se ejecuta dentro de BEGIN y ROLLBACK, para que veas el cambio y luego lo deshagas; las próximas lecciones explican las transacciones en detalle. Las sentencias que deben fallar se ejecutan solas, porque un fallo no cambia nada.

## Ejemplos

Una fila y después dos filas en una sola sentencia, dentro de una transacción que se deshace:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SELECT category_id, name FROM categories WHERE category_id = 5;
INSERT INTO customers (customer_id, name, email) VALUES (6, 'Felipe Trial', 'felipe@example.com'), (7, 'Gina Draft', 'gina@example.com');
SELECT COUNT(*) AS customers FROM customers;
ROLLBACK;
```

Un producto cuyo proveedor viene de una consulta:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) SELECT 13, 'LGT-001', 'Desk lamp', 5, supplier_id, 2590 FROM suppliers WHERE name = 'Atlas Parts Co.';
SELECT sku, supplier_id, active FROM products WHERE product_id = 13;
ROLLBACK;
```

Sin lista de columnas, un nombre de categoría duplicado y una categoría inexistente:

```sql
INSERT INTO categories VALUES ('Lighting');
INSERT INTO categories (category_id, name) VALUES (5, 'Cables');
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
```

## Resultados esperados

Dentro de la transacción, la categoría 5 es Lighting y el conteo de clientes es 7. El producto insertado devuelve LGT-001, proveedor 1 y active 1, que vino del default de la columna. Después del ROLLBACK el dataset queda sin cambios. Sin lista de columnas, SQLite informa table categories has 2 columns but 1 values were supplied, y PostgreSQL intenta poner Lighting en category_id: invalid input syntax for type integer: "Lighting". El nombre duplicado falla con UNIQUE constraint failed: categories.name o duplicate key value violates unique constraint. El producto de la categoría 5 inexistente falla con FOREIGN KEY constraint failed o violates foreign key constraint.

## Errores comunes

Omitir la lista de columnas. Enumerar columnas y valores en órdenes distintos. Insertar hijas antes que sus padres. Elegir claves a mano que chocan con filas existentes.

## Seguridad

Ejecuta estos ejemplos en una base de datos desechable y mantenlos dentro de BEGIN y ROLLBACK mientras practicas. En SQLite, activa antes PRAGMA foreign_keys = ON, o el ejemplo de la categoría inexistente se aceptará.

## Actividad guiada

Dentro de una transacción, añade un almacén WH-E llamado East Hub y una entrada de 10 unidades de STO-002 en él. Comprueba las dos filas, deshaz y confirma que desaparecieron.

## Resumen

INSERT con una lista explícita de columnas añade una o varias filas, o el resultado de una consulta; las restricciones rechazan las filas inválidas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: UPDATE](../update/README.es.md)
