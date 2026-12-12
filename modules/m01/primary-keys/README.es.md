# Claves primarias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir claves primarias naturales o sustitutas y explicar unicidad e identidad

## Prerrequisitos

[Tablas, filas y columnas](../tables-rows-columns/README.es.md).

## Conceptos

Una clave primaria es una columna, o un conjunto de columnas, cuyos valores identifican cada fila de forma única y nunca son NULL. El SGBD rechaza una segunda fila con la misma clave. Una clave natural proviene del dominio, como el SKU de un producto; una clave sustituta es un número artificial sin significado de negocio, como product_id.

Las claves sustitutas se mantienen estables cuando cambian los datos de negocio y hacen cortas las referencias; las claves naturales aportan significado y evitan duplicados reales. Un diseño común usa una clave primaria sustituta más una restricción UNIQUE en la clave natural, que es lo que hace products con product_id y sku. Una clave también puede combinar columnas: order_items usa order_id y product_id juntos.

## Ejemplos

Busca un producto por su clave natural, que es única:

```sql
SELECT sku, name FROM products WHERE sku = 'OFF-003';
```

Después intenta insertar una categoría cuya clave primaria ya existe:

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicates');
```

## Resultados esperados

La búsqueda devuelve OFF-003, A4 paper ream. La inserción falla: SQLite informa UNIQUE constraint failed: categories.category_id, y PostgreSQL informa duplicate key value violates unique constraint. No se añade ninguna fila.

## Errores comunes

Elegir una clave natural que puede cambiar o repetirse, como el nombre de una persona. Confiar solo en el código de la aplicación para evitar duplicados en lugar de una restricción. Olvidar que una clave compuesta es única solo como combinación.

## Seguridad

La inserción fallida no cambia nada, pero ejecútala solo en la base de práctica. Si una inserción funciona por error, recarga el dataset para volver a un estado limpio.

## Actividad guiada

Decide la clave primaria de warehouses y justifica la elección entre warehouse_id y code. Después intenta insertar un almacén con un code existente y anota el mensaje de error de tu motor.

## Resumen

Una clave primaria identifica cada fila de forma única; combina una clave sustituta estable con claves naturales UNIQUE cuando ambas importen.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tablas, filas y columnas](../tables-rows-columns/README.es.md) · [Siguiente: Claves foráneas y relaciones](../foreign-keys/README.es.md)
