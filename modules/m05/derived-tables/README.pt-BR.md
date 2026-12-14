# Tabelas derivadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar subqueries posicionadas no FROM

## Pré-requisitos

[Subqueries escalares](../scalar-subqueries/README.pt-BR.md).

## Conceitos

Uma tabela derivada é uma subquery no FROM. Seu resultado se comporta como uma tabela temporária para o resto da consulta: é possível filtrá-la, juntá-la e agregá-la de novo. É assim que uma consulta aplica dois níveis de agregação, como a média dos totais de pedido, ou filtra por uma coluna calculada sem HAVING.

Dê um alias a toda tabela derivada; o PostgreSQL anterior à versão 16 o exige, e o alias é a forma de a consulta externa se referir às suas colunas. Dê nome também às colunas calculadas. Agregar em uma tabela derivada antes do join é ainda a correção padrão para a contagem dupla mostrada na aula de joins com agregação.

## Exemplos

Pedidos grandes a partir de uma tabela de totais, o total médio dos pedidos e um join pré-agregado:

```sql
SELECT t.order_id, t.total_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t WHERE t.total_cents > 6000 ORDER BY t.order_id;
SELECT AVG(t.total_cents) AS avg_order_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t;
SELECT c.name, t.orders FROM customers AS c JOIN (SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id) AS t ON t.customer_id = c.customer_id WHERE t.orders > 1 ORDER BY c.name;
```

## Resultados esperados

Os pedidos 2, 4 e 5 têm totais acima de 6000 centavos: 8470, 7960 e 6860. O total médio dos pedidos é 6143.333333333333 no SQLite e 6143.3333333333333333 no PostgreSQL. Ana Example e Bruno Sample têm mais de um pedido, 2 cada.

## Erros comuns

Esquecer o alias. Referir-se a uma coluna interna por um nome que a tabela derivada não expôs. Aninhar tabelas derivadas em vários níveis quando uma CTE ficaria mais clara.

## Segurança

Estas consultas apenas leem dados. Uma tabela derivada é recalculada em cada consulta que a usa; ela não guarda nada.

## Atividade guiada

Monte uma tabela derivada com as unidades vendidas por produto e junte-a a products para listar o sku de cada produto com mais de 3 unidades vendidas. Depois calcule o máximo de unidades vendidas com um segundo nível de agregação.

## Resumo

Uma tabela derivada é uma subquery nomeada no FROM; permite agregação em dois níveis, filtros por colunas calculadas e agregação antes de joins.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Subqueries correlacionadas](../correlated-subqueries/README.pt-BR.md) · [Próxima: Common table expressions](../common-table-expressions/README.pt-BR.md)
