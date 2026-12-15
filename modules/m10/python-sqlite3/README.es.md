# Módulo sqlite3 de Python (opcional)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar, consultar y gestionar transacciones con el módulo sqlite3 de Python

## Prerrequisitos

[Consultas parametrizadas](../parameterized-queries/README.es.md) · [Transacciones y ACID](../../m07/transactions/README.es.md).

## Conceptos

Python incluye el módulo sqlite3, así que un programa puede usar la base de práctica sin instalar nada. sqlite3.connect abre un archivo y devuelve una conexión; execute ejecuta una sentencia y devuelve un cursor; fetchone, fetchmany y fetchall leen filas como tuplas, y el cursor también puede usarse directamente en un bucle for. Asignar sqlite3.Row a row_factory permite leer las filas por nombre de columna. executemany ejecuta una sentencia para cada conjunto de parámetros.

Por defecto, el módulo abre una transacción de forma implícita antes de INSERT, UPDATE y DELETE, y nada se guarda hasta el commit. Usar la conexión en un bloque with confirma cuando el bloque termina con normalidad y deshace cuando una excepción sale de él, lo que da el comportamiento atómico de la lección de transacciones con muy poco código. El bloque with no cierra la conexión; llama a close cuando termines. Python 3.12 añadió el atributo autocommit para un control más fino, pero el comportamiento por defecto que se muestra aquí funciona en todas las versiones soportadas.

Las claves foráneas están desactivadas por defecto en cada nueva conexión SQLite, así que un programa que dependa de ellas debe ejecutar PRAGMA foreign_keys = ON después de conectar, igual que en el shell de línea de comandos.

## Ejemplos

Ejecuta estos programas desde la carpeta que contiene inventory-practice.db. Leer filas por nombre de columna:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
connection.row_factory = sqlite3.Row
cursor = connection.execute(
    "SELECT sku, unit_price_cents FROM products WHERE category_id = ? ORDER BY sku",
    (3,),
)
for row in cursor:
    print(row["sku"], row["unit_price_cents"])
connection.close()
```

```text
OFF-001 450
OFF-002 790
OFF-003 2490
```

Leer filas por partes:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
cursor = connection.execute("SELECT sku FROM products WHERE active = ? ORDER BY sku", (1,))
print(cursor.fetchone())
print(cursor.fetchmany(2))
print(len(cursor.fetchall()), "more")
connection.close()
```

```text
('CAB-001',)
[('CAB-002',), ('CAB-003',)]
8 more
```

Una transferencia cuyo segundo movimiento apunta a un almacén inexistente:

```python
import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 9, "2026-02-01", 5, "adjustment"),
]
try:
    with connection:
        connection.executemany(INSERT_MOVEMENT, transfer)
except sqlite3.IntegrityError as error:
    print("rolled back:", error)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
```

```text
rolled back: FOREIGN KEY constraint failed
20 movements
```

La misma transferencia con un almacén válido:

```python
import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 2, "2026-02-01", 5, "adjustment"),
]
with connection:
    connection.executemany(INSERT_MOVEMENT, transfer)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
```

```text
22 movements
```

## Resultados esperados

El primer programa imprime los tres productos de oficina con sus precios. El segundo imprime CAB-001 como tupla, luego CAB-002 y CAB-003, y después 8 more para los productos activos restantes. La transferencia fallida imprime rolled back: FOREIGN KEY constraint failed y 20 movements, porque el bloque with deshizo también el primer movimiento. La transferencia válida confirma los dos movimientos y el recuento pasa a 22.

## Errores comunes

Olvidar el commit, o el bloque with, y perder los cambios al terminar el programa. Esperar que el bloque with cierre la conexión. Dejar desactivadas las claves foráneas. Construir SQL con formato de cadenas en lugar de marcadores.

## Seguridad

El último programa modifica inventory-practice.db. Vuelve a cargar el dataset después o trabaja sobre una copia del archivo.

## Actividad guiada

Escribe un programa que suba el precio de un producto elegido por SKU, usando un marcador y un bloque with, imprima el número de filas modificadas a partir del rowcount del cursor y después imprima el nuevo precio.

## Resumen

El módulo sqlite3 conecta, consulta con marcadores y envuelve los cambios en transacciones con un bloque with, usando solo la biblioteca estándar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Consultas parametrizadas](../parameterized-queries/README.es.md) · [Siguiente: Scripts con psql](../psql-scripting/README.es.md)
