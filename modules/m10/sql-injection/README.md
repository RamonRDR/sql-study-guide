# SQL injection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain how SQL injection happens through a safe, local demonstration

## Prerequisites

[INSERT](../../m07/insert/README.md).

## Concepts

SQL injection happens when an application builds a statement by pasting user input into SQL text. The database cannot tell which part of the text came from the developer and which came from the user, so input that contains quotes or keywords changes the meaning of the statement instead of being treated as a value.

A login form or a search box that looks up a customer by email is the classic case. The developer expects an email between the quotes; an attacker types a quote, then OR '1' = '1, and the WHERE clause becomes true for every row. Other payloads add a UNION to read another table, end the statement early, or call functions that change data. The damage depends on what the database account may do, which is why injection and privileges are studied together.

Escaping quotes by hand, as in the last example below, makes the payload a harmless literal, but it is fragile: one forgotten call, a different quoting rule or a numeric field without quotes reopens the hole. The reliable defense is to never build SQL from input at all and to send values separately as parameters, which the next lesson covers.

## Examples

The lookup the developer intended, with a real email in the literal:

```sql
SELECT customer_id, name FROM customers WHERE email = 'ana@example.com';
```

The same statement after the input ' OR '1' = '1 was pasted between the quotes:

```sql
SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1';
```

How that statement is typically built in application code. This is the pattern to avoid:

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

The same input with every quote doubled, so it stays inside one literal:

```sql
SELECT customer_id, name FROM customers WHERE email = ''' OR ''1'' = ''1';
```

## Expected results

The intended lookup returns one row, 1 Ana Example. The injected statement returns all five customers, because '1' = '1' is true for every row. The Python program prints the statement it built and 5 rows. With doubled quotes, the whole payload is compared with the email column as one string and no row matches, so the result is empty on both engines.

## Common errors

Concatenating or formatting user input into SQL text, including with f-strings. Trusting input because it comes from a dropdown, a cookie or another service. Escaping by hand instead of using parameters. Showing database error messages to users, which helps attackers refine their payloads.

## Safety

Try payloads only on your disposable practice database and never against systems you do not own. The examples only read data.

## Guided activity

Write down the statement that the Python program would build for the input x' OR email LIKE '%a%, predict how many rows it returns, and check your prediction on the practice database by running that statement directly.

## Summary

Injection turns input into SQL; doubling quotes can neutralize a payload, but only parameters keep data and code apart reliably.

## Navigation

[Guide](../../../README.md) · [Next: Parameterized queries](../parameterized-queries/README.md)
