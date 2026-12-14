# Totais acumulados e frames

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Calcular agregações acumuladas e móveis com frames de janela

## Pré-requisitos

[Fundamentos de window functions](../window-basics/README.pt-BR.md).

## Conceitos

Uma agregação com ORDER BY dentro do OVER fica cumulativa: SUM sobre as linhas do início da partição até a linha atual é um total acumulado. PARTITION BY o reinicia para cada grupo, como o estoque de cada produto.

As linhas que entram na conta são definidas pelo frame da janela. Com ORDER BY e sem frame explícito, o padrão é RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, que inclui todas as linhas empatadas com a atual na ordenação. Linhas com a mesma data recebem, portanto, o mesmo total acumulado. ROWS BETWEEN conta linhas físicas; com uma ordenação única ele dá um total linha a linha de verdade, e ROWS BETWEEN 1 PRECEDING AND CURRENT ROW dá uma soma móvel de duas linhas.

## Exemplos

Um total acumulado dos totais de pedido, o estoque por produto ao longo do tempo, o frame padrão contra um frame ROWS e uma soma móvel:

```sql
SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id) AS running_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
SELECT product_id, movement_id, quantity, SUM(quantity) OVER (PARTITION BY product_id ORDER BY moved_on, movement_id) AS on_hand FROM stock_movements WHERE product_id IN (1, 4) ORDER BY product_id, movement_id;
SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on) AS range_total, SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS rows_total FROM stock_movements WHERE warehouse_id = 1 AND moved_on <= '2026-01-03' ORDER BY movement_id;
SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS last_two_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
```

## Resultados esperados

O total acumulado cresce 4830, 13300, 16610, 24570, 31430 e 36860. O produto 1 vai de 50 para 48 unidades e o produto 4 de 15 para 14. No depósito 1, o frame padrão dá 80 às duas movimentações de 2026-01-02 e 195 às duas de 2026-01-03, enquanto o frame ROWS dá 50, 80, 95 e 195. A soma móvel de dois pedidos é 4830, 13300, 11780, 11270, 14820 e 12290.

## Erros comuns

Depender do frame RANGE padrão quando a ordenação tem empates. Ordenar a janela por uma coluna não única com ROWS e obter um total não determinístico. Esquecer PARTITION BY e acumular um único total para todos os produtos.

## Segurança

Totais acumulados apenas leem dados. Concilie o último valor acumulado com um SUM simples antes de usá-lo em um relatório.

## Atividade guiada

Calcule o estoque acumulado de cada depósito ordenado por moved_on e movement_id, com um frame ROWS explícito. Depois calcule uma soma móvel de três pedidos sobre os totais de pedido.

## Resumo

ORDER BY dentro do OVER torna as agregações cumulativas; o frame RANGE padrão agrupa empates, e um frame ROWS explícito conta linha por linha.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Funções de ranking](../ranking-functions/README.pt-BR.md) · [Próxima: LAG, LEAD e comparações entre períodos](../lag-lead/README.pt-BR.md)
