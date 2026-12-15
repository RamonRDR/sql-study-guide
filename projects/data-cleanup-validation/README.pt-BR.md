# Limpeza e validação de dados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar duplicatas, valores ausentes e linhas órfãs e corrigi-los com restrições

## Pré-requisitos

[Semi-joins e anti-joins](../../modules/m04/semi-anti-joins/README.pt-BR.md) · [UPDATE](../../modules/m07/update/README.pt-BR.md).

## Cenário

Um parceiro enviou uma exportação de clientes e pedidos cheia de problemas: o mesmo email digitado com espaços e maiúsculas diferentes, um cliente sem email e um pedido de um cliente que não existe. Você vai medir os problemas, corrigi-los numa área de staging, registrar o que foi rejeitado e carregar tabelas limpas cujas restrições impedem que os problemas voltem.

## Tarefas

1. Execute o script inicial, que cria e carrega import_customers e import_orders.
2. Encontre emails duplicados depois de remover espaços e converter para minúsculas, clientes sem email e pedidos cujo cliente não existe.
3. Normalize os emails, aponte cada pedido para a primeira cópia do seu cliente e apague as demais cópias.
4. Registre em import_rejects os clientes sem email e os pedidos sem cliente, e depois remova-os do staging.
5. Crie clean_customers e clean_orders com restrições que rejeitam emails ausentes, duplicados ou não normalizados e pedidos sem cliente, e carregue-as a partir do staging.

## Resultados esperados

Script inicial:

```sql
DROP TABLE IF EXISTS clean_orders;
DROP TABLE IF EXISTS clean_customers;
DROP TABLE IF EXISTS import_rejects;
DROP TABLE IF EXISTS import_orders;
DROP TABLE IF EXISTS import_customers;
CREATE TABLE import_customers (raw_id INTEGER PRIMARY KEY, name TEXT, email TEXT);
CREATE TABLE import_orders (raw_order_id INTEGER PRIMARY KEY, raw_customer_id INTEGER, total_cents INTEGER);
INSERT INTO import_customers (raw_id, name, email) VALUES (1, 'Iris Sample', ' iris@example.com'), (2, 'Iris Sample', 'IRIS@example.com'), (3, 'Jonas Demo', 'jonas@example.com'), (4, 'Kai Test', NULL), (5, 'Lia Mock', 'lia@example.com '), (6, 'Lia Mock', 'lia@example.com');
INSERT INTO import_orders (raw_order_id, raw_customer_id, total_cents) VALUES (1, 1, 1500), (2, 3, 2300), (3, 9, 700), (4, 5, 1200), (5, 2, 800);
```

O que as verificações da tarefa 2 encontram:

```sql
SELECT lower(trim(email)) AS normalized_email, COUNT(*) AS copies FROM import_customers WHERE email IS NOT NULL GROUP BY lower(trim(email)) HAVING COUNT(*) > 1 ORDER BY normalized_email;
SELECT raw_id, name FROM import_customers WHERE email IS NULL OR trim(email) = '' ORDER BY raw_id;
SELECT o.raw_order_id, o.raw_customer_id FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id) ORDER BY o.raw_order_id;
```

```text
iris@example.com | 2
lia@example.com | 2

4 | Kai Test

3 | 9
```

Depois da limpeza:

```sql
SELECT customer_id, name, email FROM clean_customers ORDER BY customer_id;
SELECT order_id, customer_id, total_cents FROM clean_orders ORDER BY order_id;
SELECT source, raw_id, reason FROM import_rejects ORDER BY source, raw_id;
INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', 'Mo@example.com');
INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', '');
```

```text
1 | Iris Sample | iris@example.com
3 | Jonas Demo | jonas@example.com
5 | Lia Mock | lia@example.com

1 | 1 | 1500
2 | 3 | 2300
4 | 5 | 1200
5 | 1 | 800

customer | 4 | missing email
order | 3 | unknown customer
```

## Validação

A limpeza é aprovada quando as tabelas limpas contêm exatamente as linhas acima, a tabela de rejeitados explica cada linha que ficou de fora e os dois últimos comandos falham: Mo@example.com não está em minúsculas, e um email vazio conta como ausente. Nenhum pedido pode se perder em silêncio: o pedido 5 pertencia à segunda cópia da Iris e agora aponta para o cliente 1.

## Solução de referência

Tente as tarefas antes de ler isto. Execute depois do script inicial:

```sql
CREATE TABLE import_rejects (source TEXT NOT NULL, raw_id INTEGER NOT NULL, reason TEXT NOT NULL);
UPDATE import_customers SET email = lower(trim(email)) WHERE email IS NOT NULL;
UPDATE import_orders SET raw_customer_id = (SELECT MIN(k.raw_id) FROM import_customers AS c JOIN import_customers AS k ON k.email = c.email WHERE c.raw_id = import_orders.raw_customer_id) WHERE raw_customer_id IN (SELECT raw_id FROM import_customers WHERE email IS NOT NULL);
DELETE FROM import_customers WHERE raw_id > (SELECT MIN(k.raw_id) FROM import_customers AS k WHERE k.email = import_customers.email);
INSERT INTO import_rejects (source, raw_id, reason) SELECT 'customer', raw_id, 'missing email' FROM import_customers WHERE email IS NULL OR email = '';
INSERT INTO import_rejects (source, raw_id, reason) SELECT 'order', o.raw_order_id, 'unknown customer' FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id);
DELETE FROM import_orders WHERE raw_order_id IN (SELECT raw_id FROM import_rejects WHERE source = 'order');
DELETE FROM import_customers WHERE raw_id IN (SELECT raw_id FROM import_rejects WHERE source = 'customer');
CREATE TABLE clean_customers (customer_id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE CHECK (email <> '' AND email = lower(trim(email))));
CREATE TABLE clean_orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES clean_customers (customer_id), total_cents INTEGER NOT NULL CHECK (total_cents >= 0));
INSERT INTO clean_customers (customer_id, name, email) SELECT raw_id, name, email FROM import_customers;
INSERT INTO clean_orders (order_id, customer_id, total_cents) SELECT raw_order_id, raw_customer_id, total_cents FROM import_orders;
```

## Rubrica

- Detecção, 25%: as três verificações encontram todos os problemas e nada além deles.
- Correção, 35%: as tabelas limpas batem exatamente, e o pedido 5 é remapeado em vez de apagado.
- Rastreabilidade, 20%: cada linha rejeitada é registrada com um motivo.
- Prevenção, 20%: as restrições das tabelas limpas rejeitam os mesmos problemas em cargas futuras.

## Segurança

Trabalhe apenas no seu banco de prática descartável. O projeto usa apenas as próprias tabelas de staging e limpas, removidas antes, com pessoas fictícias e domínios de exemplo reservados.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Relatórios de vendas e estoque](../sales-stock-reports/README.pt-BR.md) · [Próximo: Processamento de pedidos com transações](../order-processing-transactions/README.pt-BR.md)
