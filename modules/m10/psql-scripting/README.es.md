# Scripts con psql

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar scripts SQL con variables de psql y ON_ERROR_STOP

## Prerrequisitos

[Transacciones y ACID](../../m07/transactions/README.es.md) · [Configuración opcional de PostgreSQL](../../m00/installing-postgresql/README.es.md).

## Conceptos

psql ejecuta SQL desde archivos además de forma interactiva: la opción -f lee un script, y -X omite tu archivo personal de inicio, para que el script se comporte igual para todos. Dentro de un script, las líneas que empiezan con una barra invertida son metacomandos de psql, que interpreta el propio psql y nunca se envían al servidor.

El metacomando set define una variable, y la opción -v define una desde la línea de comandos. Una referencia como :category_id se sustituye por el valor como texto plano, mientras que :'email' se sustituye por el valor como un literal SQL correctamente entrecomillado, de modo que la entrada no puede escapar de las comillas. El metacomando gset, colocado tras una consulta en lugar del punto y coma, guarda las columnas de la única fila del resultado en variables con los nombres de las columnas, y echo imprime texto.

Por defecto, psql informa del error y continúa con la siguiente sentencia. Activar ON_ERROR_STOP hace que se detenga en el primer error y salga con estado 3, lo que permite a los scripts de shell y a los planificadores detectar el fallo. Combinado con --single-transaction, un script aplica todos sus cambios o ninguno. El metacomando copy ejecuta COPY a través del cliente, leyendo o escribiendo archivos en tu equipo en lugar de en el servidor.

## Ejemplos

Un script, office-products.sql, con una variable, y un comando que lo ejecuta sin alineación ni encabezados:

```sql
\set ON_ERROR_STOP on
\set category_id 3
SELECT sku, unit_price_cents FROM products WHERE category_id = :category_id ORDER BY sku;
```

```sh
psql -X -A -t -d sql_guide_practice -f office-products.sql
```

```text
OFF-001|450
OFF-002|790
OFF-003|2490
```

Un script, customer-lookup.sql, que recibe el email desde la línea de comandos como literal entrecomillado:

```sql
\set ON_ERROR_STOP on
SELECT customer_id, name FROM customers WHERE email = :'email';
```

```sh
psql -X -A -t -d sql_guide_practice -v email=ana@example.com -f customer-lookup.sql
psql -X -A -t -d sql_guide_practice -v "email=' OR '1' = '1" -f customer-lookup.sql
```

Guardar el resultado de una consulta en una variable e imprimirlo:

```sql
SELECT COUNT(*) AS active_products FROM products WHERE active = 1 \gset
\echo active products: :active_products
```

```text
active products: 11
```

El mismo script con error, con ON_ERROR_STOP activado y desactivado:

```sql
\set ON_ERROR_STOP on
SELECT 'first';
SELECT 1 / 0;
SELECT 'still running';
```

```sql
\set ON_ERROR_STOP off
SELECT 'first';
SELECT 1 / 0;
SELECT 'still running';
```

Exportar una consulta a un archivo CSV en la carpeta actual:

```sql
\copy (SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku) TO 'office-prices.csv' WITH (FORMAT csv, HEADER)
```

```text
sku,unit_price_cents
OFF-001,450
OFF-002,790
OFF-003,2490
```

Aplicar un script de cambios por completo o no aplicar nada:

```sh
psql -X -v ON_ERROR_STOP=1 --single-transaction -d sql_guide_practice -f changes.sql
```

## Resultados esperados

El primer script imprime los tres productos de oficina. La búsqueda imprime 1|Ana Example para el email real y nada para el payload, porque :'email' entrecomilla toda la entrada como un único literal. El script con gset imprime active products: 11. Con ON_ERROR_STOP activado, psql imprime first, informa de division by zero y sale con estado 3 sin ejecutar la última sentencia; desactivado, psql también imprime still running y sale con estado 0. La exportación crea office-prices.csv con una línea de encabezado y tres filas.

## Errores comunes

Usar :email en lugar de :'email' para texto, lo que pega el valor sin comillas. Olvidar ON_ERROR_STOP en scripts que modifican datos. Usar gset con una consulta que devuelve varias filas, lo que es un error. Esperar que COPY escriba en el equipo cliente, que es justo la función del metacomando copy.

## Seguridad

Ejecuta los scripts de cambios con --single-transaction y ON_ERROR_STOP activado, solo en tu base de práctica. La exportación escribe un archivo en la carpeta actual; bórralo cuando termines.

## Actividad guiada

Escribe un script que reciba un SKU con -v, guarde su precio con gset, lo imprima con echo y se detenga con un estado distinto de cero si el SKU no existe. Pista: gset informa de un error cuando la consulta no devuelve filas, así que ON_ERROR_STOP termina el script.

## Resumen

Los scripts de psql combinan SQL con variables, entrecomillado seguro de literales, parada ante errores y archivos en el cliente, lo que los convierte en piezas fiables para la automatización.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Módulo sqlite3 de Python (opcional)](../python-sqlite3/README.es.md) · [Siguiente: Roles y privilegios](../roles-privileges/README.es.md)
