# De los requisitos a las entidades

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar entidades, atributos y relaciones a partir de requisitos

## Prerrequisitos

[Declarar claves primarias y foráneas](../../m06/key-constraints/README.es.md).

## Conceptos

El modelado de datos empieza por requisitos escritos en lenguaje común. Los sustantivos que el negocio sigue a lo largo del tiempo, como cliente, pedido o proveedor, se convierten en entidades candidatas, y cada entidad se convierte en una tabla. Los hechos sobre una entidad, como el correo de un cliente, se convierten en atributos, y cada atributo en una columna. Los verbos que conectan entidades, como un cliente hace pedidos, se convierten en relaciones, implementadas con claves foráneas.

Para cada relación, haz dos preguntas en ambos sentidos: cuántos, y si es obligatoria. Cada pedido pertenece exactamente a un cliente; un cliente puede hacer muchos pedidos, o ninguno. Comprueba esas respuestas con quien es dueño del requisito y con los datos existentes, porque los datos suelen revelar reglas que nadie escribió.

Esta lección modela un requisito nuevo: compras. El negocio compra productos a proveedores; cada pedido de compra tiene un proveedor, una fecha, un estado y una o más líneas, y cada línea nombra un producto y una cantidad positiva. El modelo se construye en tablas temporales, así que el dataset no cambia. En un esquema permanente, supplier_id y product_id referenciarían las tablas del dataset; las tablas temporales de SQLite solo pueden referenciar otras tablas temporales, así que esas dos claves no se declaran aquí.

## Ejemplos

Comprueba dos suposiciones sobre el modelo existente contra los datos:

```sql
SELECT COUNT(*) AS orders_without_customer FROM orders WHERE customer_id IS NULL;
SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id HAVING COUNT(*) > 1 ORDER BY customer_id;
```

El requisito de compras como entidades y relaciones:

```text
suppliers       (1) ---- (0..*) purchase_orders
purchase_orders (1) ---- (1..*) purchase_lines (0..*) ---- (1) products
```

El modelo como tablas, con un pedido de compra y dos líneas:

```sql
DROP TABLE IF EXISTS purchase_lines;
DROP TABLE IF EXISTS purchase_orders;
CREATE TEMP TABLE purchase_orders (purchase_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, ordered_on DATE NOT NULL, status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'received')));
CREATE TEMP TABLE purchase_lines (purchase_id INTEGER NOT NULL REFERENCES purchase_orders (purchase_id), line_no INTEGER NOT NULL, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL CHECK (quantity > 0), PRIMARY KEY (purchase_id, line_no));
INSERT INTO purchase_orders (purchase_id, supplier_id, ordered_on) VALUES (1, 2, '2026-02-03');
INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (1, 1, 1, 30), (1, 2, 12, 50);
SELECT po.purchase_id, po.status, pl.line_no, pl.product_id, pl.quantity FROM purchase_orders AS po JOIN purchase_lines AS pl ON pl.purchase_id = po.purchase_id ORDER BY pl.line_no;
```

Una línea para un pedido de compra que no existe:

```sql
INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (2, 1, 5, 10);
```

## Resultados esperados

Ningún pedido carece de cliente, y los clientes 1 y 2 tienen dos pedidos cada uno, así que un cliente puede tener muchos pedidos. El modelo de compras devuelve la compra 1, con estado open procedente del default, y líneas del producto 1 (30 unidades) y del producto 12 (50 unidades). La línea huérfana falla con FOREIGN KEY constraint failed o violates foreign key constraint.

## Errores comunes

Convertir cada sustantivo en una tabla, incluidos valores como un estado, que caben en una columna con CHECK. Guardar una relación como texto en lugar de una clave. Saltarse la pregunta de si una relación es obligatoria. Confiar en los requisitos sin comprobar datos reales.

## Seguridad

Modela en tablas temporales o en una base de datos desechable. Las consultas sobre el dataset solo lo leen.

## Actividad guiada

Amplía el modelo de compras con recepciones: una línea de compra puede recibirse en varias entregas, cada una con fecha y cantidad. Escribe las frases del requisito, enumera entidades, atributos y relaciones y crea la tabla temporal.

## Resumen

Los requisitos aportan entidades, atributos y relaciones; pregunta cuántos y si cada relación es obligatoria, y comprueba las respuestas con datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Diagramas ER y cardinalidad](../er-diagrams/README.es.md)
