# Bases de datos relacionales de un vistazo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir tablas, filas, columnas y relaciones a nivel introductorio

## Prerrequisitos

[Bases de datos y SGBD](../what-is-a-database/README.es.md).

## Conceptos

Una base de datos relacional organiza los datos en tablas. Cada tabla describe un tipo de cosa, como productos. Una fila es un elemento, como un producto; una columna es un atributo, como el precio, y todos los valores de una columna tienen el mismo tipo.

Una clave primaria identifica cada fila de forma única. Una clave foránea en una tabla apunta a la clave primaria de otra, lo que crea una relación: cada producto pertenece a una categoría, y una categoría tiene muchos productos. El SGBD puede aplicar estas reglas para que los datos inválidos se rechacen.

## Ejemplos

Un esbozo de dos tablas relacionadas del dataset de inventario que cargarás más adelante:

```text
categories                 products
category_id | name         product_id | sku     | category_id
1           | Cables       1          | CAB-001 | 1
2           | Hand Tools   4          | TOL-001 | 2
```

El valor 1 en products.category_id apunta a la fila Cables de categories.

## Resultados esperados

Puedes leer el esbozo así: el producto CAB-001 pertenece a la categoría Cables, y el producto TOL-001 pertenece a Hand Tools. En esta lección no se ejecuta nada.

## Errores comunes

Repetir el nombre de la categoría en cada producto en lugar de referenciarla por su clave, lo que abre la puerta a escrituras inconsistentes. Suponer que las filas tienen un orden natural: las tablas son conjuntos de filas, y el orden solo existe cuando la consulta lo pide.

## Seguridad

Esta lección solo lee un esbozo. Más adelante, la propia base aplica las claves para que los errores se rechacen en lugar de guardarse en silencio.

## Actividad guiada

Dibuja una tabla llamada suppliers con tres columnas a tu elección y dos filas ficticias. Marca su clave primaria y describe cómo products podría referenciar a un proveedor.

## Resumen

Las tablas tienen filas y columnas; las claves primarias identifican filas y las claves foráneas relacionan tablas entre sí.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Bases de datos y SGBD](../what-is-a-database/README.es.md) · [Siguiente: SQLite y PostgreSQL](../sqlite-and-postgresql/README.es.md)
