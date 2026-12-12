# Subconsultas con IN y EXISTS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre IN y EXISTS y manejar NULL con NOT IN

## Prerrequisitos

[Subconsultas escalares](../scalar-subqueries/README.es.md) y [Semi-joins y anti-joins](../../m04/semi-anti-joins/README.es.md).

## Conceptos

IN con una subconsulta conserva las filas cuyo valor aparece en la única columna de la subconsulta. EXISTS conserva las filas para las que una subconsulta correlacionada devuelve al menos una fila. Para preguntas positivas, ambas suelen dar la misma respuesta; elige la que se lea mejor y confía en que el optimizador de ambos motores planifique bien cualquiera de las dos en tablas pequeñas y medianas.

Las formas negativas son distintas. NOT IN compara el valor con cada fila de la lista, y si la lista contiene un NULL, cada comparación con él es desconocida, así que ninguna fila se califica y el resultado queda vacío. NOT EXISTS ignora NULL en la subconsulta y devuelve lo esperado. Prefiere NOT EXISTS o elimina el NULL de la lista explícitamente. Esta lección crea una tabla temporal review_list que contiene un NULL.

## Ejemplos

Productos pedidos en volumen, escritos con IN y con EXISTS:

```sql
SELECT sku FROM products WHERE product_id IN (SELECT product_id FROM order_items WHERE quantity >= 3) ORDER BY sku;
SELECT p.sku FROM products AS p WHERE EXISTS (SELECT 1 FROM order_items AS oi WHERE oi.product_id = p.product_id AND oi.quantity >= 3) ORDER BY p.sku;
```

Crea la tabla temporal:

```sql
DROP TABLE IF EXISTS review_list;
CREATE TEMP TABLE review_list (customer_id INTEGER);
INSERT INTO review_list (customer_id) VALUES (3), (NULL);
```

NOT IN contra una lista con NULL, NOT EXISTS y NOT IN con el NULL filtrado:

```sql
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list);
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM review_list AS r WHERE r.customer_id = c.customer_id) ORDER BY c.name;
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list WHERE customer_id IS NOT NULL) ORDER BY name;
```

## Resultados esperados

Las dos consultas de volumen devuelven OFF-001, OFF-002, STO-001, STO-002 y STO-003. NOT IN contra review_list no devuelve ninguna fila, en ambos motores. NOT EXISTS y el NOT IN filtrado devuelven Ana Example, Bruno Sample, Diego Test y Elena Mock: todos los clientes salvo el cliente 3.

## Errores comunes

Usar NOT IN con una subconsulta que puede devolver NULL. Escribir IN con una subconsulta que devuelve más de una columna. Suponer que un resultado vacío de NOT IN significa que todas las filas coincidieron.

## Seguridad

Estas consultas solo leen datos. La tabla temporal desaparece al cerrar la conexión; el DROP permite ejecutar la preparación de nuevo.

## Actividad guiada

Encuentra los proveedores que no tienen ningún producto en la categoría Storage, una vez con NOT IN y otra con NOT EXISTS. Después explica cuál de las dos fallaría si un producto pudiera tener supplier_id NULL.

## Resumen

IN y EXISTS responden a las mismas preguntas positivas; para las negativas prefiere NOT EXISTS, porque NOT IN no devuelve nada cuando la lista contiene NULL.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Subconsultas escalares](../scalar-subqueries/README.es.md) · [Siguiente: Subconsultas correlacionadas](../correlated-subqueries/README.es.md)
