# Processamento de pedidos com transações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Processar pedidos de forma atômica, baixando o estoque e revertendo em caso de falha

## Pré-requisitos

[Savepoints e recuperação de erros](../../modules/m07/savepoints/README.pt-BR.md) · [RETURNING](../../modules/m07/returning/README.pt-BR.md).

## Cenário

A loja precisa aceitar pedidos sem nunca vender um estoque que não tem. Um pedido insere uma linha em orders, os seus itens, uma movimentação de estoque e uma baixa em stock_levels, uma tabela que guarda o estoque atual com um CHECK que impede que ele fique abaixo de zero. Ou tudo isso acontece, ou nada acontece.

## Tarefas

1. Crie stock_levels a partir das movimentações de estoque, com um CHECK que impede on_hand negativo.
2. Numa transação, crie o pedido 7 do cliente 5 com três pacotes de sticky notes OFF-001, baixe o estoque com UPDATE ... RETURNING para ver o novo nível, registre a movimentação de venda e confirme.
3. Em outra transação, tente o pedido 8 com vinte cabos HDMI CAB-003, mais do que os 19 em estoque, e desfaça quando a atualização do estoque falhar.
4. Verifique que o pedido 7 existe com o seu total, que o pedido 8 não deixou rastro e que stock_levels continua de acordo com as movimentações.

## Resultados esperados

Script inicial:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TABLE stock_levels (product_id INTEGER PRIMARY KEY REFERENCES products (product_id), on_hand INTEGER NOT NULL CHECK (on_hand >= 0));
INSERT INTO stock_levels (product_id, on_hand) SELECT p.product_id, COALESCE(SUM(m.quantity), 0) FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id;
```

O pedido bem-sucedido:

```sql
BEGIN;
INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (7, 5, '2026-02-02', 'pending');
INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) SELECT 7, product_id, 3, unit_price_cents FROM products WHERE sku = 'OFF-001';
UPDATE stock_levels SET on_hand = on_hand - 3 WHERE product_id = (SELECT product_id FROM products WHERE sku = 'OFF-001') RETURNING product_id, on_hand;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 7, 1, '2026-02-02', -3, 'sale');
COMMIT;
```

O pedido que precisa falhar:

```sql
BEGIN;
INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (8, 5, '2026-02-03', 'pending');
INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) SELECT 8, product_id, 20, unit_price_cents FROM products WHERE sku = 'CAB-003';
UPDATE stock_levels SET on_hand = on_hand - 20 WHERE product_id = (SELECT product_id FROM products WHERE sku = 'CAB-003') RETURNING product_id, on_hand;
ROLLBACK;
```

As verificações depois das duas transações:

```sql
SELECT o.order_id, o.status, SUM(oi.quantity * oi.unit_price_cents) AS total_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.order_id IN (7, 8) GROUP BY o.order_id, o.status ORDER BY o.order_id;
SELECT s.product_id, s.on_hand, (SELECT SUM(m.quantity) FROM stock_movements AS m WHERE m.product_id = s.product_id) AS from_movements FROM stock_levels AS s WHERE s.product_id IN (3, 7) ORDER BY s.product_id;
```

```text
7 | pending | 1350

3 | 19 | 19
7 | 92 | 92
```

## Validação

O UPDATE do pedido 7 retorna o produto 7 com 92 unidades restantes. O UPDATE do pedido 8 falha com CHECK constraint failed no SQLite e com violates check constraint stock_levels_on_hand_check no PostgreSQL, e depois do ROLLBACK o pedido, o seu item e a mudança de estoque desaparecem. As verificações retornam apenas o pedido 7, com total de 1350 centavos, e stock_levels bate com as movimentações para os dois produtos. No psql, execute a transação que falha com ON_ERROR_STOP desligado, para que o ROLLBACK ainda seja executado.

## Solução de referência

O script inicial e as duas transações acima são a solução de referência. Como extensão, reescreva o pedido para que a verificação de estoque aconteça antes de qualquer insert, e compare qual versão é mais fácil de manter correta quando vários pedidos chegam ao mesmo tempo.

## Rubrica

- Atomicidade, 40%: o pedido que falha não deixa pedido, item nem mudança de estoque.
- Correção, 30%: o pedido 7 e os dois níveis de estoque batem exatamente.
- Evidência, 20%: RETURNING e as verificações finais mostram o efeito de cada passo.
- Explicação, 10%: você sabe explicar onde SQLite e PostgreSQL se comportam de forma diferente depois do erro.

## Segurança

Trabalhe apenas no seu banco de prática descartável. O pedido bem-sucedido altera orders, order_items e stock_movements. Para recomeçar, remova primeiro stock_levels, porque a sua chave estrangeira impediria o schema.sql de remover products, e depois recarregue schema.sql e seed.sql:

```sql
DROP TABLE IF EXISTS stock_levels;
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Limpeza e validação de dados](../data-cleanup-validation/README.pt-BR.md) · [Próximo: Análises com window functions](../window-analytics/README.pt-BR.md)
