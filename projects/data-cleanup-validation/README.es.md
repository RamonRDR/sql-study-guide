# Limpieza y validación de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar duplicados, valores faltantes y filas huérfanas y corregirlos con restricciones

## Prerrequisitos

[Semi-joins y anti-joins](../../modules/m04/semi-anti-joins/README.es.md) · [UPDATE](../../modules/m07/update/README.es.md).

## Escenario

Un socio envió una exportación de clientes y pedidos llena de problemas: el mismo email escrito con espacios y mayúsculas distintos, un cliente sin email y un pedido de un cliente que no existe. Medirás los problemas, los corregirás en un área de staging, registrarás lo que se rechazó y cargarás tablas limpias cuyas restricciones impiden que los problemas vuelvan.

## Tareas

1. Ejecuta el script inicial, que crea y carga import_customers e import_orders.
2. Encuentra emails duplicados tras quitar espacios y pasar a minúsculas, clientes sin email y pedidos cuyo cliente no existe.
3. Normaliza los emails, haz que cada pedido apunte a la primera copia de su cliente y borra las demás copias.
4. Registra en import_rejects los clientes sin email y los pedidos sin cliente, y luego elimínalos del staging.
5. Crea clean_customers y clean_orders con restricciones que rechacen emails ausentes, duplicados o sin normalizar y pedidos sin cliente, y cárgalas desde el staging.

## Resultados esperados

Script inicial:

```sql
DROP TABLE IF EXISTS clean_orders;
DROP TABLE IF EXISTS clean_customers;
DROP TABLE IF EXISTS import_rejects;
DROP TABLE IF EXISTS import_orders;
DROP TABLE IF EXISTS import_customers;
CREATE TABLE import_customers (raw_id INTEGER PRIMARY KEY, name TEXT, email TEXT);
CREATE TABLE import_orders (raw_order_id INTEGER PRIMARY KEY, raw_customer_id INTEGER, total_cents INTEGER);
INSERT INTO import_customers (raw_id, name, email) VALUES (1, 'Iris Sample', ' iris@example.com'), (2, 'Iris Sample', 'IRIS@example.com'), (3, 'Jonas Demo', 'jonas@example.com'), (4, 'Kai Test', NULL), (5, 'Lia Mock', 'lia@example.com '), (6, 'Lia Mock', 'lia@example.com');
INSERT INTO import_orders (raw_order_id, raw_customer_id, total_cents) VALUES (1, 1, 1500), (2, 3, 2300), (3, 9, 700), (4, 5, 1200), (5, 2, 800);
```

Lo que encuentran las comprobaciones de la tarea 2:

```sql
SELECT lower(trim(email)) AS normalized_email, COUNT(*) AS copies FROM import_customers WHERE email IS NOT NULL GROUP BY lower(trim(email)) HAVING COUNT(*) > 1 ORDER BY normalized_email;
SELECT raw_id, name FROM import_customers WHERE email IS NULL OR trim(email) = '' ORDER BY raw_id;
SELECT o.raw_order_id, o.raw_customer_id FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id) ORDER BY o.raw_order_id;
```

```text
iris@example.com | 2
lia@example.com | 2

4 | Kai Test

3 | 9
```

Después de la limpieza:

```sql
SELECT customer_id, name, email FROM clean_customers ORDER BY customer_id;
SELECT order_id, customer_id, total_cents FROM clean_orders ORDER BY order_id;
SELECT source, raw_id, reason FROM import_rejects ORDER BY source, raw_id;
INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', 'Mo@example.com');
INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', '');
```

```text
1 | Iris Sample | iris@example.com
3 | Jonas Demo | jonas@example.com
5 | Lia Mock | lia@example.com

1 | 1 | 1500
2 | 3 | 2300
4 | 5 | 1200
5 | 1 | 800

customer | 4 | missing email
order | 3 | unknown customer
```

## Validación

La limpieza supera la validación cuando las tablas limpias contienen exactamente las filas de arriba, la tabla de rechazos explica cada fila que quedó fuera y las dos últimas sentencias fallan: Mo@example.com no está en minúsculas, y un email vacío cuenta como ausente. Ningún pedido puede perderse en silencio: el pedido 5 pertenecía a la segunda copia de Iris y ahora apunta al cliente 1.

## Solución de referencia

Intenta las tareas antes de leer esto. Ejecútala después del script inicial:

```sql
CREATE TABLE import_rejects (source TEXT NOT NULL, raw_id INTEGER NOT NULL, reason TEXT NOT NULL);
UPDATE import_customers SET email = lower(trim(email)) WHERE email IS NOT NULL;
UPDATE import_orders SET raw_customer_id = (SELECT MIN(k.raw_id) FROM import_customers AS c JOIN import_customers AS k ON k.email = c.email WHERE c.raw_id = import_orders.raw_customer_id) WHERE raw_customer_id IN (SELECT raw_id FROM import_customers WHERE email IS NOT NULL);
DELETE FROM import_customers WHERE raw_id > (SELECT MIN(k.raw_id) FROM import_customers AS k WHERE k.email = import_customers.email);
INSERT INTO import_rejects (source, raw_id, reason) SELECT 'customer', raw_id, 'missing email' FROM import_customers WHERE email IS NULL OR email = '';
INSERT INTO import_rejects (source, raw_id, reason) SELECT 'order', o.raw_order_id, 'unknown customer' FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id);
DELETE FROM import_orders WHERE raw_order_id IN (SELECT raw_id FROM import_rejects WHERE source = 'order');
DELETE FROM import_customers WHERE raw_id IN (SELECT raw_id FROM import_rejects WHERE source = 'customer');
CREATE TABLE clean_customers (customer_id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE CHECK (email <> '' AND email = lower(trim(email))));
CREATE TABLE clean_orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES clean_customers (customer_id), total_cents INTEGER NOT NULL CHECK (total_cents >= 0));
INSERT INTO clean_customers (customer_id, name, email) SELECT raw_id, name, email FROM import_customers;
INSERT INTO clean_orders (order_id, customer_id, total_cents) SELECT raw_order_id, raw_customer_id, total_cents FROM import_orders;
```

## Rúbrica

- Detección, 25%: las tres comprobaciones encuentran todos los problemas y nada más.
- Corrección, 35%: las tablas limpias coinciden exactamente, y el pedido 5 se reasigna en lugar de borrarse.
- Trazabilidad, 20%: cada fila rechazada se registra con un motivo.
- Prevención, 20%: las restricciones de las tablas limpias rechazan los mismos problemas en cargas futuras.

## Seguridad

Trabaja solo en tu base de práctica desechable. El proyecto usa solo sus propias tablas de staging y limpias, eliminadas primero, con personas ficticias y dominios de ejemplo reservados.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Informes de ventas e inventario](../sales-stock-reports/README.es.md) · [Siguiente: Procesamiento de pedidos con transacciones](../order-processing-transactions/README.es.md)
