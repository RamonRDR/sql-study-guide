# Claves foráneas y relaciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar cómo las claves foráneas modelan relaciones uno a muchos e integridad referencial

## Prerrequisitos

[Claves primarias](../primary-keys/README.es.md).

## Conceptos

Una clave foránea es una columna cuyos valores deben coincidir con una clave primaria o única de otra tabla, llamada padre. products.category_id referencia categories.category_id: cada producto apunta a una categoría, y una categoría puede ser referenciada por muchos productos. Es una relación uno a muchos.

La integridad referencial significa que ninguna fila hija apunta a un padre inexistente. El SGBD lo comprueba en inserciones, actualizaciones y al eliminar el padre. PostgreSQL siempre aplica las claves foráneas; SQLite solo las aplica después de PRAGMA foreign_keys = ON en la conexión.

## Ejemplos

Encuentra los hijos de la categoría 4 y después la fila padre a la que apuntan:

```sql
SELECT sku, category_id FROM products WHERE category_id = 4 ORDER BY sku;
SELECT name FROM categories WHERE category_id = 4;
```

Después intenta insertar un producto que referencia una categoría inexistente:

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'BAD-001', 'Orphan product', 99, 1, 100);
```

## Resultados esperados

La primera consulta devuelve STO-001, STO-002 y STO-003, todos con categoría 4; la segunda devuelve Storage. La inserción falla: SQLite informa FOREIGN KEY constraint failed cuando las claves foráneas están activas, y PostgreSQL informa una violación de la restricción de clave foránea.

## Errores comunes

Olvidar PRAGMA foreign_keys = ON en SQLite, de modo que la fila huérfana se acepta en silencio. Eliminar una fila padre que todavía tiene hijos. Declarar la clave foránea en el lado equivocado: pertenece al lado muchos.

## Seguridad

Si la inserción huérfana funciona porque las claves foráneas estaban desactivadas, recarga el dataset con el pragma activado. Nunca desactives las comprobaciones de restricciones para que los datos encajen.

## Actividad guiada

Lista todas las claves foráneas del schema del dataset y dibuja las relaciones entre las ocho tablas, marcando el lado uno y el lado muchos de cada una.

## Resumen

Las claves foráneas modelan relaciones uno a muchos y mantienen válida cada referencia; actívalas explícitamente en SQLite.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Claves primarias](../primary-keys/README.es.md) · [Siguiente: Tipos de datos esenciales](../data-types/README.es.md)
