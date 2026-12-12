# LEFT JOIN e correspondências ausentes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Manter linhas sem correspondência e raciocinar sobre resultados completados com NULL

## Pré-requisitos

[INNER JOIN](../inner-join/README.pt-BR.md).

## Conceitos

LEFT JOIN, ou LEFT OUTER JOIN, mantém todas as linhas da tabela da esquerda. Quando uma linha da esquerda não tem correspondência, as colunas da tabela da direita são preenchidas com NULL; é uma linha estendida com NULL. Use-o quando a pergunta precisa incluir coisas sem linhas relacionadas, como clientes que nunca fizeram pedido.

O lugar da condição importa. Uma condição no ON decide quais linhas da direita correspondem e nunca remove linhas da esquerda. A mesma condição no WHERE roda depois do join e remove as linhas estendidas com NULL, o que transforma o LEFT JOIN de volta em um inner join. Para achar linhas sem correspondência, teste com IS NULL uma coluna da direita que não pode ser NULL em uma correspondência real, como a chave primária.

## Exemplos

Todos os clientes com seus pedidos, o produto que ninguém pediu e a mesma condição no ON e no WHERE:

```sql
SELECT c.customer_id, c.name, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.customer_id, o.order_id;
SELECT p.sku, oi.order_id FROM products AS p LEFT JOIN order_items AS oi ON oi.product_id = p.product_id WHERE oi.order_id IS NULL;
SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY c.customer_id;
SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id WHERE o.status = 'pending' ORDER BY c.customer_id;
```

## Resultados esperados

A primeira consulta devolve sete linhas: dois pedidos para cada um dos clientes 1 e 2, um para cada um dos clientes 3 e 4, e Elena Mock com order_id NULL. O único produto sem linhas de pedido é TOL-003. Com a condição de status no ON, os cinco clientes continuam, e só os clientes 1 e 2 mostram seus pedidos pendentes 3 e 6. Com a mesma condição no WHERE, só essas duas linhas ficam.

## Erros comuns

Colocar no WHERE uma condição sobre a tabela da direita e perder as linhas sem correspondência. Testar IS NULL em uma coluna da direita que pode ser NULL em uma correspondência real. Esperar que linhas estendidas com NULL sejam iguais a alguma coisa.

## Segurança

Joins apenas leem dados. Quando um relatório precisa listar todos os clientes ou produtos, confira se o número de chaves distintas da esquerda, como COUNT(DISTINCT c.customer_id), bate com o número de linhas da tabela da esquerda; o número de linhas do join pode ser maior, porque uma linha da esquerda aparece uma vez por correspondência.

## Atividade guiada

Liste todos os depósitos com o número de movimentações de ajuste que tiveram, incluindo os depósitos sem nenhuma. Decida se a condição de reason vai no ON ou no WHERE e confira as duas versões.

## Resumo

LEFT JOIN mantém todas as linhas da esquerda e preenche as correspondências ausentes com NULL; coloque condições da direita no ON e ache linhas sem correspondência com IS NULL em uma chave.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: INNER JOIN](../inner-join/README.pt-BR.md) · [Próxima: RIGHT e FULL OUTER JOIN](../right-full-join/README.pt-BR.md)
