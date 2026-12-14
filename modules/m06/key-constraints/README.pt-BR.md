# Declarando chaves primárias e estrangeiras

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar chaves e ações ON DELETE/ON UPDATE, habilitando a verificação de chaves estrangeiras no SQLite

## Pré-requisitos

[Chaves primárias](../../m01/primary-keys/README.pt-BR.md), [Chaves estrangeiras e relacionamentos](../../m01/foreign-keys/README.pt-BR.md) e [Restrições UNIQUE e CHECK](../unique-and-check/README.pt-BR.md).

## Conceitos

Uma PRIMARY KEY identifica cada linha: suas colunas são únicas e, na prática, obrigatórias. Uma chave pode combinar várias colunas, como um pedido e um número de linha. Uma FOREIGN KEY, escrita com REFERENCES, exige que cada valor exista na chave referenciada de outra tabela.

ON DELETE e ON UPDATE escolhem o que acontece com as linhas filhas quando a linha pai muda. NO ACTION, o padrão, e RESTRICT rejeitam a mudança enquanto existirem filhas. CASCADE apaga ou atualiza as filhas também. SET NULL e SET DEFAULT redefinem a coluna da filha.

O SQLite interpreta chaves estrangeiras, mas só as aplica depois de PRAGMA foreign_keys = ON, que vale para a conexão atual e precisa ser executado a cada conexão. Os testes de fumaça rodam com ela ativada; confira a sua com PRAGMA foreign_keys, que devolve 1 quando a aplicação está ligada. No SQLite, uma chave estrangeira precisa referenciar uma tabela do mesmo banco, então as tabelas temporárias desta lição referenciam umas às outras, nunca as tabelas do dataset. O PostgreSQL sempre aplica chaves estrangeiras.

## Exemplos

Só no SQLite, ligue a aplicação e confira:

```sql
PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;
```

Uma tabela pai e uma tabela filha com chave composta e ON DELETE CASCADE:

```sql
DROP TABLE IF EXISTS draft_payments;
DROP TABLE IF EXISTS draft_lines;
DROP TABLE IF EXISTS draft_orders;
CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL);
CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id) ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no));
INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'), (2, 1, 'STO-001');
```

Uma chave composta duplicada e uma linha para um pedido que não existe:

```sql
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 2, 'TOL-001');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (3, 1, 'CAB-002');
```

Apagar um pai se propaga para suas linhas:

```sql
DELETE FROM draft_orders WHERE draft_order_id = 1;
SELECT draft_order_id, line_no, sku FROM draft_lines ORDER BY draft_order_id, line_no;
```

Uma tabela de pagamentos com a ação padrão bloqueia a exclusão do seu pedido (execute a preparação de novo antes):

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
DELETE FROM draft_orders WHERE draft_order_id = 2;
```

## Resultados esperados

PRAGMA foreign_keys devolve 1. A linha duplicada (1, 2) falha: o SQLite informa UNIQUE constraint failed: draft_lines.draft_order_id, draft_lines.line_no e o PostgreSQL informa duplicate key value violates unique constraint. A linha do pedido 3 falha com FOREIGN KEY constraint failed no SQLite e violates foreign key constraint no PostgreSQL. Depois de apagar o pedido 1, resta só a linha (2, 1, STO-001). Apagar o pedido 2 enquanto um pagamento o referencia falha com os mesmos erros de chave estrangeira.

## Erros comuns

Esquecer PRAGMA foreign_keys = ON no SQLite e acreditar que as chaves estão sendo aplicadas. Usar CASCADE onde o histórico precisa ser mantido. Referenciar uma coluna que não é chave primária nem única. Apagar e recriar tabelas na ordem errada, pais antes de filhas.

## Segurança

CASCADE apaga linhas que você não nomeou. Use-o só quando as linhas filhas não fazem sentido sem o pai, e teste antes em uma cópia descartável. Nesta lição ele toca apenas tabelas temporárias.

## Atividade guiada

Mude draft_lines para que apagar um pedido defina draft_order_id como NULL em vez de propagar, e explique por que isso conflita com a chave primária composta. Depois projete uma tabela draft_shipments que referencia draft_orders com ON DELETE RESTRICT.

## Resumo

Chaves primárias identificam linhas e chaves estrangeiras protegem referências; ON DELETE escolhe entre bloquear e propagar mudanças, e o SQLite só aplica chaves estrangeiras com PRAGMA foreign_keys = ON.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Restrições UNIQUE e CHECK](../unique-and-check/README.pt-BR.md) · [Próxima: ALTER TABLE](../alter-table/README.pt-BR.md)
