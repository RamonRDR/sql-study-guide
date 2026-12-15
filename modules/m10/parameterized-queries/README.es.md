# Consultas parametrizadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar marcadores y parámetros vinculados en el código de la aplicación

## Prerrequisitos

[Inyección SQL](../sql-injection/README.es.md).

## Conceptos

Una consulta parametrizada envía el texto SQL y los valores por separado. La sentencia contiene marcadores, y el driver pasa cada valor a la base de datos como dato, que nunca se interpreta como SQL. Contenga lo que contenga la entrada, comillas incluidas, solo puede compararse, insertarse o devolverse como valor.

La sintaxis de los marcadores depende del driver. El módulo sqlite3 de Python acepta el signo de interrogación, con los valores en una tupla, y marcadores con nombre como :email, con los valores en un diccionario. PostgreSQL numera los parámetros como $1, $2 y así sucesivamente; su sentencia PREPARE crea una sentencia preparada en el servidor, que EXECUTE ejecuta con valores. Los drivers de otros lenguajes usan formas parecidas.

Los parámetros representan solo valores. Los nombres de tablas y columnas, las direcciones de ordenación y las palabras clave no pueden ser parámetros. Cuando el usuario elige uno de ellos, como la columna de ordenación de un informe, asigna la elección a un identificador fijo mediante una lista permitida y rechaza todo lo demás.

## Ejemplos

Un marcador de interrogación con un email real y con el payload de inyección:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
query = "SELECT customer_id, name FROM customers WHERE email = ?"
for email in ("ana@example.com", "' OR '1' = '1"):
    rows = connection.execute(query, (email,)).fetchall()
    print(repr(email), rows)
connection.close()
```

```text
'ana@example.com' [(1, 'Ana Example')]
"' OR '1' = '1" []
```

Marcadores con nombre con valores tomados de un diccionario:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
rows = connection.execute(
    "SELECT sku, unit_price_cents FROM products"
    " WHERE category_id = :category AND unit_price_cents <= :max_price ORDER BY sku",
    {"category": 3, "max_price": 800},
).fetchall()
print(rows)
connection.close()
```

```text
[('OFF-001', 450), ('OFF-002', 790)]
```

Una lista permitida para un nombre de columna, que no puede ser parámetro:

```python
import sqlite3

SORT_COLUMNS = {"price": "unit_price_cents", "sku": "sku"}


def office_products(sort_key):
    column = SORT_COLUMNS[sort_key]
    query = "SELECT sku FROM products WHERE category_id = ? ORDER BY " + column
    return [sku for (sku,) in connection.execute(query, (3,))]


connection = sqlite3.connect("inventory-practice.db")
print(office_products("price"))
try:
    office_products("name; DROP TABLE products")
except KeyError as error:
    print("rejected:", error)
connection.close()
```

```text
['OFF-001', 'OFF-002', 'OFF-003']
rejected: 'name; DROP TABLE products'
```

Sentencias preparadas en el servidor PostgreSQL:

```sql
-- PostgreSQL
DEALLOCATE ALL;
PREPARE customer_by_email (text) AS SELECT customer_id, name FROM customers WHERE email = $1;
EXECUTE customer_by_email ('ana@example.com');
EXECUTE customer_by_email (''' OR ''1'' = ''1');
EXECUTE customer_by_email ('ana@example.com', 2);
DEALLOCATE customer_by_email;
```

## Resultados esperados

Con el marcador, el email real devuelve la fila de Ana y el payload devuelve una lista vacía, porque ningún email es igual a ese texto. La consulta con nombres devuelve OFF-001 y OFF-002, los productos de oficina de hasta 800 céntimos. La lista permitida ordena los productos de oficina por precio y rechaza la clave desconocida con un KeyError antes de construir ningún SQL. En PostgreSQL, EXECUTE devuelve 1 Ana Example para el email real, ninguna fila para el payload y falla con wrong number of parameters for prepared statement cuando recibe dos valores.

## Errores comunes

Poner comillas alrededor de un marcador, lo que lo convierte en un signo de interrogación literal. Formatear un valor en el SQL y además pasar parámetros. Intentar vincular un nombre de tabla o columna. Olvidar la coma final de una tupla de un elemento, como en (email,).

## Seguridad

Los ejemplos solo leen datos. DEALLOCATE ALL elimina todas las sentencias preparadas de la sesión actual; ejecútalo solo en tu propia sesión de práctica.

## Actividad guiada

Reescribe el programa vulnerable de la lección anterior con un marcador con nombre, ejecútalo con las dos entradas y añade una segunda entrada a la lista permitida para que los productos de oficina también puedan ordenarse por nombre.

## Resumen

Envía los valores como parámetros y elige los identificadores de una lista permitida; nunca construyas texto SQL a partir de la entrada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Inyección SQL](../sql-injection/README.es.md) · [Siguiente: Módulo sqlite3 de Python (opcional)](../python-sqlite3/README.es.md)
