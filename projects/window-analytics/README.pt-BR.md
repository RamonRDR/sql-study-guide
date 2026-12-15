# Análises com window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir rankings, totais acumulados e comparações entre períodos para dados de estoque

## Pré-requisitos

[Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md) · [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md) · [LAG, LEAD e comparações entre períodos](../../modules/m05/lag-lead/README.pt-BR.md).

## Cenário

O gerente de vendas quer ver quais produtos lideram cada categoria, como a receita se acumula dia a dia, como evoluiu o estoque de um produto e a participação de cada cliente na receita, tudo sem perder as linhas de detalhe. Window functions respondem a cada pergunta com uma única consulta.

## Tarefas

1. Classifique os produtos de cada categoria pela receita dos pedidos que não estão cancelados.
2. Para cada data de pedido, mostre a receita do dia, o total acumulado e a variação em relação à data de pedido anterior.
3. Mostre o saldo de estoque do CAB-001 depois de cada movimentação.
4. Mostre a receita de cada cliente e a sua porcentagem do total, arredondada para uma casa decimal.

## Resultados esperados

Ranking de produtos:

```sql
WITH product_sales AS (SELECT p.category_id, p.sku, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE o.status <> 'cancelled' GROUP BY p.category_id, p.sku) SELECT category_id, sku, revenue_cents, RANK() OVER (PARTITION BY category_id ORDER BY revenue_cents DESC) AS category_rank FROM product_sales ORDER BY category_id, category_rank, sku;
```

```text
1 | CAB-001 | 3870 | 1
1 | CAB-003 | 2190 | 2
1 | CAB-002 | 1690 | 3
2 | TOL-001 | 3490 | 1
2 | TOL-002 | 2300 | 2
3 | OFF-003 | 4980 | 1
3 | OFF-002 | 2370 | 2
3 | OFF-001 | 2250 | 3
4 | STO-002 | 4140 | 1
4 | STO-003 | 1620 | 2
```

Receita diária, total acumulado e variação:

```sql
WITH daily AS (SELECT o.ordered_on, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.ordered_on) SELECT ordered_on, revenue_cents, SUM(revenue_cents) OVER (ORDER BY ordered_on ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_cents, revenue_cents - LAG(revenue_cents) OVER (ORDER BY ordered_on) AS change_cents FROM daily ORDER BY ordered_on;
```

```text
2026-01-05 | 4830 | 4830 | NULL
2026-01-07 | 8470 | 13300 | 3640
2026-01-12 | 3310 | 16610 | -5160
2026-01-20 | 6860 | 23470 | 3550
2026-01-28 | 5430 | 28900 | -1430
```

Saldo de estoque do produto 1:

```sql
SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id;
```

```text
1 | 2026-01-02 | 50 | 50
12 | 2026-01-05 | -2 | 48
```

Participação de cada cliente na receita:

```sql
WITH customer_revenue AS (SELECT o.customer_id, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id) SELECT customer_id, revenue_cents, ROUND(100.0 * revenue_cents / SUM(revenue_cents) OVER (), 1) AS share_percent FROM customer_revenue ORDER BY revenue_cents DESC, customer_id;
```

```text
2 | 13900 | 48.1
1 | 8140 | 28.2
4 | 6860 | 23.7
```

## Validação

Suas consultas são aprovadas quando retornam exatamente estas linhas. A primeira variação é NULL, exibida como valor vazio no psql, porque a primeira data não tem linha anterior. O total acumulado termina em 28900, o mesmo total da conciliação do projeto de relatórios, e as participações somam 100.

## Solução de referência

As consultas acima são uma solução de referência. Tente escrever as suas primeiro e compare-as nos detalhes que mudam os resultados: o frame do total acumulado, os empates no ranking e o uso de 100.0 para evitar divisão inteira.

## Rubrica

- Correção, 40%: todos os resultados batem, inclusive a variação NULL e a ordem dos empates.
- Desenho das janelas, 30%: partições, ordenação e frames são explícitos e correspondem à pergunta.
- Legibilidade, 20%: common table expressions separam a agregação das janelas.
- Verificações cruzadas, 10%: os totais são comparados com uma consulta independente.

## Segurança

Trabalhe apenas no seu banco de prática descartável. O projeto apenas lê o dataset.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Processamento de pedidos com transações](../order-processing-transactions/README.pt-BR.md) · [Próximo: Migração e refatoração de schema](../schema-migration-refactoring/README.pt-BR.md)
