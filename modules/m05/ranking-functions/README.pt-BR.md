# Funções de ranking

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar ROW_NUMBER, RANK e DENSE_RANK para top-N por grupo

## Pré-requisitos

[Fundamentos de window functions](../window-basics/README.pt-BR.md).

## Conceitos

ROW_NUMBER numera as linhas de cada partição 1, 2, 3 na ordem do ORDER BY da janela. RANK dá o mesmo ranking a linhas empatadas e depois pula números, então duas linhas empatadas em quarto são seguidas pela sexta. DENSE_RANK também compartilha o ranking mas não pula: o próximo é o quinto.

O uso clássico é o top N por grupo: ranqueie as linhas em uma tabela derivada ou CTE e mantenha na consulta externa os rankings desejados. Com ROW_NUMBER, acrescente um critério de desempate ao ORDER BY da janela para que a linha escolhida seja determinística. Esta é a resposta portável ao problema de colunas soltas da aula de armadilhas de agrupamento: ela devolve a linha inteira por trás de cada máximo.

## Exemplos

O ranking de preço em duas categorias, RANK e DENSE_RANK lado a lado e o produto mais caro por categoria:

```sql
SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC) AS price_rank FROM products WHERE category_id IN (2, 3) ORDER BY category_id, price_rank;
SELECT order_id, product_id, quantity, RANK() OVER (ORDER BY quantity DESC) AS rnk, DENSE_RANK() OVER (ORDER BY quantity DESC) AS dense_rnk FROM order_items ORDER BY quantity DESC, order_id, product_id;
SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn FROM products) AS ranked WHERE rn = 1 ORDER BY category_id;
```

## Resultados esperados

A categoria 2 ranqueia TOL-001, TOL-002 e TOL-003 e a categoria 3 ranqueia OFF-003, OFF-002 e OFF-001 como 1, 2 e 3. Por quantidade, as duas linhas com 3 unidades dividem o ranking 4 nas duas funções; a quantidade seguinte, 2, recebe 6 com RANK e 5 com DENSE_RANK, e a quantidade 1 recebe 9 e 6. O produto mais caro por categoria é CAB-003, TOL-001, OFF-003 e STO-001.

## Erros comuns

Usar ROW_NUMBER sem critério de desempate e obter uma linha diferente entre execuções. Escolher RANK quando as lacunas confundem o relatório, ou DENSE_RANK quando a posição deveria contar as linhas empatadas. Filtrar pelo ranking no mesmo nível da consulta.

## Segurança

Rankings apenas leem dados. Quando um ranking orienta uma decisão, como qual produto repor primeiro, informe o critério de desempate no relatório.

## Atividade guiada

Devolva os dois produtos ativos mais caros de cada fornecedor com ROW_NUMBER. Depois ranqueie os clientes por número de pedidos com DENSE_RANK e explique o ranking dos clientes empatados.

## Resumo

ROW_NUMBER numera linhas, RANK compartilha rankings e pula, DENSE_RANK compartilha sem pular; ranqueie em uma subquery e filtre fora para o top N por grupo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fundamentos de window functions](../window-basics/README.pt-BR.md) · [Próxima: Totais acumulados e frames](../running-totals/README.pt-BR.md)
