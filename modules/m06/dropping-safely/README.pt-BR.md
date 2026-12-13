# Removendo objetos com segurança

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar DROP com IF EXISTS em bancos descartáveis e explicar efeitos irreversíveis

## Pré-requisitos

[ALTER TABLE](../alter-table/README.pt-BR.md) e [Declarando chaves primárias e estrangeiras](../key-constraints/README.pt-BR.md).

## Conceitos

DROP TABLE e DROP VIEW removem um objeto e, no caso de uma tabela, todas as suas linhas. Não há como desfazer fora de uma transação ou de um backup. IF EXISTS transforma um objeto ausente em uma operação sem efeito em vez de um erro, o que torna scripts de preparação reexecutáveis; sem ele, o comando falha.

As dependências são tratadas de formas diferentes. O PostgreSQL se recusa a apagar uma tabela da qual uma view ou uma chave estrangeira depende, a menos que você adicione CASCADE, que também apaga as views e restrições dependentes. O SQLite apaga a tabela e deixa as views dependentes para trás; elas falham na próxima consulta. Com chaves estrangeiras ligadas, o SQLite primeiro apaga todas as linhas da tabela removida, então uma linha filha que ainda a referencia com a ação padrão faz o DROP falhar.

Os dois motores suportam DDL transacional: um DROP dentro de BEGIN ainda pode ser desfeito com ROLLBACK. Use isso e liste exatamente o que você apaga.

## Exemplos

IF EXISTS contra uma tabela ausente e depois o mesmo DROP sem ele:

```sql
DROP TABLE IF EXISTS ghost_table;
DROP TABLE ghost_table;
```

Uma view sobre uma tabela de prática. O SQLite apaga a tabela e quebra a view; o PostgreSQL recusa o DROP:

```sql
DROP VIEW IF EXISTS draft_prices;
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
CREATE TEMP VIEW draft_prices AS SELECT sku, unit_price_cents FROM draft_products;
DROP TABLE draft_products;
SELECT sku FROM draft_prices;
```

Remova a view quebrada antes de continuar, para que as próximas aulas sigam funcionando na mesma conexão. No PostgreSQL a view ainda existe e também é removida:

```sql
DROP VIEW IF EXISTS draft_prices;
```

Só no PostgreSQL, CASCADE remove a view também (execute a preparação da view de novo antes):

```sql
DROP TABLE draft_products CASCADE;
SELECT COUNT(*) AS remaining_views FROM pg_views WHERE viewname = 'draft_prices';
```

Apagar um pai que pagamentos ainda referenciam:

```sql
DROP TABLE IF EXISTS draft_payments;
DROP TABLE IF EXISTS draft_lines;
DROP TABLE IF EXISTS draft_orders;
CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL);
CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id) ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no));
INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'), (2, 1, 'STO-001');
CREATE TEMP TABLE draft_payments (payment_id INTEGER PRIMARY KEY, draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id), amount_cents INTEGER NOT NULL);
INSERT INTO draft_payments (payment_id, draft_order_id, amount_cents) VALUES (1, 2, 5000);
DROP TABLE draft_orders;
```

## Resultados esperados

DROP TABLE IF EXISTS ghost_table termina sem saída. Sem IF EXISTS, o SQLite informa no such table: ghost_table e o PostgreSQL informa table "ghost_table" does not exist. O SQLite apaga draft_products e o SELECT seguinte em draft_prices falha com no such table; o PostgreSQL para no DROP com cannot drop table draft_products because other objects depend on it. Depois de DROP ... CASCADE, o PostgreSQL conta 0 views chamadas draft_prices. Apagar draft_orders falha nos dois motores: no SQLite com FOREIGN KEY constraint failed e no PostgreSQL com because other objects depend on it.

## Erros comuns

Executar DROP na conexão ou no banco errado. Usar CASCADE sem listar o que ele remove. Supor que o SQLite protege views dependentes. Contar com IF EXISTS para esconder um erro de digitação no nome da tabela.

## Segurança

Nunca pratique DROP em um banco que importa. Execute estes exemplos apenas em um banco descartável, mantenha um backup antes de qualquer DROP real e prefira BEGIN ... ROLLBACK enquanto confere o efeito.

## Atividade guiada

Dentro de BEGIN, apague draft_lines, confirme que a tabela sumiu e depois execute ROLLBACK e confirme que ela voltou. Explique por que isso funciona no PostgreSQL e no SQLite, mas não funcionaria em todo sistema de banco de dados.

## Resumo

DROP remove objetos e dados de forma irreversível fora de uma transação; IF EXISTS torna scripts reexecutáveis, e os motores tratam views dependentes e chaves estrangeiras de formas diferentes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: ALTER TABLE](../alter-table/README.pt-BR.md) · [Próxima: Views](../views/README.pt-BR.md)
