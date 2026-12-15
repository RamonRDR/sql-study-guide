# Relatórios de vendas e estoque

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Produzir relatórios verificados de vendas e estoque com joins e agregação

## Pré-requisitos

[LEFT JOIN e correspondências ausentes](../../modules/m04/left-join/README.pt-BR.md) · [Construindo relatórios de resumo](../../modules/m03/summary-reports/README.pt-BR.md).

## Cenário

O time de operações quer três relatórios recorrentes a partir do dataset de estoque: vendas por categoria, receita por cliente e produtos com estoque baixo. Relatórios que discordam entre si destroem a confiança; por isso o projeto termina com uma conciliação que prova que os totais batem.

## Tarefas

1. Crie a view report_category_sales com unidades e receita por categoria, contando todo pedido que não está cancelado.
2. Crie a view report_customer_revenue com o número de pedidos e a receita de cada cliente, incluindo clientes sem pedidos, que precisam aparecer com 0.
3. Crie a view report_stock_on_hand com o estoque de cada produto, calculado a partir das movimentações, com 0 para produtos sem movimentação.
4. Liste os produtos com menos de 20 unidades em estoque.
5. Concilie: a receita total por categoria, por cliente e direto dos pedidos precisa ser o mesmo número.

## Resultados esperados

Execute os relatórios e a conciliação:

```sql
SELECT category, units, revenue_cents FROM report_category_sales ORDER BY revenue_cents DESC, category;
SELECT customer_id, name, orders, revenue_cents FROM report_customer_revenue ORDER BY revenue_cents DESC, customer_id;
SELECT sku, on_hand FROM report_stock_on_hand WHERE on_hand < 20 ORDER BY on_hand, sku;
SELECT (SELECT SUM(revenue_cents) FROM report_category_sales) AS by_category, (SELECT SUM(revenue_cents) FROM report_customer_revenue) AS by_customer, (SELECT SUM(oi.quantity * oi.unit_price_cents) FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status <> 'cancelled') AS from_orders;
```

```text
Office Supplies | 10 | 9600
Cables | 5 | 7750
Hand Tools | 3 | 5790
Storage | 9 | 5760

2 | Bruno Sample | 2 | 13900
1 | Ana Example | 2 | 8140
4 | Diego Test | 1 | 6860
3 | Carla Demo | 0 | 0
5 | Elena Mock | 0 | 0

TOL-003 | 8
STO-001 | 11
TOL-001 | 14
CAB-003 | 19

28900 | 28900 | 28900
```

## Validação

Os relatórios são aprovados quando retornam exatamente as linhas acima. A conciliação é a verificação principal: três caminhos independentes até a receita total retornam 28900 centavos. O único pedido da Carla está cancelado e a Elena não tem pedidos; as duas aparecem com 0, o que só funciona se o filtro de status estiver na condição do join, e não no WHERE.

## Solução de referência

Tente as tarefas antes de ler isto:

```sql
DROP VIEW IF EXISTS report_category_sales;
DROP VIEW IF EXISTS report_customer_revenue;
DROP VIEW IF EXISTS report_stock_on_hand;
CREATE VIEW report_category_sales AS SELECT c.name AS category, SUM(oi.quantity) AS units, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.category_id, c.name;
CREATE VIEW report_customer_revenue AS SELECT cu.customer_id, cu.name, COUNT(DISTINCT o.order_id) AS orders, COALESCE(SUM(oi.quantity * oi.unit_price_cents), 0) AS revenue_cents FROM customers AS cu LEFT JOIN orders AS o ON o.customer_id = cu.customer_id AND o.status <> 'cancelled' LEFT JOIN order_items AS oi ON oi.order_id = o.order_id GROUP BY cu.customer_id, cu.name;
CREATE VIEW report_stock_on_hand AS SELECT p.sku, p.name, COALESCE(SUM(m.quantity), 0) AS on_hand FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id, p.sku, p.name;
```

## Rubrica

- Correção, 40%: todos os relatórios batem, inclusive os clientes com receita 0.
- Conciliação, 25%: os três totais concordam, e você sabe explicar por que um filtro no WHERE removeria Carla e Elena.
- Clareza, 20%: as views têm nomes de colunas significativos, as unidades são explícitas e todo relatório tem um ORDER BY determinístico.
- Reuso, 15%: os relatórios leem das views em vez de repetir os joins.

## Segurança

Trabalhe apenas no seu banco de prática descartável. O projeto apenas lê o dataset e cria três views, removidas antes. As views dependem de tabelas do dataset; por isso, remova-as antes de recarregar schema.sql e seed.sql:

```sql
DROP VIEW IF EXISTS report_category_sales;
DROP VIEW IF EXISTS report_customer_revenue;
DROP VIEW IF EXISTS report_stock_on_hand;
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Banco de catálogo de estoque](../inventory-catalog-database/README.pt-BR.md) · [Próximo: Limpeza e validação de dados](../data-cleanup-validation/README.pt-BR.md)
