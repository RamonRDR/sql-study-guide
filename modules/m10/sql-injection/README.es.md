# Inyección SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar cómo ocurre la inyección SQL mediante una demostración local y segura

## Prerrequisitos

[INSERT](../../m07/insert/README.es.md).

## Conceptos

La inyección SQL ocurre cuando una aplicación construye una sentencia pegando la entrada del usuario en el texto SQL. La base de datos no sabe qué parte del texto vino del desarrollador y cuál del usuario, así que una entrada con comillas o palabras clave cambia el significado de la sentencia en lugar de tratarse como un valor.

El caso clásico es un formulario de inicio de sesión o un buscador que localiza a un cliente por su email. El desarrollador espera un email entre las comillas; el atacante escribe una comilla y luego OR '1' = '1, y la cláusula WHERE se vuelve verdadera para todas las filas. Otros payloads añaden un UNION para leer otra tabla, terminan la sentencia antes de tiempo o llaman a funciones que modifican datos. El daño depende de lo que pueda hacer la cuenta de la base de datos, y por eso la inyección y los privilegios se estudian juntos.

Escapar las comillas a mano, como en el último ejemplo de abajo, convierte el payload en un literal inofensivo, pero es frágil: una llamada olvidada, una regla de comillas distinta o un campo numérico sin comillas reabre el agujero. La defensa fiable es no construir nunca SQL a partir de la entrada y enviar los valores por separado, como parámetros, tema de la próxima lección.

## Ejemplos

La búsqueda que el desarrollador pretendía, con un email real en el literal:

```sql
SELECT customer_id, name FROM customers WHERE email = 'ana@example.com';
```

La misma sentencia después de pegar la entrada ' OR '1' = '1 entre las comillas:

```sql
SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1';
```

Cómo se suele construir esa sentencia en el código de la aplicación. Este es el patrón que hay que evitar:

```python
import sqlite3

email = "' OR '1' = '1"
query = "SELECT customer_id, name FROM customers WHERE email = '" + email + "'"
connection = sqlite3.connect("inventory-practice.db")
rows = connection.execute(query).fetchall()
print(query)
print(len(rows), "rows")
connection.close()
```

```text
SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1'
5 rows
```

La misma entrada con cada comilla duplicada, para que quede dentro de un único literal:

```sql
SELECT customer_id, name FROM customers WHERE email = ''' OR ''1'' = ''1';
```

## Resultados esperados

La búsqueda pretendida devuelve una fila, 1 Ana Example. La sentencia inyectada devuelve los cinco clientes, porque '1' = '1' es verdadero para todas las filas. El programa Python imprime la sentencia que construyó y 5 rows. Con las comillas duplicadas, todo el payload se compara con la columna email como una sola cadena y ninguna fila coincide; el resultado está vacío en ambos motores.

## Errores comunes

Concatenar o formatear la entrada del usuario en el texto SQL, también con f-strings. Confiar en la entrada porque viene de una lista desplegable, de una cookie o de otro servicio. Escapar a mano en lugar de usar parámetros. Mostrar a los usuarios los mensajes de error de la base de datos, lo que ayuda a los atacantes a afinar sus payloads.

## Seguridad

Prueba los payloads solo en tu base de práctica desechable y nunca en sistemas que no te pertenecen. Los ejemplos solo leen datos.

## Actividad guiada

Escribe la sentencia que construiría el programa Python para la entrada x' OR email LIKE '%a%, predice cuántas filas devuelve y comprueba tu predicción ejecutando esa sentencia directamente en la base de práctica.

## Resumen

La inyección convierte la entrada en SQL; duplicar comillas puede neutralizar un payload, pero solo los parámetros mantienen separados datos y código de forma fiable.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Consultas parametrizadas](../parameterized-queries/README.es.md)
