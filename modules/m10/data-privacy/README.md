# Sensitive data and privacy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Minimize, mask and protect personal data in development databases

## Prerequisites

[Connection settings and secrets](../connection-secrets/README.md).

## Concepts

Personal data identifies people directly, such as names and emails, or indirectly, by combining fields. Laws such as the GDPR and Brazil's LGPD require a purpose for collecting it, minimization, protection, retention limits and deletion on request. For developers, the simplest rule is that real personal data does not belong in development, test or training databases.

Minimization means storing and exposing only what a task needs: a report of order totals needs no emails. Views and column privileges expose subsets. Masking hides part of a value for display, such as the local part of an email. Pseudonymization replaces identifiers with artificial ones that keep the data useful for testing; it is reversible only through a separate mapping, which must be protected or not kept at all. Anonymization removes any link to a person and is harder than it looks, because combinations of fields can identify people.

Reserved domains such as example.com and example.test, and invented names like those in this dataset, are safe for examples. After transforming data, check that nothing original remains.

## Examples

Mask emails for display; the string functions differ between engines:

```sql
-- SQLite
SELECT customer_id, substr(email, 1, 1) || '***' || substr(email, instr(email, '@')) AS masked_email FROM customers ORDER BY customer_id;
-- PostgreSQL
SELECT customer_id, substr(email, 1, 1) || '***' || substr(email, strpos(email, '@')) AS masked_email FROM customers ORDER BY customer_id;
```

```text
1  a***@example.com
2  b***@example.com
3  c***@example.com
4  d***@example.com
5  e***@example.com
```

Build a pseudonymized development copy of the customers:

```sql
-- SQLite and PostgreSQL
DROP TABLE IF EXISTS dev_customers;
CREATE TEMP TABLE dev_customers AS SELECT customer_id, 'Customer ' || customer_id AS name, 'customer' || customer_id || '@example.test' AS email FROM customers;
SELECT customer_id, name, email FROM dev_customers ORDER BY customer_id;
```

Check that no original email or name survived:

```sql
SELECT COUNT(*) AS leaked FROM dev_customers AS d JOIN customers AS c ON c.email = d.email OR c.name = d.name;
```

## Expected results

Both masking queries return the five customers with masked emails that keep only the first letter, three asterisks and the domain. The development copy has Customer 1 to Customer 5 with emails customer1@example.test to customer5@example.test. The leak check returns 0.

## Common errors

Copying production data to development unchanged. Masking only on screen while exports and logs keep full values. Keeping the mapping from pseudonyms back to people next to the data. Treating pseudonymized data as anonymous.

## Safety

The dataset is fictional and uses reserved example domains. The development copy is a temporary table. Never use real personal data in practice databases.

## Guided activity

Add a pseudonymized copy of orders that keeps order dates and totals but links to dev_customers only, and write a check that each original order total appears in the copy exactly once.

## Summary

Collect and expose as little personal data as possible, mask or pseudonymize it outside production, and verify that nothing original leaks.

## Navigation

[Guide](../../../README.md) · [Previous: Backup and restore](../backup-restore/README.md)
