# LAG, LEAD e comparações entre períodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar linhas com valores anteriores e seguintes

## Pré-requisitos

[Fundamentos de window functions](../window-basics/README.pt-BR.md).

## Conceitos

LAG devolve um valor de uma linha anterior da janela e LEAD de uma linha seguinte, por padrão a uma linha de distância. Com PARTITION BY a busca fica dentro de cada partição, então o próximo pedido de um cliente nunca vem de outro cliente. A primeira linha não tem linha anterior e recebe NULL, a não ser que um valor padrão seja passado como terceiro argumento.

Comparar uma linha com a vizinha responde a perguntas de período: a variação desde o pedido anterior, os dias entre pedidos, o próximo evento previsto. A aritmética de datas muda por motor: o SQLite subtrai valores de julianday e devolve um número de dias em ponto flutuante, enquanto o PostgreSQL subtrai valores DATE e devolve um inteiro.

## Exemplos

A data do pedido anterior, o próximo pedido de cada cliente e a variação desde o total anterior com valor padrão:

```sql
SELECT order_id, ordered_on, LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS previous_order FROM orders ORDER BY order_id;
SELECT customer_id, order_id, LEAD(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS next_order FROM orders ORDER BY customer_id, order_id;
SELECT order_id, total_cents, total_cents - LAG(total_cents, 1, 0) OVER (ORDER BY order_id) AS change_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
```

Dias desde o pedido anterior, no SQLite e no PostgreSQL:

```sql
SELECT order_id, julianday(ordered_on) - julianday(LAG(ordered_on) OVER (ORDER BY ordered_on, order_id)) AS days_since_previous FROM orders ORDER BY order_id;
SELECT order_id, ordered_on - LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS days_since_previous FROM orders ORDER BY order_id;
```

## Resultados esperados

O pedido 1 não tem pedido anterior, então LAG devolve NULL; cada pedido seguinte mostra a data do anterior. O pedido 1 do cliente 1 é seguido pelo pedido 3, o pedido 2 do cliente 2 pelo pedido 6, e o último pedido de cada cliente tem NULL. A coluna de variação é 4830, 3640, -5160, 4650, -1100 e -1430; o padrão 0 faz a primeira variação igual ao primeiro total. Os intervalos são NULL, 2, 5, 3, 5 e 8 dias: 2.0, 5.0 e assim por diante no SQLite, e 2, 5 e assim por diante no PostgreSQL.

## Erros comuns

Esquecer PARTITION BY e comparar linhas de clientes diferentes. Ordenar a janela de forma diferente do resultado e interpretar errado a linha anterior. Tratar o NULL da primeira linha como zero sem avisar.

## Segurança

Estas funções apenas leem dados. Informe em qualquer relatório a ordem usada para anterior e próximo, porque ela define a comparação.

## Atividade guiada

Para cada movimentação de estoque do produto 1, devolva a quantidade e a quantidade da movimentação anterior do mesmo produto. Depois calcule os dias entre movimentações consecutivas no motor que você usa.

## Resumo

LAG e LEAD leem linhas anteriores e seguintes dentro da janela; particione por entidade, escolha valores padrão explicitamente e atenção à aritmética de datas de cada motor.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Totais acumulados e frames](../running-totals/README.pt-BR.md)
