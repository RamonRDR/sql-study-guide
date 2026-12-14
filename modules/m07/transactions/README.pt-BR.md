# Transações e ACID

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agrupar comandos com BEGIN, COMMIT e ROLLBACK e explicar ACID

## Pré-requisitos

[DELETE](../delete/README.pt-BR.md).

## Conceitos

Uma transação agrupa comandos em uma unidade. BEGIN a inicia, COMMIT torna todas as suas mudanças permanentes e ROLLBACK descarta todas elas. Fora de uma transação explícita, cada comando roda na sua própria.

ACID nomeia as garantias. Atomicidade: todas as mudanças de uma transação acontecem ou nenhuma acontece. Consistência: as restrições valem quando ela confirma. Isolamento: transações concorrentes não veem o trabalho inacabado umas das outras. Durabilidade: mudanças confirmadas sobrevivem a uma queda.

Uma transferência de estoque precisa de duas linhas, uma saindo de um armazém e outra chegando em outro; com uma transação, ninguém vê só metade. Quando um comando falha dentro de uma transação, os motores diferem. O PostgreSQL marca a transação inteira como falha e rejeita todo comando seguinte com current transaction is aborted até você executar ROLLBACK. O SQLite desfaz só o comando que falhou, mantém a transação aberta com as mudanças anteriores e deixa a decisão com você.

## Exemplos

O estoque do produto 1 por armazém:

```sql
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
```

Uma transferência dentro de uma transação, conferida e depois desfeita:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
```

Uma transferência cuja segunda linha cita um armazém que não existe:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
```

## Resultados esperados

O produto 1 tem 48 unidades, todas no armazém 1. Dentro da transação a transferência mostra 43 no armazém 1 e 5 no armazém 2; depois do ROLLBACK a consulta devolve 48 de novo. Na transferência que falha, o segundo INSERT falha com erro de chave estrangeira. O SQLite então ainda mostra 43 no armazém 1, porque o primeiro INSERT continua na transação aberta. O PostgreSQL rejeita o SELECT com current transaction is aborted, commands ignored until end of transaction block. Nos dois, ROLLBACK restaura 48.

## Erros comuns

Supor que comandos separados formam uma unidade sem BEGIN. Executar COMMIT no SQLite depois de um erro sem conferir o que ficou. Continuar enviando comandos a uma transação abortada do PostgreSQL. Deixar uma transação aberta.

## Segurança

Mantenha transações curtas e termine cada uma com COMMIT ou ROLLBACK. Os exemplos desfazem, então o dataset não muda.

## Atividade guiada

Escreva uma transação que cancela o pedido 6: mude seu status e devolva seus itens como movimentações de entrada. Confira o resultado dentro da transação e desfaça. Explique o que ficaria em cada motor se um comando falhasse.

## Resumo

BEGIN, COMMIT e ROLLBACK fazem de vários comandos uma unidade atômica; depois de um erro, o PostgreSQL aborta a transação enquanto o SQLite a mantém aberta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: RETURNING](../returning/README.pt-BR.md) · [Próxima: Savepoints e recuperação de erros](../savepoints/README.pt-BR.md)
