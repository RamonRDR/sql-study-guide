# Diagramas ER y cardinalidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dibujar diagramas ER con cardinalidad y opcionalidad

## Prerrequisitos

[De los requisitos a las entidades](../requirements-to-entities/README.es.md).

## Conceptos

Un diagrama entidad-relación (ER) dibuja las entidades como cajas y las relaciones como líneas. Cada extremo de una línea indica la cardinalidad, cuántas filas pueden estar relacionadas, y la opcionalidad, si al menos una es obligatoria. Esta guía escribe ambas como un intervalo: (1) significa exactamente uno, (0..1) como máximo uno, (0..*) cualquier cantidad incluida ninguna y (1..*) al menos uno. La pata de gallo y otras notaciones muestran los mismos hechos con símbolos.

El diagrama es un modelo de reglas, y el esquema solo aplica algunas. Una clave foránea NOT NULL aplica el lado (1): cada pedido tiene exactamente un cliente. Nada en el esquema obliga a un pedido a tener al menos un artículo; ese (1..*) es una regla de negocio que la aplicación debe mantener. Una relación uno a uno se aplica haciendo que la clave foránea sea también la clave primaria, o UNIQUE, en la tabla dependiente. Las consultas pueden comprobar lo que el diagrama afirma sobre los datos actuales.

## Ejemplos

El dataset como diagrama ER:

```text
categories (1) ---- (0..*) products (0..*) ---- (1) suppliers
customers  (1) ---- (0..*) orders
orders     (1) ---- (1..*) order_items (0..*) ---- (1) products
products   (1) ---- (0..*) stock_movements (0..*) ---- (1) warehouses
```

Clientes sin pedidos y el menor y el mayor número de productos por categoría:

```sql
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id);
SELECT MIN(products) AS fewest, MAX(products) AS most FROM (SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id) AS per_category;
```

Una relación uno a uno aplicada por la clave primaria y una segunda fila para la misma cuenta:

```sql
DROP TABLE IF EXISTS account_settings;
DROP TABLE IF EXISTS accounts;
CREATE TEMP TABLE accounts (account_id INTEGER PRIMARY KEY, login TEXT NOT NULL UNIQUE);
CREATE TEMP TABLE account_settings (account_id INTEGER PRIMARY KEY REFERENCES accounts (account_id), language TEXT NOT NULL);
INSERT INTO accounts (account_id, login) VALUES (1, 'ana'), (2, 'bruno');
INSERT INTO account_settings (account_id, language) VALUES (1, 'pt-BR');
SELECT a.login, s.language FROM accounts AS a LEFT JOIN account_settings AS s ON s.account_id = a.account_id ORDER BY a.account_id;
INSERT INTO account_settings (account_id, language) VALUES (1, 'es');
```

## Resultados esperados

Elena Mock no tiene pedidos, lo que confirma el extremo (0..*) en orders. Toda categoría tiene exactamente 3 productos, pero el esquema permitiría 0. La cuenta ana tiene configuración pt-BR y bruno no tiene ninguna, así que el lado dependiente es (0..1). Una segunda fila de configuración para la cuenta 1 falla con UNIQUE constraint failed: account_settings.account_id o duplicate key value violates unique constraint.

## Errores comunes

Dibujar solo el camino feliz y olvidar la opcionalidad. Confundir una regla del diagrama con una restricción que aplica el esquema. Modelar uno a uno con una clave foránea común y sin UNIQUE. Dejar sin indicar la cardinalidad en uno de los extremos.

## Seguridad

Estas consultas solo leen el dataset; el ejemplo uno a uno usa tablas temporales.

## Actividad guiada

Dibuja el diagrama ER del modelo de compras, con cardinalidad y opcionalidad en ambos extremos de cada línea. Marca qué extremos aplica el esquema y cuáles solo puede mantener la aplicación.

## Resumen

Los diagramas ER muestran entidades, relaciones, cardinalidad y opcionalidad; solo una parte del diagrama la aplican las claves y las restricciones.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: De los requisitos a las entidades](../requirements-to-entities/README.es.md) · [Siguiente: Relaciones muchos a muchos](../many-to-many/README.es.md)
