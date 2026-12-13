# NOT NULL e DEFAULT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Garantir valores obrigatórios e padrões adequados

## Pré-requisitos

[CREATE TABLE](../create-table/README.pt-BR.md) e [NULL e lógica de três valores](../../m01/null-semantics/README.pt-BR.md).

## Conceitos

NOT NULL torna uma coluna obrigatória: todo INSERT ou UPDATE que a deixaria vazia falha. Declare-o em toda coluna cuja ausência tornaria a linha sem sentido, como o nome ou o preço de um produto.

DEFAULT preenche uma coluna apenas quando o INSERT não a menciona. Um NULL explícito continua sendo um valor que o comando pediu, então o default não é aplicado: em uma coluna NOT NULL o comando falha, e em uma coluna que aceita nulos o NULL é gravado. O PostgreSQL também aceita a palavra-chave DEFAULT dentro de VALUES para pedir o default explicitamente; o SQLite não aceita, então omita a coluna nele.

Combine os dois em colunas como status: NOT NULL DEFAULT 'draft' torna o valor obrigatório e ainda permite que a maioria dos inserts o omita.

## Exemplos

Um nome ausente e um NULL explícito para uma coluna que tem default:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, unit_price_cents) VALUES (4, 'NEW-004', 990);
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status) VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, NULL);
```

A palavra-chave DEFAULT funciona no PostgreSQL e é erro de sintaxe no SQLite:

```sql
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status) VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, DEFAULT);
```

Uma coluna que aceita nulos e tem default:

```sql
DROP TABLE IF EXISTS draft_notes;
CREATE TEMP TABLE draft_notes (note_id INTEGER PRIMARY KEY, note TEXT DEFAULT 'none');
INSERT INTO draft_notes (note_id) VALUES (1);
INSERT INTO draft_notes (note_id, note) VALUES (2, NULL);
SELECT note_id, note FROM draft_notes ORDER BY note_id;
```

## Resultados esperados

O primeiro INSERT falha: o SQLite informa NOT NULL constraint failed: draft_products.name e o PostgreSQL informa null value in column "name". O segundo falha da mesma forma para status, embora status tenha default. A palavra-chave DEFAULT insere uma linha com status draft no PostgreSQL; o SQLite informa near "DEFAULT": syntax error. Em draft_notes, a linha 1 recebeu o default none e a linha 2 manteve o NULL explícito.

## Erros comuns

Esperar que um default substitua um NULL explícito. Adicionar DEFAULT sem NOT NULL e depois encontrar valores NULL mesmo assim. Usar a palavra-chave DEFAULT em um script que também precisa rodar no SQLite. Usar uma string vazia como marcador em vez de declarar a regra.

## Segurança

Falhas de restrição deixam a tabela inalterada, então os exemplos que falham podem ser repetidos com segurança. Tudo acontece em tabelas temporárias.

## Atividade guiada

Adicione uma tabela temporária draft_reviews com uma nota obrigatória e um comentário opcional com default 'no comment'. Insira uma linha que omite o comentário e outra que o define como NULL, e explique os dois resultados.

## Resumo

NOT NULL torna um valor obrigatório; DEFAULT só se aplica quando a coluna é omitida, nunca a um NULL explícito.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: CREATE TABLE](../create-table/README.pt-BR.md) · [Próxima: Restrições UNIQUE e CHECK](../unique-and-check/README.pt-BR.md)
