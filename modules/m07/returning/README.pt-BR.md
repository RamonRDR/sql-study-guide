# RETURNING

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Retornar linhas modificadas com RETURNING

## Pré-requisitos

[UPSERT com ON CONFLICT](../upsert/README.pt-BR.md).

## Conceitos

RETURNING faz INSERT, UPDATE e DELETE devolverem as linhas que mudaram, como uma consulta faria. Ele mostra chaves geradas e defaults logo depois de um insert, os novos valores depois de um update e as linhas removidas depois de um delete, sem uma segunda consulta e sem adivinhar quais linhas foram afetadas. O SQLite o suporta desde a versão 3.35.

Dois limites importam. A ordem das linhas devolvidas não é garantida, então não dependa dela quando várias linhas mudam. No PostgreSQL, um comando que modifica dados com RETURNING pode ser uma common table expression cujas linhas a consulta principal lê; o SQLite não permite DELETE, INSERT ou UPDATE dentro de uma CTE.

## Exemplos

Insert, update e delete com RETURNING, depois ROLLBACK:

```sql
BEGIN;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'CAB-004', 'USB-C cable 3 m', 1, 2, 1990) RETURNING product_id, sku, active;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE sku = 'OFF-001' RETURNING sku, unit_price_cents;
DELETE FROM stock_movements WHERE movement_id = 20 RETURNING movement_id, product_id, quantity;
ROLLBACK;
```

Um upsert que devolve a linha final:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand RETURNING product_id, on_hand;
```

Só no PostgreSQL, conte com uma CTE as linhas que um DELETE removeu. O SQLite informa erro de sintaxe:

```sql
BEGIN;
WITH removed AS (DELETE FROM stock_movements WHERE reason = 'adjustment' RETURNING product_id) SELECT COUNT(*) AS removed_rows FROM removed;
ROLLBACK;
```

## Resultados esperados

O insert devolve 13, CAB-004 e active 1. O update devolve OFF-001 com 500. O delete devolve a movimentação 20 do produto 6 com quantidade 8. O upsert devolve o produto 1 com 50. O PostgreSQL conta 1 ajuste removido; o SQLite informa erro de sintaxe.

## Erros comuns

Esperar as linhas de RETURNING em uma ordem específica. Executar um segundo SELECT para achar uma chave gerada em vez de devolvê-la. Usar uma CTE que modifica dados no SQLite.

## Segurança

RETURNING não muda o que o comando faz; a mudança acontece do mesmo jeito. Mantenha estes exemplos dentro de transações desfeitas.

## Atividade guiada

Dentro de uma transação, apague todas as movimentações de venda do armazém 2 com RETURNING e use as linhas devolvidas para dizer quais produtos foram afetados. Depois desfaça.

## Resumo

RETURNING mostra as linhas que uma modificação mudou; a ordem não é garantida, e só o PostgreSQL deixa uma modificação alimentar uma CTE.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: UPSERT com ON CONFLICT](../upsert/README.pt-BR.md) · [Próxima: Transações e ACID](../transactions/README.pt-BR.md)
