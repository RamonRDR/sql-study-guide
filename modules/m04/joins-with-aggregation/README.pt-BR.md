# Joins com agregação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agregar através de joins sem contagem duplicada

## Pré-requisitos

[LEFT JOIN e correspondências ausentes](../left-join/README.pt-BR.md) e [GROUP BY](../../m03/group-by/README.pt-BR.md).

## Conceitos

Fazer o join primeiro e agregar depois é comum: a receita por categoria precisa das linhas de pedido juntadas a orders, para deixar de fora os pedidos cancelados, e a products e categories. Duas armadilhas aparecem. Com LEFT JOIN, COUNT(*) conta a linha estendida com NULL como 1; conte uma chave da direita, que dá 0 para linhas sem correspondência. E juntar uma linha a várias listas independentes as multiplica: um produto com duas linhas de pedido e duas movimentações de estoque vira quatro linhas no join, então toda soma dobra.

Evite a contagem dupla agregando cada lista antes de juntá-la, com uma subquery no FROM, que a aula de tabelas derivadas aprofunda, ou contando chaves distintas quando só uma contagem é necessária. Sempre compare um total obtido com join com o mesmo total calculado em uma só tabela.

## Exemplos

Pedidos por cliente incluindo quem não tem pedidos, receita por categoria, uma soma dobrada e sua correção, e gasto por cliente:

```sql
SELECT c.customer_id, COUNT(o.order_id) AS orders, COUNT(*) AS joined_rows FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id ORDER BY c.customer_id;
SELECT c.name AS category, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.name ORDER BY revenue_cents DESC;
SELECT p.sku, SUM(oi.quantity) AS units_ordered, COUNT(*) AS joined_rows FROM products AS p JOIN order_items AS oi ON oi.product_id = p.product_id JOIN stock_movements AS m ON m.product_id = p.product_id WHERE p.product_id = 1 GROUP BY p.sku;
SELECT p.sku, s.units_ordered FROM products AS p JOIN (SELECT product_id, SUM(quantity) AS units_ordered FROM order_items GROUP BY product_id) AS s ON s.product_id = p.product_id WHERE p.product_id = 1;
SELECT o.customer_id, COUNT(DISTINCT o.order_id) AS orders, SUM(oi.quantity * oi.unit_price_cents) AS spent_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id ORDER BY o.customer_id;
```

## Resultados esperados

Os clientes 1 a 5 têm 2, 2, 1, 1 e 0 pedidos, enquanto COUNT(*) informa 1 linha no join para o cliente 5. Sem o pedido cancelado, a receita é 9600 centavos em Office Supplies, 7750 em Cables, 5790 em Hand Tools e 5760 em Storage. Juntar CAB-001 às duas listas devolve 4 linhas e 6 unidades, o dobro das 3 reais, que a consulta com agregação antes do join devolve. Os clientes 1, 2 e 4 gastaram 8140, 13900 e 6860 centavos em 2, 2 e 1 pedidos, sem o pedido cancelado.

## Erros comuns

Contar com COUNT(*) depois de um LEFT JOIN. Juntar várias tabelas um-para-muitos de uma vez e somar. Esconder uma soma dobrada com DISTINCT dentro do SUM, o que também junta valores iguais que são de fato diferentes.

## Segurança

Estas consultas apenas leem dados, mas totais dobrados parecem plausíveis. Concilie todo total obtido com join com um total de uma só tabela antes de compartilhar um relatório.

## Atividade guiada

Para cada produto, devolva em duas colunas as unidades pedidas e a movimentação líquida de estoque sem contagem dupla. Depois confira um produto à mão em order_items e stock_movements.

## Resumo

Conte uma chave da direita depois de um LEFT JOIN, agregue cada lista um-para-muitos antes de juntá-la e concilie totais com join com totais de uma só tabela.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: UNION, INTERSECT e EXCEPT](../set-operations/README.pt-BR.md)
