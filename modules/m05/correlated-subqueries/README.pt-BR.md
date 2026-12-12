# Subqueries correlacionadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever subqueries correlacionadas e raciocinar sobre sua avaliação

## Pré-requisitos

[Subqueries com IN e EXISTS](../in-exists-subqueries/README.pt-BR.md).

## Conceitos

Uma subquery correlacionada se refere a uma coluna da consulta externa, então seu resultado depende da linha externa atual. Logicamente ela é avaliada uma vez por linha externa: para cada produto, calcular o preço médio da categoria desse produto; para cada pedido, achar a data mais recente do cliente desse pedido. Aliases nos dois níveis, como p fora e x dentro, deixam as referências claras.

Subqueries correlacionadas expressam comparações por linha de forma direta. Os motores muitas vezes as reescrevem como joins, mas em tabelas grandes uma subquery correlacionada no SELECT ainda pode executar uma vez por linha; um join com uma tabela derivada pré-agregada ou uma window function é a alternativa usual.

## Exemplos

Um valor de outra tabela por linha, produtos acima da média da categoria, o pedido mais recente de cada cliente e uma contagem por cliente:

```sql
SELECT o.order_id, (SELECT c.name FROM customers AS c WHERE c.customer_id = o.customer_id) AS customer FROM orders AS o WHERE o.status = 'pending' ORDER BY o.order_id;
SELECT p.sku, p.unit_price_cents FROM products AS p WHERE p.unit_price_cents > (SELECT AVG(x.unit_price_cents) FROM products AS x WHERE x.category_id = p.category_id) ORDER BY p.sku;
SELECT o.customer_id, o.order_id, o.ordered_on FROM orders AS o WHERE o.ordered_on = (SELECT MAX(x.ordered_on) FROM orders AS x WHERE x.customer_id = o.customer_id) ORDER BY o.customer_id;
SELECT c.name, (SELECT COUNT(*) FROM orders AS o WHERE o.customer_id = c.customer_id) AS orders FROM customers AS c ORDER BY c.customer_id;
```

## Resultados esperados

Os pedidos pendentes 3 e 6 são de Ana Example e Bruno Sample. Acima da média da categoria estão CAB-003 (2190), OFF-003 (2490), STO-001 (1990) e TOL-001 (3490). Os pedidos mais recentes são o 3 do cliente 1, o 6 do cliente 2, o 4 do cliente 3 e o 5 do cliente 4. As contagens são 2, 2, 1, 1 e 0; ao contrário de um LEFT JOIN com COUNT(*), o COUNT correlacionado devolve 0 para Elena Mock.

## Erros comuns

Esquecer a condição de correlação, o que transforma a subquery em um valor único para a tabela inteira. Usar o mesmo alias dentro e fora. Devolver várias linhas de uma subquery correlacionada usada como valor.

## Segurança

Estas consultas apenas leem dados. Em uma tabela grande, confira o plano antes de colocar uma subquery correlacionada no SELECT; o módulo de desempenho mostra como.

## Atividade guiada

Para cada linha de pedido, devolva a quantidade da linha e a maior quantidade em qualquer linha do mesmo pedido, com uma subquery correlacionada. Depois mantenha só as linhas cuja quantidade é igual a esse máximo.

## Resumo

Uma subquery correlacionada depende da linha externa e é avaliada por linha; expressa comparações por linha, com joins e window functions como alternativas em escala.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Subqueries com IN e EXISTS](../in-exists-subqueries/README.pt-BR.md) · [Próxima: Tabelas derivadas](../derived-tables/README.pt-BR.md)
