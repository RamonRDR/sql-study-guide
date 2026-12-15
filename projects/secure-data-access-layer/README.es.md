# Capa segura de acceso a datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir una capa de acceso a datos parametrizada con roles de menor privilegio

## Prerrequisitos

[Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md) · [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md).

## Escenario

Una aplicación necesita buscar clientes, listar productos y registrar ventas sin exponerse nunca a la inyección SQL ni tener más privilegios de los necesarios. Escribirás un pequeño módulo de acceso a datos en Python solo con la biblioteca estándar, lo probarás contra intentos de inyección y diseñarás roles de PostgreSQL que den a las partes de informes y de escritura de la aplicación solo lo que necesitan.

## Tareas

1. Escribe inventory_access.py con una conexión de solo lectura, una conexión de escritura con las claves foráneas activadas, una búsqueda de clientes con marcador, un listado de productos cuya columna de ordenación sale de una lista permitida y un registrador de ventas que valida la entrada y usa una transacción.
2. Escribe access_demo.py para ejercitar el módulo con entrada normal, un payload de inyección, claves de ordenación no admitidas, una escritura por la conexión de solo lectura y una venta con un almacén inexistente.
3. En PostgreSQL, crea inventory_app_reader e inventory_app_writer, concede a cada uno solo lo que necesita y pruébalos con SET ROLE dentro de una transacción que se deshace.

## Resultados esperados

Ejecuta la demo desde la carpeta que contiene inventory-practice.db y los dos archivos:

```sh
python3 access_demo.py
```

```text
(1, 'Ana Example')
None
[('OFF-001', 450), ('OFF-002', 790), ('OFF-003', 2490)]
rejected: unsupported sort key: 'name'
rejected: unsupported sort key: 'sku; DROP TABLE products'
reader refused: attempt to write a readonly database
writer refused: FOREIGN KEY constraint failed
46
```

Los roles de PostgreSQL, probados en psql, que por defecto continúa tras los errores:

```sql
-- PostgreSQL
BEGIN;
CREATE ROLE inventory_app_reader NOLOGIN;
CREATE ROLE inventory_app_writer NOLOGIN;
GRANT SELECT ON products, categories TO inventory_app_reader;
GRANT SELECT (customer_id, name, email) ON customers TO inventory_app_reader;
GRANT inventory_app_reader TO inventory_app_writer;
GRANT INSERT ON stock_movements TO inventory_app_writer;
GRANT inventory_app_writer TO CURRENT_USER;
SET ROLE inventory_app_reader;
SELECT customer_id, name FROM customers WHERE email = 'ana@example.com';
SAVEPOINT reader_checks;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-02', -2, 'sale');
ROLLBACK TO SAVEPOINT reader_checks;
SELECT * FROM orders;
ROLLBACK TO SAVEPOINT reader_checks;
RESET ROLE;
SET ROLE inventory_app_writer;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-02', -2, 'sale');
SELECT COUNT(*) AS products FROM products;
SAVEPOINT writer_checks;
DELETE FROM stock_movements WHERE movement_id = 21;
ROLLBACK TO SAVEPOINT writer_checks;
RESET ROLE;
ROLLBACK;
```

## Validación

El módulo supera la validación cuando la demo imprime exactamente la salida de arriba: el payload no encuentra ningún cliente, las claves de ordenación no admitidas se rechazan antes de construir SQL, la conexión de solo lectura se niega a escribir, la venta con el almacén 9 se deshace y el stock del producto 1 termina en 46 tras la venta válida de 2 unidades. Los roles la superan cuando el lector encuentra a Ana pero no puede insertar movimientos ni leer pedidos, el escritor inserta un movimiento y cuenta 12 productos a través del rol lector pero no puede borrar, y el ROLLBACK final elimina ambos roles.

## Solución de referencia

Intenta las tareas antes de leer esto. inventory_access.py:

```python
import sqlite3

SORT_COLUMNS = {"sku": "sku", "price": "unit_price_cents"}
INSERT_SALE = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, 'sale')"
)


def connect_reader(path):
    return sqlite3.connect("file:" + path + "?mode=ro", uri=True)


def connect_writer(path):
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def find_customer(connection, email):
    return connection.execute(
        "SELECT customer_id, name FROM customers WHERE email = ?", (email,)
    ).fetchone()


def list_products(connection, category_id, sort_key="sku"):
    if sort_key not in SORT_COLUMNS:
        raise ValueError("unsupported sort key: " + repr(sort_key))
    query = (
        "SELECT sku, unit_price_cents FROM products WHERE category_id = ? AND active = 1 ORDER BY "
        + SORT_COLUMNS[sort_key]
    )
    return connection.execute(query, (category_id,)).fetchall()


def record_sale(connection, movement_id, product_id, warehouse_id, moved_on, quantity):
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    with connection:
        connection.execute(INSERT_SALE, (movement_id, product_id, warehouse_id, moved_on, -quantity))
```

access_demo.py:

```python
import sqlite3

import inventory_access as access

reader = access.connect_reader("inventory-practice.db")
print(access.find_customer(reader, "ana@example.com"))
print(access.find_customer(reader, "' OR '1' = '1"))
print(access.list_products(reader, 3, "price"))
for bad_key in ("name", "sku; DROP TABLE products"):
    try:
        access.list_products(reader, 3, bad_key)
    except ValueError as error:
        print("rejected:", error)
try:
    access.record_sale(reader, 21, 1, 1, "2026-02-02", 1)
except sqlite3.OperationalError as error:
    print("reader refused:", error)
reader.close()

writer = access.connect_writer("inventory-practice.db")
access.record_sale(writer, 21, 1, 1, "2026-02-02", 2)
try:
    access.record_sale(writer, 22, 1, 9, "2026-02-02", 1)
except sqlite3.IntegrityError as error:
    print("writer refused:", error)
print(writer.execute("SELECT SUM(quantity) FROM stock_movements WHERE product_id = 1").fetchone()[0])
writer.close()
```

## Rúbrica

- Protección frente a inyección, 35%: todo valor es un parámetro y todo identificador sale de una lista permitida.
- Menor privilegio, 30%: el lector no escribe, el escritor no borra y las concesiones se hacen a roles, no a personas.
- Transacciones y errores, 20%: las escrituras fallidas no dejan rastro y generan errores claros.
- Pruebas, 15%: la demo cubre entrada normal, ataques y rechazos.

## Seguridad

Trabaja solo en tu base de práctica desechable. La demo registra una venta en inventory-practice.db, así que vuelve a cargar el dataset después; los roles solo existen dentro de una transacción deshecha. Nunca debilites los privilegios de un servidor compartido.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Optimización del rendimiento de consultas](../query-performance-tuning/README.es.md)
