# GROUP BY

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agrupar linhas e calcular agregações por grupo

## Pré-requisitos

[Funções de agregação](../aggregate-functions/README.pt-BR.md).

## Conceitos

GROUP BY divide as linhas filtradas em grupos que compartilham os mesmos valores nas colunas de agrupamento e calcula as agregações uma vez por grupo. O resultado tem uma linha por grupo. Várias colunas de agrupamento formam uma única chave: GROUP BY warehouse_id, reason cria um grupo para cada combinação que existe nos dados.

Toda coluna da lista do SELECT precisa ser uma coluna de agrupamento ou aparecer dentro de uma agregação, porque um grupo tem muitas linhas mas devolve só uma. Linhas cuja coluna de agrupamento é NULL formam um único grupo próprio. GROUP BY não promete nenhuma ordem; adicione ORDER BY para tornar o resultado determinístico.

## Exemplos

Produtos por categoria, o total de cada pedido, movimentações por depósito e motivo, e pedidos por status:

```sql
SELECT category_id, COUNT(*) AS products, MIN(unit_price_cents) AS cheapest FROM products GROUP BY category_id ORDER BY category_id;
SELECT order_id, SUM(quantity * unit_price_cents) AS order_total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
SELECT warehouse_id, reason, SUM(quantity) AS units FROM stock_movements GROUP BY warehouse_id, reason ORDER BY warehouse_id, reason;
SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY status;
```

## Resultados esperados

Cada uma das quatro categorias tem 3 produtos; os mais baratos custam 1290, 890, 450 e 540. Os totais dos pedidos 1 a 6 são 4830, 8470, 3310, 7960, 6860 e 5430 centavos. O depósito 1 tem entradas de 280 unidades e vendas de -10; o depósito 2 tem um ajuste de -1, entradas de 155 e vendas de -6. Há 1 pedido cancelado, 2 pendentes e 3 enviados.

## Erros comuns

Selecionar uma coluna que não está agrupada nem agregada; a aula de armadilhas de agrupamento mostra como cada motor reage. Confiar na ordem em que os grupos voltam. Agrupar por colunas demais e obter uma linha por detalhe em vez de uma por resumo.

## Segurança

Estas consultas apenas leem dados. Uma chave de agrupamento errada produz totais plausíveis porém errados, então confira um grupo à mão antes de confiar em um relatório.

## Atividade guiada

Escreva uma consulta que devolva as unidades vendidas por produto a partir de order_items, ordenadas da maior para a menor quantidade e depois por product_id. Depois agrupe os produtos por category_id e active e explique por que a categoria 2 aparece duas vezes.

## Resumo

GROUP BY devolve uma linha por combinação de valores de agrupamento, com agregações calculadas por grupo; selecione só colunas agrupadas ou agregadas e ordene com ORDER BY.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Funções de agregação](../aggregate-functions/README.pt-BR.md) · [Próxima: Filtrando grupos com HAVING](../having/README.pt-BR.md)
