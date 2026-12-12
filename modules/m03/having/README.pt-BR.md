# Filtrando grupos com HAVING

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir o filtro de linhas com WHERE do filtro de grupos com HAVING

## Pré-requisitos

[GROUP BY](../group-by/README.pt-BR.md).

## Conceitos

Uma consulta é avaliada em uma ordem lógica: FROM, WHERE, GROUP BY, HAVING, SELECT e por fim ORDER BY. WHERE roda antes do agrupamento e decide quais linhas entram nos grupos, por isso não pode usar agregações. HAVING roda depois do agrupamento e decide quais grupos ficam, por isso normalmente testa uma agregação.

Coloque condições sobre linhas individuais no WHERE e condições sobre um grupo inteiro no HAVING. Uma condição de linha escrita no HAVING pode até funcionar, mas filtra mais tarde e fica menos clara. Uma agregação escrita no WHERE é erro nos dois motores, com mensagens diferentes.

## Exemplos

Produtos com estoque baixo, clientes com dois ou mais pedidos não cancelados, fornecedores com um produto ativo caro e o erro de uma agregação no WHERE:

```sql
SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY product_id;
SELECT customer_id, COUNT(*) AS orders FROM orders WHERE status <> 'cancelled' GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id;
SELECT supplier_id, COUNT(*) AS products FROM products WHERE active = 1 GROUP BY supplier_id HAVING MAX(unit_price_cents) > 2000 ORDER BY supplier_id;
SELECT category_id, COUNT(*) AS products FROM products WHERE COUNT(*) > 2 GROUP BY category_id;
```

## Resultados esperados

Quatro produtos têm menos de 20 unidades em estoque: o produto 3 com 19, o 4 com 14, o 6 com 8 e o 10 com 11. Os clientes 1 e 2 têm dois pedidos cada. Os fornecedores 1 e 3 continuam, com 4 e 3 produtos ativos; o fornecedor 2 sai porque seu produto ativo mais caro custa 1690. A última consulta falha: o SQLite informa misuse of aggregate: COUNT() e o PostgreSQL informa aggregate functions are not allowed in WHERE.

## Erros comuns

Escrever uma agregação no WHERE. Mover um filtro de linha para o HAVING e deixar a intenção mais difícil de ler. Esquecer que o WHERE já removeu linhas quando o HAVING as conta, como no pedido cancelado do cliente 3.

## Segurança

Estas consultas apenas leem dados. Quando um relatório apoia uma decisão, registre quais linhas o WHERE remove antes de os grupos serem formados.

## Atividade guiada

Encontre os depósitos cuja movimentação líquida, a soma de quantity, é maior que 200 unidades. Depois conte só as movimentações de venda por depósito e mantenha os depósitos com mais de três, decidindo qual condição vai no WHERE e qual vai no HAVING.

## Resumo

WHERE filtra linhas antes do agrupamento e HAVING filtra grupos depois dele; agregações vão no HAVING, nunca no WHERE.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: GROUP BY](../group-by/README.pt-BR.md) · [Próxima: COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../count-variants/README.pt-BR.md)
