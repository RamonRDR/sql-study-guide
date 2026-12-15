# Consultas parametrizadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar placeholders e parâmetros vinculados no código da aplicação

## Pré-requisitos

[SQL injection](../sql-injection/README.pt-BR.md).

## Conceitos

Uma consulta parametrizada envia o texto SQL e os valores separadamente. O comando contém placeholders, e o driver passa cada valor ao banco como dado, que nunca é interpretado como SQL. O que quer que a entrada contenha, aspas incluídas, ela só pode ser comparada, inserida ou retornada como valor.

A sintaxe dos placeholders depende do driver. O módulo sqlite3 do Python aceita o ponto de interrogação, com os valores numa tupla, e placeholders nomeados como :email, com os valores num dicionário. O próprio PostgreSQL numera os parâmetros como $1, $2 e assim por diante; o comando PREPARE cria um prepared statement no servidor, que o EXECUTE roda com valores. Drivers de outras linguagens usam formas parecidas.

Parâmetros representam apenas valores. Nomes de tabelas e colunas, direções de ordenação e palavras-chave não podem ser parâmetros. Quando o usuário escolhe um desses, como a coluna de ordenação de um relatório, mapeie a escolha para um identificador fixo por meio de uma allowlist e rejeite todo o resto.

## Exemplos

Um placeholder de interrogação com um email real e com o payload de injection:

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

Placeholders nomeados com valores vindos de um dicionário:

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

Uma allowlist para um nome de coluna, que não pode ser parâmetro:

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

Prepared statements no servidor PostgreSQL:

```sql
-- PostgreSQL
DEALLOCATE ALL;
PREPARE customer_by_email (text) AS SELECT customer_id, name FROM customers WHERE email = $1;
EXECUTE customer_by_email ('ana@example.com');
EXECUTE customer_by_email (''' OR ''1'' = ''1');
EXECUTE customer_by_email ('ana@example.com', 2);
DEALLOCATE customer_by_email;
```

## Resultados esperados

Com o placeholder, o email real retorna a linha da Ana e o payload retorna uma lista vazia, porque nenhum email é igual àquele texto. A consulta nomeada retorna OFF-001 e OFF-002, os produtos de escritório de até 800 centavos. A allowlist ordena os produtos de escritório pelo preço e rejeita a chave desconhecida com um KeyError antes de montar qualquer SQL. No PostgreSQL, o EXECUTE retorna 1 Ana Example para o email real, nenhuma linha para o payload e falha com wrong number of parameters for prepared statement quando recebe dois valores.

## Erros comuns

Colocar aspas em volta de um placeholder, o que o transforma num ponto de interrogação literal. Formatar um valor no SQL e também passar parâmetros. Tentar vincular um nome de tabela ou coluna. Esquecer a vírgula final de uma tupla de um elemento, como em (email,).

## Segurança

Os exemplos apenas leem dados. DEALLOCATE ALL remove todos os prepared statements da sessão atual; execute-o só na sua própria sessão de prática.

## Atividade guiada

Reescreva o programa vulnerável da lição anterior com um placeholder nomeado, execute-o com as duas entradas e acrescente uma segunda entrada à allowlist para que os produtos de escritório também possam ser ordenados pelo nome.

## Resumo

Envie valores como parâmetros e escolha identificadores numa allowlist; nunca monte texto SQL a partir da entrada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: SQL injection](../sql-injection/README.pt-BR.md) · [Próxima: Módulo sqlite3 do Python (opcional)](../python-sqlite3/README.pt-BR.md)
