# Camada segura de acesso a dados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir uma camada de acesso a dados parametrizada com roles de menor privilégio

## Pré-requisitos

[Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md) · [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md).

## Cenário

Uma aplicação precisa buscar clientes, listar produtos e registrar vendas sem nunca se expor a SQL injection nem ter mais privilégios do que o necessário. Você vai escrever um pequeno módulo de acesso a dados em Python, só com a biblioteca padrão, testá-lo contra tentativas de injection e desenhar roles no PostgreSQL que dão às partes de relatório e de escrita da aplicação apenas o que elas precisam.

## Tarefas

1. Escreva inventory_access.py com uma conexão somente leitura, uma conexão de escrita com chaves estrangeiras ligadas, uma busca de cliente com placeholder, uma lista de produtos cuja coluna de ordenação vem de uma allowlist e um registrador de vendas que valida a entrada e usa uma transação.
2. Escreva access_demo.py para exercitar o módulo com entrada normal, um payload de injection, chaves de ordenação não suportadas, uma escrita pela conexão somente leitura e uma venda com um depósito inexistente.
3. No PostgreSQL, crie inventory_app_reader e inventory_app_writer, conceda a cada uma apenas o que ela precisa e teste-as com SET ROLE dentro de uma transação desfeita no final.

## Resultados esperados

Execute a demo na pasta que contém inventory-practice.db e os dois arquivos:

```sh
python3 access_demo.py
```

```text
(1, 'Ana Example')
None
[('OFF-001', 450), ('OFF-002', 790), ('OFF-003', 2490)]
rejected: unsupported sort key: 'name'
rejected: unsupported sort key: 'sku; DROP TABLE products'
reader refused: attempt to write a readonly database
writer refused: FOREIGN KEY constraint failed
46
```

As roles do PostgreSQL, testadas no psql, que por padrão continua depois de erros:

```sql
-- PostgreSQL
BEGIN;
CREATE ROLE inventory_app_reader NOLOGIN;
CREATE ROLE inventory_app_writer NOLOGIN;
GRANT SELECT ON products, categories TO inventory_app_reader;
GRANT SELECT (customer_id, name, email) ON customers TO inventory_app_reader;
GRANT inventory_app_reader TO inventory_app_writer;
GRANT INSERT ON stock_movements TO inventory_app_writer;
GRANT inventory_app_writer TO CURRENT_USER;
SET ROLE inventory_app_reader;
SELECT customer_id, name FROM customers WHERE email = 'ana@example.com';
SAVEPOINT reader_checks;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-02', -2, 'sale');
ROLLBACK TO SAVEPOINT reader_checks;
SELECT * FROM orders;
ROLLBACK TO SAVEPOINT reader_checks;
RESET ROLE;
SET ROLE inventory_app_writer;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-02', -2, 'sale');
SELECT COUNT(*) AS products FROM products;
SAVEPOINT writer_checks;
DELETE FROM stock_movements WHERE movement_id = 21;
ROLLBACK TO SAVEPOINT writer_checks;
RESET ROLE;
ROLLBACK;
```

## Validação

O módulo é aprovado quando a demo imprime exatamente a saída acima: o payload não encontra cliente, chaves de ordenação não suportadas são rejeitadas antes de montar qualquer SQL, a conexão somente leitura se recusa a gravar, a venda com o depósito 9 é desfeita e o estoque do produto 1 termina em 46 depois da venda válida de 2 unidades. As roles são aprovadas quando a leitora encontra a Ana mas não pode inserir movimentações nem ler pedidos, a escritora insere uma movimentação e conta 12 produtos pela role leitora mas não pode apagar, e o ROLLBACK final remove as duas roles.

## Solução de referência

Tente as tarefas antes de ler isto. inventory_access.py:

```python
import sqlite3

SORT_COLUMNS = {"sku": "sku", "price": "unit_price_cents"}
INSERT_SALE = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, 'sale')"
)


def connect_reader(path):
    return sqlite3.connect("file:" + path + "?mode=ro", uri=True)


def connect_writer(path):
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def find_customer(connection, email):
    return connection.execute(
        "SELECT customer_id, name FROM customers WHERE email = ?", (email,)
    ).fetchone()


def list_products(connection, category_id, sort_key="sku"):
    if sort_key not in SORT_COLUMNS:
        raise ValueError("unsupported sort key: " + repr(sort_key))
    query = (
        "SELECT sku, unit_price_cents FROM products WHERE category_id = ? AND active = 1 ORDER BY "
        + SORT_COLUMNS[sort_key]
    )
    return connection.execute(query, (category_id,)).fetchall()


def record_sale(connection, movement_id, product_id, warehouse_id, moved_on, quantity):
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    with connection:
        connection.execute(INSERT_SALE, (movement_id, product_id, warehouse_id, moved_on, -quantity))
```

access_demo.py:

```python
import sqlite3

import inventory_access as access

reader = access.connect_reader("inventory-practice.db")
print(access.find_customer(reader, "ana@example.com"))
print(access.find_customer(reader, "' OR '1' = '1"))
print(access.list_products(reader, 3, "price"))
for bad_key in ("name", "sku; DROP TABLE products"):
    try:
        access.list_products(reader, 3, bad_key)
    except ValueError as error:
        print("rejected:", error)
try:
    access.record_sale(reader, 21, 1, 1, "2026-02-02", 1)
except sqlite3.OperationalError as error:
    print("reader refused:", error)
reader.close()

writer = access.connect_writer("inventory-practice.db")
access.record_sale(writer, 21, 1, 1, "2026-02-02", 2)
try:
    access.record_sale(writer, 22, 1, 9, "2026-02-02", 1)
except sqlite3.IntegrityError as error:
    print("writer refused:", error)
print(writer.execute("SELECT SUM(quantity) FROM stock_movements WHERE product_id = 1").fetchone()[0])
writer.close()
```

## Rubrica

- Proteção contra injection, 35%: todo valor é um parâmetro, e todo identificador vem de uma allowlist.
- Menor privilégio, 30%: a leitora não grava, a escritora não apaga, e as concessões são feitas a roles, não a pessoas.
- Transações e erros, 20%: escritas que falham não deixam rastro e geram erros claros.
- Testes, 15%: a demo cobre entrada normal, ataques e recusas.

## Segurança

Trabalhe apenas no seu banco de prática descartável. A demo registra uma venda em inventory-practice.db, então recarregue o dataset depois; as roles só existem dentro de uma transação desfeita. Nunca enfraqueça privilégios num servidor compartilhado.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Otimização de desempenho de consultas](../query-performance-tuning/README.pt-BR.md)
