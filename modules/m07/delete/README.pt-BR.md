# DELETE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Remover linhas com segurança e distinguir DELETE, TRUNCATE e DROP

## Pré-requisitos

[UPDATE](../update/README.pt-BR.md) e [Removendo objetos com segurança](../../m06/dropping-safely/README.pt-BR.md).

## Conceitos

DELETE remove as linhas que atendem ao seu WHERE; sem WHERE, remove todas as linhas mas mantém a tabela. Chaves estrangeiras protegem referências: apagar um pai que linhas filhas ainda referenciam falha, a menos que a chave tenha sido declarada com uma ação como ON DELETE CASCADE. Para remover esse pai, apague antes as filhas, na mesma transação.

DELETE, TRUNCATE e DROP são diferentes. DELETE remove linhas uma a uma e pode ser filtrado. TRUNCATE, no PostgreSQL, esvazia tabelas inteiras de uma vez, muito mais rápido em tabelas grandes; ele recusa uma tabela que outras referenciam, a menos que você adicione CASCADE, e é transacional no PostgreSQL. O SQLite não tem TRUNCATE, mas otimiza um DELETE sem WHERE. DROP remove a própria tabela.

## Exemplos

Apague os ajustes e conte o que sobra:

```sql
BEGIN;
DELETE FROM stock_movements WHERE reason = 'adjustment';
SELECT reason, COUNT(*) AS movements FROM stock_movements GROUP BY reason ORDER BY reason;
ROLLBACK;
```

Um cliente que ainda tem pedidos:

```sql
DELETE FROM customers WHERE customer_id = 1;
```

Filhas primeiro, depois o pai:

```sql
BEGIN;
DELETE FROM order_items WHERE order_id = 4;
DELETE FROM orders WHERE order_id = 4;
SELECT COUNT(*) AS orders FROM orders;
ROLLBACK;
```

Esvazie uma tabela temporária de carga:

```sql
DROP TABLE IF EXISTS import_staging;
CREATE TEMP TABLE import_staging (line TEXT NOT NULL);
INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c');
DELETE FROM import_staging;
SELECT COUNT(*) AS staged FROM import_staging;
```

Só no PostgreSQL, TRUNCATE na tabela de carga. O SQLite informa erro de sintaxe:

```sql
DROP TABLE IF EXISTS import_staging;
CREATE TEMP TABLE import_staging (line TEXT NOT NULL);
INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c');
TRUNCATE import_staging;
```

Só no PostgreSQL, TRUNCATE em uma tabela referenciada, dentro de uma transação:

```sql
BEGIN;
TRUNCATE customers;
ROLLBACK;
```

## Resultados esperados

Depois de apagar os ajustes, restam 12 entradas e 7 vendas. Apagar o cliente 1 falha com FOREIGN KEY constraint failed ou violates foreign key constraint. Apagar os itens do pedido 4 e depois o pedido 4 deixa 5 pedidos. A tabela de carga fica vazia depois do DELETE. O PostgreSQL a esvazia com TRUNCATE, e o SQLite informa near "TRUNCATE": syntax error. TRUNCATE customers falha com cannot truncate a table referenced in a foreign key constraint.

## Erros comuns

Executar DELETE sem WHERE. Apagar pais antes das filhas. Usar CASCADE para fazer um erro sumir. Esperar TRUNCATE no SQLite.

## Segurança

DELETE é permanente depois do COMMIT. Visualize com SELECT, apague dentro de uma transação, confira o que sobrou e mantenha backup de qualquer banco que importa. Estes exemplos desfazem ou tocam só uma tabela temporária.

## Atividade guiada

Dentro de uma transação, apague as movimentações de estoque do produto inativo TOL-003 e depois o próprio produto. Explique por que a ordem importa, confira as contagens e desfaça.

## Resumo

DELETE remove linhas selecionadas e respeita chaves estrangeiras; TRUNCATE esvazia tabelas inteiras no PostgreSQL, e DROP remove a tabela.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: UPDATE](../update/README.pt-BR.md) · [Próxima: UPSERT com ON CONFLICT](../upsert/README.pt-BR.md)
