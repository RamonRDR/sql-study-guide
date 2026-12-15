# Módulo sqlite3 do Python (opcional)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conectar, consultar e gerenciar transações com o módulo sqlite3 do Python

## Pré-requisitos

[Consultas parametrizadas](../parameterized-queries/README.pt-BR.md) · [Transações e ACID](../../m07/transactions/README.pt-BR.md).

## Conceitos

O Python já vem com o módulo sqlite3, então um programa pode usar o banco de prática sem instalar nada. sqlite3.connect abre um arquivo e retorna uma conexão; execute roda um comando e retorna um cursor; fetchone, fetchmany e fetchall leem linhas como tuplas, e o cursor também pode ser usado diretamente num laço for. Definir row_factory como sqlite3.Row permite ler as linhas pelo nome da coluna. executemany roda um comando para cada conjunto de parâmetros.

Por padrão, o módulo abre uma transação implicitamente antes de INSERT, UPDATE e DELETE, e nada é salvo até o commit. Usar a conexão num bloco with faz o commit quando o bloco termina normalmente e o rollback quando uma exceção sai dele, o que dá o comportamento atômico da lição de transações com pouquíssimo código. O bloco with não fecha a conexão; chame close quando terminar. O Python 3.12 acrescentou o atributo autocommit para um controle mais fino, mas o comportamento padrão mostrado aqui funciona em todas as versões suportadas.

As chaves estrangeiras vêm desligadas em cada nova conexão SQLite; um programa que depende delas precisa executar PRAGMA foreign_keys = ON depois de conectar, exatamente como no shell de linha de comando.

## Exemplos

Execute estes programas na pasta que contém inventory-practice.db. Ler linhas pelo nome da coluna:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
connection.row_factory = sqlite3.Row
cursor = connection.execute(
    "SELECT sku, unit_price_cents FROM products WHERE category_id = ? ORDER BY sku",
    (3,),
)
for row in cursor:
    print(row["sku"], row["unit_price_cents"])
connection.close()
```

```text
OFF-001 450
OFF-002 790
OFF-003 2490
```

Ler linhas em etapas:

```python
import sqlite3

connection = sqlite3.connect("inventory-practice.db")
cursor = connection.execute("SELECT sku FROM products WHERE active = ? ORDER BY sku", (1,))
print(cursor.fetchone())
print(cursor.fetchmany(2))
print(len(cursor.fetchall()), "more")
connection.close()
```

```text
('CAB-001',)
[('CAB-002',), ('CAB-003',)]
8 more
```

Uma transferência cuja segunda movimentação aponta para um depósito inexistente:

```python
import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 9, "2026-02-01", 5, "adjustment"),
]
try:
    with connection:
        connection.executemany(INSERT_MOVEMENT, transfer)
except sqlite3.IntegrityError as error:
    print("rolled back:", error)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
```

```text
rolled back: FOREIGN KEY constraint failed
20 movements
```

A mesma transferência com um depósito válido:

```python
import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 2, "2026-02-01", 5, "adjustment"),
]
with connection:
    connection.executemany(INSERT_MOVEMENT, transfer)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
```

```text
22 movements
```

## Resultados esperados

O primeiro programa imprime os três produtos de escritório com seus preços. O segundo imprime CAB-001 como tupla, depois CAB-002 e CAB-003, e então 8 more para os produtos ativos restantes. A transferência que falha imprime rolled back: FOREIGN KEY constraint failed e 20 movements, porque o bloco with desfez também a primeira movimentação. A transferência válida confirma as duas movimentações, e a contagem passa a 22.

## Erros comuns

Esquecer o commit, ou o bloco with, e perder as alterações quando o programa termina. Esperar que o bloco with feche a conexão. Deixar as chaves estrangeiras desligadas. Montar SQL com formatação de strings em vez de placeholders.

## Segurança

O último programa altera inventory-practice.db. Recarregue o dataset depois ou trabalhe numa cópia do arquivo.

## Atividade guiada

Escreva um programa que aumente o preço de um produto escolhido pelo SKU, usando um placeholder e um bloco with, imprima o número de linhas alteradas a partir do rowcount do cursor e depois imprima o novo preço.

## Resumo

O módulo sqlite3 conecta, consulta com placeholders e envolve alterações em transações com um bloco with, usando apenas a biblioteca padrão.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Consultas parametrizadas](../parameterized-queries/README.pt-BR.md) · [Próxima: Scripts com psql](../psql-scripting/README.pt-BR.md)
