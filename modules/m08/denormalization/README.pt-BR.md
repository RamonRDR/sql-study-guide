# Trade-offs da desnormalização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Justificar desnormalização controlada com evidências

## Pré-requisitos

[BCNF e quando parar](../bcnf-and-limits/README.pt-BR.md).

## Conceitos

Desnormalizar é guardar um fato mais de uma vez de propósito, em geral para baratear leituras frequentes: o total de um pedido mantido junto ao pedido em vez de somado a partir dos itens toda vez. Cada cópia é uma promessa de manter as cópias em sincronia, e a promessa se quebra quando um lado muda e o outro não.

Desnormalize só com evidências: uma consulta lenta medida, um padrão de leitura dominante e um plano para manter a cópia correta. Prefira opções que mantêm a consistência automática: uma view, que não guarda nada; uma coluna gerada, que acompanha sua linha; ou uma tabela de resumo reconstruída na mesma transação da mudança. Seja qual for a escolha, mantenha uma consulta de reconciliação que compara a cópia guardada com o valor calculado, e execute-a regularmente.

## Exemplos

Copie os itens de pedido para uma tabela temporária, guarde um resumo de totais e reconcilie:

```sql
DROP TABLE IF EXISTS line_copy;
DROP TABLE IF EXISTS order_summaries;
CREATE TEMP TABLE line_copy AS SELECT order_id, product_id, quantity, unit_price_cents FROM order_items;
CREATE TEMP TABLE order_summaries AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id;
SELECT s.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM order_summaries AS s JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = s.order_id WHERE s.total_cents <> t.total_cents;
```

Mude um item sem atualizar o resumo e reconcilie de novo:

```sql
UPDATE line_copy SET quantity = quantity + 1 WHERE order_id = 2 AND product_id = 4;
SELECT s.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM order_summaries AS s JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = s.order_id WHERE s.total_cents <> t.total_cents;
```

## Resultados esperados

Logo depois de construir o resumo, a reconciliação não devolve linhas. Depois da mudança no item, o pedido 2 mostra um total guardado de 8470 e um total calculado de 11960: o resumo se afastou em uma unidade de TOL-001.

## Erros comuns

Desnormalizar antes de medir. Atualizar uma cópia no código da aplicação, que alguns caminhos esquecem. Não ter consulta de reconciliação. Tratar um cache ou resumo como fonte da verdade.

## Segurança

Os itens e os resumos são cópias temporárias, então a mudança não toca o dataset.

## Atividade guiada

Reconstrua o resumo como uma view e repita a mudança no item. Explique por que o desvio desaparece e cite uma situação em que um resumo guardado ainda se justificaria.

## Resumo

A desnormalização troca trabalho de consistência por leituras mais rápidas; justifique-a com evidências, prefira opções automáticas e reconcilie as cópias guardadas regularmente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: BCNF e quando parar](../bcnf-and-limits/README.pt-BR.md) · [Próxima: Revisando um modelo de dados](../model-review/README.pt-BR.md)
