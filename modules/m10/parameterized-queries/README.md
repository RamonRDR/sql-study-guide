# Parameterized queries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use placeholders and bound parameters in application code

## Prerequisites

[SQL injection](../sql-injection/README.md).

## Concepts

A parameterized query sends the SQL text and the values separately. The statement contains placeholders, and the driver passes each value to the database as data, which is never parsed as SQL. Whatever the input contains, quotes included, it can only be compared, inserted or returned as a value.

Placeholder syntax depends on the driver. Python's sqlite3 module accepts the question mark, with values in a tuple, and named placeholders such as :email, with values in a dictionary. PostgreSQL itself numbers parameters as $1, $2 and so on; its PREPARE statement creates a server-side prepared statement that EXECUTE runs with values. Drivers for other languages use similar forms.

Parameters stand for values only. Table names, column names, sort directions and keywords cannot be parameters. When a user chooses one of those, such as the sort column of a report, map the choice to a fixed identifier through an allowlist and reject anything else.

## Examples

A question-mark placeholder with a real email and with the injection payload:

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

Named placeholders with values from a dictionary:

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

An allowlist for a column name, which cannot be a parameter:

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

Prepared statements on the PostgreSQL server:

```sql
-- PostgreSQL
DEALLOCATE ALL;
PREPARE customer_by_email (text) AS SELECT customer_id, name FROM customers WHERE email = $1;
EXECUTE customer_by_email ('ana@example.com');
EXECUTE customer_by_email (''' OR ''1'' = ''1');
EXECUTE customer_by_email ('ana@example.com', 2);
DEALLOCATE customer_by_email;
```

## Expected results

With the placeholder, the real email returns Ana's row and the payload returns an empty list, because no email equals that text. The named query returns OFF-001 and OFF-002, the office products up to 800 cents. The allowlist sorts the office products by price and rejects the unknown key with a KeyError before any SQL is built. On PostgreSQL, EXECUTE returns 1 Ana Example for the real email, no rows for the payload, and fails with wrong number of parameters for prepared statement when given two values.

## Common errors

Putting quotes around a placeholder, which turns it into a literal question mark. Formatting a value into the SQL and also passing parameters. Trying to bind a table or column name. Forgetting the trailing comma of a one-element tuple, as in (email,).

## Safety

The examples only read data. DEALLOCATE ALL removes every prepared statement of the current session, so run it only in your own practice session.

## Guided activity

Rewrite the injectable program from the previous lesson with a named placeholder, run it with both inputs, and add a second allowlist entry so that the office products can also be sorted by name.

## Summary

Send values as parameters and choose identifiers from an allowlist; never build SQL text from input.

## Navigation

[Guide](../../../README.md) · [Previous: SQL injection](../sql-injection/README.md) · [Next: Python sqlite3 module (optional)](../python-sqlite3/README.md)
