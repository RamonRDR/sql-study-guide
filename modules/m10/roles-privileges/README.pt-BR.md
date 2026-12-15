# Roles e privilégios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar menor privilégio com roles, GRANT e REVOKE no PostgreSQL

## Pré-requisitos

[Scripts com psql](../psql-scripting/README.pt-BR.md).

## Conceitos

O PostgreSQL controla o acesso com roles. Uma role pode fazer login, ser dona de objetos e ter privilégios, e roles podem ser membros de outras roles, o que permite roles de grupo: conceda os privilégios uma vez a uma role como inventory_reader e depois conceda essa role às pessoas e aplicações que precisam dela. GRANT concede privilégios como SELECT, INSERT, UPDATE e DELETE em tabelas, e até em colunas específicas; REVOKE os retira. SET ROLE troca a sessão atual para uma role da qual você é membro, um jeito prático de testar privilégios, e RESET ROLE volta atrás.

Menor privilégio significa dar a cada role apenas o que ela precisa: uma ferramenta de relatórios lê, uma aplicação grava em poucas tabelas, e só as migrações alteram o schema. Se uma aplicação com privilégios só de leitura sofrer injection, o atacante lê o que essa role pode ler, mas não altera nem apaga dados. Privilégios de coluna podem esconder dados sensíveis, como emails, das roles que não precisam deles.

Criar roles exige o atributo CREATEROLE ou um superusuário. Roles pertencem ao servidor inteiro, não a um banco, mas CREATE ROLE é transacional; por isso o exemplo abaixo cria a role dentro de uma transação e desfaz tudo no final. O SQLite não tem roles: o acesso é controlado pelas permissões do arquivo, e uma aplicação que só lê pode abrir o arquivo em modo somente leitura.

## Exemplos

Uma role somente leitura com privilégios de coluna em customers, testada com SET ROLE dentro de uma transação desfeita no final. Execute no psql, que por padrão continua depois de erros:

```sql
-- PostgreSQL
BEGIN;
CREATE ROLE inventory_reader NOLOGIN;
GRANT SELECT ON products TO inventory_reader;
GRANT SELECT (customer_id, name) ON customers TO inventory_reader;
GRANT inventory_reader TO CURRENT_USER;
SET ROLE inventory_reader;
SELECT current_user;
SELECT COUNT(*) AS products FROM products;
SELECT customer_id, name FROM customers WHERE customer_id = 1;
SAVEPOINT before_denied;
SELECT email FROM customers WHERE customer_id = 1;
ROLLBACK TO SAVEPOINT before_denied;
UPDATE products SET unit_price_cents = 0 WHERE sku = 'CAB-001';
ROLLBACK TO SAVEPOINT before_denied;
RESET ROLE;
REVOKE SELECT ON products FROM inventory_reader;
SET ROLE inventory_reader;
SELECT COUNT(*) AS products FROM products;
ROLLBACK TO SAVEPOINT before_denied;
RESET ROLE;
ROLLBACK;
```

No SQLite, abra o arquivo somente para leitura:

```python
import sqlite3

connection = sqlite3.connect("file:inventory-practice.db?mode=ro", uri=True)
print(connection.execute("SELECT COUNT(*) FROM products").fetchone()[0])
try:
    connection.execute("UPDATE products SET unit_price_cents = 0 WHERE sku = 'CAB-001'")
except sqlite3.OperationalError as error:
    print("refused:", error)
connection.close()
```

```text
12
refused: attempt to write a readonly database
```

## Resultados esperados

Depois do SET ROLE, current_user é inventory_reader. A role conta 12 produtos e lê o id e o nome do cliente 1, mas selecionar email falha com permission denied for table customers, e o UPDATE falha com permission denied for table products. Depois do REVOKE, até contar produtos falha com permission denied for table products. O ROLLBACK final remove a role e todas as concessões. No SQLite, a conexão somente leitura conta 12 produtos e o UPDATE é recusado com attempt to write a readonly database.

## Erros comuns

Rodar aplicações como superusuário ou como dona das tabelas. Conceder privilégios a usuários individuais em vez de roles de grupo. Esquecer que um erro dentro de uma transação a aborta até um ROLLBACK TO SAVEPOINT. Achar que privilégios protegem arquivos SQLite, o que só o sistema operacional faz.

## Segurança

Execute o exemplo de roles apenas num servidor de prática onde você pode criar roles; mantenha o BEGIN e o ROLLBACK para que nada permaneça. Nunca enfraqueça privilégios num servidor compartilhado para fazer um exemplo funcionar.

## Atividade guiada

Estenda o exemplo com uma segunda role, inventory_writer, que pode fazer INSERT em stock_movements mas não alterar products. Teste os dois privilégios com SET ROLE e desfaça tudo no final.

## Resumo

Roles de grupo com apenas os privilégios necessários limitam o estrago de erros e ataques; o SQLite depende de permissões de arquivo e conexões somente leitura.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Scripts com psql](../psql-scripting/README.pt-BR.md) · [Próxima: Configurações de conexão e segredos](../connection-secrets/README.pt-BR.md)
