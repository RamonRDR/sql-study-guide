# Construindo relatórios de resumo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar filtro, agrupamento e ordenação em relatórios de estoque

## Pré-requisitos

[Filtrando grupos com HAVING](../having/README.pt-BR.md) e [Agregação condicional](../conditional-aggregation/README.pt-BR.md).

## Conceitos

Um relatório de resumo responde a uma pergunta em uma granularidade declarada: uma linha por depósito, por produto ou por cliente. Decida a granularidade primeiro; ela vira o GROUP BY. Depois decida quais linhas contam, o que vira o WHERE; quais grupos ficam, o que vira o HAVING; e como o leitor percorre o resultado, o que vira um ORDER BY com critério de desempate.

Dê nome a toda coluna calculada, mantenha dinheiro em centavos inteiros e ordene de forma determinística. Um relatório que precisa de nomes de outra tabela, como nomes de produtos, usa joins, assunto do próximo módulo; estes relatórios ficam em uma tabela.

## Exemplos

Movimentações por depósito, produtos com estoque baixo, atividade de clientes sem pedidos cancelados e pedidos grandes:

```sql
SELECT warehouse_id, COUNT(*) FILTER (WHERE reason = 'receipt') AS receipts, COUNT(*) FILTER (WHERE reason = 'sale') AS sales, COUNT(*) FILTER (WHERE reason = 'adjustment') AS adjustments, SUM(quantity) AS net_units FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id;
SELECT product_id, SUM(quantity) AS on_hand, COUNT(*) AS movements FROM stock_movements GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY on_hand, product_id;
SELECT customer_id, COUNT(*) AS orders, MIN(ordered_on) AS first_order, MAX(ordered_on) AS last_order FROM orders WHERE status <> 'cancelled' GROUP BY customer_id ORDER BY orders DESC, customer_id;
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents, SUM(quantity) AS units FROM order_items GROUP BY order_id HAVING SUM(quantity * unit_price_cents) >= 5000 ORDER BY total_cents DESC;
```

## Resultados esperados

O depósito 1 tem 6 entradas, 4 vendas, nenhum ajuste e 270 unidades líquidas; o depósito 2 tem 6 entradas, 3 vendas, 1 ajuste e 148 unidades líquidas. O relatório de estoque baixo lista o produto 6 com 8 unidades e 1 movimentação, o 10 com 11 e 2, o 4 com 14 e 2, e o 3 com 19 e 2. Os clientes 1 e 2 têm dois pedidos cada, de 2026-01-05 a 2026-01-12 e de 2026-01-07 a 2026-01-28; o cliente 4 tem um, em 2026-01-20. Os pedidos 2, 4, 5 e 6 atingem 5000 centavos, com 8470, 7960, 6860 e 5430 centavos e 3, 4, 6 e 7 unidades.

## Erros comuns

Começar pelas colunas em vez da pergunta e da granularidade. Ordenar sem critério de desempate, de modo que valores iguais trocam de lugar entre execuções. Deixar um status ou motivo fora de uma tabela dinâmica. Misturar filtros de linha e filtros de grupo.

## Segurança

Relatórios apenas leem dados, mas pessoas agem com base neles. Informe a granularidade, os filtros e a data dos dados junto de cada relatório compartilhado.

## Atividade guiada

Monte um relatório com uma linha por status de pedido: o número de pedidos, o número de clientes e a primeira e a última data de pedido, ordenado pelo número de pedidos do maior para o menor e depois pelo status. Escreva a granularidade e os filtros como comentário acima da consulta.

## Resumo

Escolha a granularidade, depois os filtros de linha, os filtros de grupo e a ordenação; dê nome a cada coluna e mantenha o relatório determinístico.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Armadilhas de agrupamento](../grouping-pitfalls/README.pt-BR.md)
