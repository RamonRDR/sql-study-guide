# Scripting with psql

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run SQL scripts with psql variables and ON_ERROR_STOP

## Prerequisites

[Transactions and ACID](../../m07/transactions/README.md) · [Optional PostgreSQL setup](../../m00/installing-postgresql/README.md).

## Concepts

psql runs SQL from files as well as interactively: the -f option reads a script, and -X skips your personal startup file, so a script behaves the same for everyone. Inside a script, lines that start with a backslash are psql meta-commands, interpreted by psql itself and never sent to the server.

The set meta-command defines a variable, and the -v option sets one from the command line. A reference such as :category_id is replaced by the value as plain text, while :'email' is replaced by the value as a correctly quoted SQL literal, so input cannot break out of the quotes. The gset meta-command, placed after a query instead of the semicolon, stores the columns of its single result row in variables named after the columns, and echo prints text.

By default psql reports an error and continues with the next statement. Setting ON_ERROR_STOP to on makes it stop at the first error and exit with status 3, which lets shell scripts and schedulers detect the failure. Combined with --single-transaction, a script either applies all of its changes or none. The copy meta-command runs COPY through the client, reading or writing files on your computer rather than on the server.

## Examples

A script, office-products.sql, with a variable, and a command that runs it without alignment or headers:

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

A script, customer-lookup.sql, that takes the email from the command line as a quoted literal:

```sql
\set ON_ERROR_STOP on
SELECT customer_id, name FROM customers WHERE email = :'email';
```

```sh
psql -X -A -t -d sql_guide_practice -v email=ana@example.com -f customer-lookup.sql
psql -X -A -t -d sql_guide_practice -v "email=' OR '1' = '1" -f customer-lookup.sql
```

Store a query result in a variable and print it:

```sql
SELECT COUNT(*) AS active_products FROM products WHERE active = 1 \gset
\echo active products: :active_products
```

```text
active products: 11
```

The same failing script with ON_ERROR_STOP on and off:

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

Export a query to a CSV file in the current folder:

```sql
\copy (SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku) TO 'office-prices.csv' WITH (FORMAT csv, HEADER)
```

```text
sku,unit_price_cents
OFF-001,450
OFF-002,790
OFF-003,2490
```

Apply a change script completely or not at all:

```sh
psql -X -v ON_ERROR_STOP=1 --single-transaction -d sql_guide_practice -f changes.sql
```

## Expected results

The first script prints the three office products. The lookup prints 1|Ana Example for the real email and nothing for the payload, because :'email' quotes the whole input as one literal. The gset script prints active products: 11. With ON_ERROR_STOP on, psql prints first, reports division by zero and exits with status 3 without running the last statement; with it off, psql also prints still running and exits with status 0. The export creates office-prices.csv with a header line and three rows.

## Common errors

Using :email instead of :'email' for text, which pastes the value unquoted. Forgetting ON_ERROR_STOP in scripts that change data. Using gset with a query that returns several rows, which is an error. Expecting COPY to write to the client computer, which is what the copy meta-command is for.

## Safety

Run change scripts with --single-transaction and ON_ERROR_STOP on, on your practice database only. The export writes a file in the current folder; delete it when you are done.

## Guided activity

Write a script that takes a SKU with -v, stores its price with gset, prints it with echo, and stops with a non-zero status if the SKU does not exist. Hint: gset reports an error when the query returns no row, so ON_ERROR_STOP ends the script.

## Summary

psql scripts combine SQL with variables, safe literal quoting, stop-on-error and client-side files, which makes them reliable building blocks for automation.

## Navigation

[Guide](../../../README.md) · [Previous: Python sqlite3 module (optional)](../python-sqlite3/README.md) · [Next: Roles and privileges](../roles-privileges/README.md)
