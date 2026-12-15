# Funciones de texto y fecha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intención, sintaxis, efecto y soporte por dialecto de 10 operaciones lógicas

## Alcance

Una entrada por operación lógica, con una forma en SQL estándar y variantes para SQLite y PostgreSQL. Los ejemplos se ejecutan sobre el dataset ficticio de práctica; una sintaxis parecida nunca se toma como prueba de un comportamiento equivalente, y cada diferencia se indica en una nota.

Estados:

- `standard`: Forma definida por el estándar SQL, mostrada como base conceptual; no se ejecuta.
- `extension`: No se afirma una forma estándar; cada motor usa su propia sintaxis.
- `verified`: Ejemplo ejecutado por scripts/m12_smoke.py sobre una copia nueva del dataset de práctica, con el resultado mostrado.
- `documentary`: Sintaxis mostrada, pero no ejecutada por las comprobaciones de la referencia; la línea de evidencia indica la lección cuyas comprobaciones la cubren, o ninguna.
- `unsupported`: El motor no tiene equivalente directo; vea la nota.

Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md) · [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Concatenar texto · `m12.text-date-functions.concatenate-text`

Unir valores de texto con el operador ||.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `standard`: `column_a || ' - ' || column_b`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku || ' - ' || name FROM products WHERE product_id = 1;
```

Resultado:

```text
CAB-001 - USB-C cable 1 m
```

Nota: Con ||, un operando NULL hace que todo el resultado sea NULL en ambos motores.

### Cambiar mayúsculas y minúsculas · `m12.text-date-functions.change-case`

Convertir texto con upper y lower.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `standard`: `UPPER(column_a), LOWER(column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT upper(code), lower(name) FROM warehouses WHERE warehouse_id = 1;
```

Resultado:

```text
WH-N | north hub
```

Nota: Por defecto, upper y lower de SQLite cambian solo letras ASCII; PostgreSQL sigue la intercalación de la base.

### Longitud del texto · `m12.text-date-functions.text-length`

Contar los caracteres de un valor de texto.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `standard`: `CHAR_LENGTH(column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT length(name) FROM categories WHERE category_id = 3;
```

Resultado:

```text
15
```

Nota: Ambos motores aceptan length; PostgreSQL también acepta el char_length estándar, que SQLite no ofrece.

### Extraer una subcadena · `m12.text-date-functions.extract-substring`

Tomar parte de un valor de texto por posición inicial y longitud, contando desde 1.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `standard`: `SUBSTRING(column_a FROM 1 FOR 3)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT substr(sku, 1, 3) FROM products WHERE product_id = 4;
```

Resultado:

```text
TOL
```

Nota: substr funciona en ambos motores; PostgreSQL también acepta la forma estándar SUBSTRING ... FROM ... FOR.

### Recortar espacios · `m12.text-date-functions.trim-spaces`

Eliminar espacios al inicio y al final con trim.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `standard`: `TRIM(column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT '[' || trim('  North  ') || ']';
```

Resultado:

```text
[North]
```

### Reemplazar texto · `m12.text-date-functions.replace-text`

Reemplazar todas las apariciones de una subcadena.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
SELECT replace(sku, '-', '') FROM products WHERE product_id = 1;
```

Resultado:

```text
CAB001
```

Nota: replace tiene los mismos argumentos en ambos motores; no se afirma una forma estándar.

### Fecha actual · `m12.text-date-functions.current-date`

Leer la fecha de hoy del reloj del servidor; el resultado cambia cada día, así que las pruebas comprueban solo el formato.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md)

**SQL estándar** · `standard`: `CURRENT_DATE`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT length(CAST(CURRENT_DATE AS TEXT));
```

Resultado:

```text
10
```

Nota: SQLite devuelve CURRENT_DATE en UTC como texto AAAA-MM-DD; PostgreSQL devuelve una fecha en la zona horaria de la sesión.

### Extraer parte de una fecha · `m12.text-date-functions.extract-date-part`

Leer el año, el mes o el día de una fecha.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md)

**SQL estándar** · `standard`: `EXTRACT(MONTH FROM column_a)`

**SQLite** · `verified`

```sql
SELECT strftime('%m', ordered_on) FROM orders WHERE order_id = 1;
```

Resultado:

```text
01
```

**PostgreSQL** · `verified`

```sql
SELECT EXTRACT(MONTH FROM ordered_on) FROM orders WHERE order_id = 1;
```

Resultado:

```text
1
```

Nota: SQLite no tiene EXTRACT; strftime devuelve texto con cero a la izquierda. EXTRACT de PostgreSQL devuelve un número.

### Sumar días a una fecha · `m12.text-date-functions.add-days`

Calcular una fecha algunos días después.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md)

**SQL estándar** · `standard`: `column_a + INTERVAL '7' DAY`

**SQLite** · `verified`

```sql
SELECT date(ordered_on, '+7 days') FROM orders WHERE order_id = 6;
```

Resultado:

```text
2026-02-04
```

**PostgreSQL** · `verified`

```sql
SELECT ordered_on + 7 FROM orders WHERE order_id = 6;
```

Resultado:

```text
2026-02-04
```

Nota: SQLite usa modificadores de fecha como '+7 days'; PostgreSQL suma un entero a una fecha o un intervalo a un timestamp.

### Formatear una fecha · `m12.text-date-functions.format-date`

Mostrar una fecha como texto con un formato elegido.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de fecha y hora](../../modules/m02/date-time-functions/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `verified`

```sql
SELECT strftime('%d/%m/%Y', ordered_on) FROM orders WHERE order_id = 1;
```

Resultado:

```text
05/01/2026
```

**PostgreSQL** · `verified`

```sql
SELECT to_char(ordered_on, 'DD/MM/YYYY') FROM orders WHERE order_id = 1;
```

Resultado:

```text
05/01/2026
```

Nota: Los códigos de formato difieren: strftime de SQLite usa %d, %m y %Y; to_char de PostgreSQL usa DD, MM y YYYY.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Filtros y operadores](../filtering-operators/README.es.md) · [Siguiente: Agregación](../aggregation/README.es.md)
