# INNER JOIN

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar linhas correspondentes de duas ou mais tabelas

## Pré-requisitos

[Por que joins existem](../why-joins/README.pt-BR.md).

## Conceitos

INNER JOIN, ou simplesmente JOIN, devolve uma linha para cada par de linhas que satisfaz a condição do ON. Linhas sem correspondência do outro lado não aparecem. Mais tabelas entram uma de cada vez: cada novo JOIN adiciona uma tabela e a sua própria condição ON.

Quando duas tabelas têm uma coluna com o mesmo nome, como name em products e categories, uma referência sem qualificação é ambígua e os dois motores a rejeitam. Qualifique toda coluna com o alias da tabela assim que a consulta tiver mais de uma tabela.

## Exemplos

Pedidos com seus clientes, produtos com suas categorias, quatro tabelas em uma consulta, uma contagem que mostra o cliente sem correspondência sumindo e uma coluna ambígua:

```sql
SELECT o.order_id, c.name AS customer, o.status FROM orders AS o INNER JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id;
SELECT p.sku, c.name AS category FROM products AS p JOIN categories AS c ON c.category_id = p.category_id WHERE p.supplier_id = 2 ORDER BY p.sku;
SELECT o.order_id, c.name AS customer, p.sku, oi.quantity FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE o.order_id = 5 ORDER BY p.sku;
SELECT COUNT(DISTINCT c.customer_id) AS customers_with_orders FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id;
SELECT name FROM products JOIN categories ON categories.category_id = products.category_id;
```

## Resultados esperados

A primeira consulta devolve os pedidos 1 a 6 com Ana Example, Bruno Sample, Ana Example, Carla Demo, Diego Test e Bruno Sample. O fornecedor 2 vende CAB-001 e CAB-002 em Cables, OFF-001 em Office Supplies e STO-003 em Storage. O pedido 5 é de Diego Test e contém CAB-003 (1), OFF-002 (3) e TOL-002 (2). Só 4 dos 5 clientes aparecem no join, porque o cliente 5 não tem pedidos. A última consulta falha: o SQLite informa ambiguous column name: name e o PostgreSQL informa column reference name is ambiguous.

## Erros comuns

Esquecer que INNER JOIN descarta linhas sem correspondência. Deixar colunas sem qualificação. Escrever a condição do join com a coluna errada, que ainda executa e devolve pares errados sem avisar.

## Segurança

Joins apenas leem dados. Compare o resultado de um join com a quantidade de linhas esperada; uma contagem surpreendente é o primeiro sinal de uma condição errada.

## Atividade guiada

Escreva uma consulta que devolva cada linha de pedido com a data do pedido, o nome do cliente, o sku do produto e o total da linha em centavos, ordenada por order_id e sku. Depois conte as linhas e explique por que a contagem é igual ao número de linhas de pedido.

## Resumo

INNER JOIN mantém só os pares que correspondem; junte uma tabela de cada vez com a sua própria condição ON e qualifique todas as colunas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Por que joins existem](../why-joins/README.pt-BR.md) · [Próxima: LEFT JOIN e correspondências ausentes](../left-join/README.pt-BR.md)
