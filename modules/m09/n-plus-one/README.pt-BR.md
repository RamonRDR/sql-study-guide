# Consultas N+1 e processamento em lote

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar padrões de acesso N+1 e substituí-los por consultas baseadas em conjuntos

## Pré-requisitos

[Lendo planos de execução](../execution-plans/README.pt-BR.md) · [INNER JOIN](../../m04/inner-join/README.pt-BR.md).

## Conceitos

O padrão N+1 aparece quando o código da aplicação roda uma consulta para buscar uma lista e depois mais uma consulta para cada item dela: uma consulta para os pedidos e depois N consultas para o total ou o cliente de cada pedido. Cada consulta é rápida sozinha, mas cada ida e volta ao banco acrescenta latência e trabalho, então o tempo total cresce com o tamanho da lista. O padrão costuma se esconder em laços e em mapeadores objeto-relacionais, e aparece nos logs como muitos comandos quase idênticos.

Bancos de dados funcionam melhor com conjuntos. Troque o laço por uma consulta que calcula todos os totais com GROUP BY, ou que traz os dados relacionados com um join. Quando a lista de chaves vem da aplicação, agrupe-as em lotes: peça um grupo de chaves com IN, ou faça join com uma lista temporária, em vez de pedir uma por uma.

Meça antes e depois contando os comandos que a aplicação envia, e não só cronometrando uma consulta.

## Exemplos

O laço: um comando por pedido, repetido para cada pedido:

```sql
SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 1;
SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 2;
```

Os mesmos totais em um único comando baseado em conjuntos:

```sql
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
```

Um lote para uma lista conhecida de pedidos:

```sql
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id IN (1, 2, 3) GROUP BY order_id ORDER BY order_id;
```

Dados relacionados em um join em vez de uma busca por pedido:

```sql
SELECT o.order_id, c.name FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id;
```

## Resultados esperados

O pedido 1 soma 4830 e o pedido 2 soma 8470. A consulta baseada em conjuntos devolve os seis pedidos em um comando: 4830, 8470, 3310, 7960, 6860 e 5430. O lote devolve os pedidos 1, 2 e 3. O join devolve cada pedido com o nome do cliente, de Ana Example no pedido 1 a Bruno Sample no pedido 6.

## Erros comuns

Cronometrar uma consulta do laço e dizer que está rápido. Resolver o N+1 com cache em vez de uma consulta baseada em conjuntos. Montar listas IN concatenando texto em vez de usar parâmetros. Buscar tabelas inteiras para evitar o N+1 quando só um lote é necessário.

## Segurança

Os exemplos apenas leem o dataset.

## Atividade guiada

Escreva a versão N+1 de um relatório que mostra cada produto com a quantidade total vendida e depois troque-a por uma consulta com LEFT JOIN e GROUP BY. Conte quantos comandos cada versão precisa para os 12 produtos.

## Resumo

Troque laços de uma consulta por item por consultas baseadas em conjuntos, joins ou lotes, e meça o número de comandos enviados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Predicados compatíveis com índices](../index-friendly-predicates/README.pt-BR.md) · [Próxima: Paginação por chave](../keyset-pagination/README.pt-BR.md)
