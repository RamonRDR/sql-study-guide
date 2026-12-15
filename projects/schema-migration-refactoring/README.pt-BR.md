# Migração e refatoração de schema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Normalizar um schema falho por meio de migrações ordenadas com script de reversão

## Pré-requisitos

[Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md) · [Segunda e terceira formas normais](../../modules/m08/second-third-normal-forms/README.pt-BR.md).

## Cenário

Uma tabela antiga de vendas repete nomes de clientes e produtos em todas as linhas; renomear um produto exige atualizar muitas linhas, e esquecer uma cria dados inconsistentes. Você vai normalizá-la por meio de migrações ordenadas, provar que nada se perdeu e manter um script de reversão que restaura o desenho original.

## Tarefas

1. Execute o script inicial, que cria legacy_sales com cinco vendas.
2. Verifique as premissas da migração: cada email tem um único nome e cada SKU tem um único nome de produto.
3. Escreva a migração 001 para criar shop_customers, shop_products e shop_sales, a 002 para copiar os dados e a 003 para manter a tabela antiga como legacy_sales_archive em vez de apagá-la.
4. Prove que a migração não perde dados e mostre que renomear um produto agora altera uma única linha.
5. Escreva o script de reversão, execute-o e verifique que a tabela original voltou e as novas tabelas sumiram.

## Resultados esperados

Script inicial:

```sql
DROP TABLE IF EXISTS shop_sales;
DROP TABLE IF EXISTS shop_products;
DROP TABLE IF EXISTS shop_customers;
DROP TABLE IF EXISTS legacy_sales_archive;
DROP TABLE IF EXISTS legacy_sales;
CREATE TABLE legacy_sales (sale_id INTEGER PRIMARY KEY, customer_email TEXT NOT NULL, customer_name TEXT NOT NULL, sku TEXT NOT NULL, product_name TEXT NOT NULL, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL);
INSERT INTO legacy_sales (sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents) VALUES (1, 'mara@example.com', 'Mara Sample', 'KIT-001', 'Tea kettle', 1, 3290), (2, 'mara@example.com', 'Mara Sample', 'KIT-002', 'Mug set', 2, 1890), (3, 'noel@example.com', 'Noel Demo', 'KIT-001', 'Tea kettle', 1, 3290), (4, 'otto@example.com', 'Otto Test', 'KIT-003', 'Bread bin', 1, 2590), (5, 'noel@example.com', 'Noel Demo', 'KIT-002', 'Mug set', 1, 1890);
```

Verificações de pré-condição, que precisam retornar nenhuma linha:

```sql
SELECT customer_email FROM legacy_sales GROUP BY customer_email HAVING COUNT(DISTINCT customer_name) > 1;
SELECT sku FROM legacy_sales GROUP BY sku HAVING COUNT(DISTINCT product_name) > 1;
```

Depois das três migrações:

```sql
SELECT (SELECT COUNT(*) FROM shop_customers) AS customers, (SELECT COUNT(*) FROM shop_products) AS products, (SELECT COUNT(*) FROM shop_sales) AS sales;
SELECT s.sale_id, c.email, c.name, p.sku, p.name, s.quantity, s.unit_price_cents FROM shop_sales AS s JOIN shop_customers AS c ON c.customer_id = s.customer_id JOIN shop_products AS p ON p.product_id = s.product_id EXCEPT SELECT sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents FROM legacy_sales_archive;
UPDATE shop_products SET name = 'Tea kettle 1.5 L' WHERE sku = 'KIT-001';
SELECT DISTINCT p.name FROM shop_sales AS s JOIN shop_products AS p ON p.product_id = s.product_id WHERE p.sku = 'KIT-001';
```

```text
3 | 3 | 5

(nenhuma linha)

Tea kettle 1.5 L
```

Depois da reversão, a primeira consulta retorna 5 e a segunda falha porque shop_sales não existe mais:

```sql
SELECT COUNT(*) AS sales FROM legacy_sales;
SELECT COUNT(*) FROM shop_sales;
```

## Validação

A migração é aprovada quando as contagens são 3 clientes, 3 produtos e 5 vendas, a consulta com EXCEPT não retorna linhas, ou seja, cada linha original pode ser reconstruída a partir das novas tabelas, e um único UPDATE renomeia a chaleira em todas as vendas. A reversão é aprovada quando legacy_sales volta a ter as suas 5 linhas e consultar shop_sales falha com no such table no SQLite ou does not exist no PostgreSQL.

## Solução de referência

Tente as tarefas antes de ler isto. Execute as migrações em ordem:

```sql
-- 001_create_tables.sql
CREATE TABLE shop_customers (customer_id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL);
CREATE TABLE shop_products (product_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, name TEXT NOT NULL);
CREATE TABLE shop_sales (sale_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES shop_customers (customer_id), product_id INTEGER NOT NULL REFERENCES shop_products (product_id), quantity INTEGER NOT NULL CHECK (quantity > 0), unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0));
```

```sql
-- 002_backfill.sql
INSERT INTO shop_customers (customer_id, email, name) SELECT ROW_NUMBER() OVER (ORDER BY customer_email), customer_email, customer_name FROM (SELECT DISTINCT customer_email, customer_name FROM legacy_sales) AS d;
INSERT INTO shop_products (product_id, sku, name) SELECT ROW_NUMBER() OVER (ORDER BY sku), sku, product_name FROM (SELECT DISTINCT sku, product_name FROM legacy_sales) AS d;
INSERT INTO shop_sales (sale_id, customer_id, product_id, quantity, unit_price_cents) SELECT s.sale_id, c.customer_id, p.product_id, s.quantity, s.unit_price_cents FROM legacy_sales AS s JOIN shop_customers AS c ON c.email = s.customer_email JOIN shop_products AS p ON p.sku = s.sku;
```

```sql
-- 003_archive_legacy.sql
ALTER TABLE legacy_sales RENAME TO legacy_sales_archive;
```

```sql
-- rollback.sql
ALTER TABLE legacy_sales_archive RENAME TO legacy_sales;
DROP TABLE shop_sales;
DROP TABLE shop_products;
DROP TABLE shop_customers;
```

## Rubrica

- Migração sem perdas, 35%: as contagens batem e a verificação com EXCEPT é vazia.
- Ordem e segurança, 25%: as pré-condições rodam primeiro, as migrações são numeradas e a tabela antiga é arquivada em vez de apagada.
- Reversão, 25%: a reversão restaura exatamente o estado inicial.
- Modelagem, 15%: as novas tabelas têm chaves, chaves estrangeiras e checks.

## Segurança

Trabalhe apenas no seu banco de prática descartável. Todas as tabelas do projeto são removidas antes pelo script inicial. Nunca teste uma migração em dados que você não consegue restaurar.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Análises com window functions](../window-analytics/README.pt-BR.md) · [Próximo: Otimização de desempenho de consultas](../query-performance-tuning/README.pt-BR.md)
