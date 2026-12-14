# Fundamentos de window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar OVER, PARTITION BY e ORDER BY em window functions

## Pré-requisitos

[GROUP BY](../../m03/group-by/README.pt-BR.md) e [Ordenando com ORDER BY](../../m02/order-by/README.pt-BR.md).

## Conceitos

Uma window function calcula um valor sobre um conjunto de linhas relacionadas à linha atual, chamado de janela, e mantém todas as linhas. GROUP BY reduz cada grupo a uma linha; uma window function acrescenta o valor do grupo a cada linha do grupo. A cláusula OVER define a janela: PARTITION BY divide as linhas em partições, e ORDER BY dentro do OVER ordena as linhas em cada partição, o que importa para totais acumulados e rankings.

OVER () vazio faz do resultado inteiro uma única janela. Window functions são calculadas depois de WHERE, GROUP BY e HAVING, então só enxergam as linhas que passaram pelos filtros, e não podem aparecer no WHERE. Filtre por um resultado de janela em uma consulta externa. Os dois motores deste guia suportam window functions; o SQLite desde a versão 3.25.

## Exemplos

Unidades por pedido em cada linha, cada preço como fração do máximo da categoria, um total sobre as linhas filtradas e uma window function no WHERE:

```sql
SELECT order_id, product_id, quantity, SUM(quantity) OVER (PARTITION BY order_id) AS order_units FROM order_items WHERE order_id IN (1, 5) ORDER BY order_id, product_id;
SELECT sku, unit_price_cents, MAX(unit_price_cents) OVER (PARTITION BY category_id) AS category_max, unit_price_cents * 100 / MAX(unit_price_cents) OVER (PARTITION BY category_id) AS pct_of_max FROM products WHERE category_id IN (1, 2) ORDER BY sku;
SELECT sku, unit_price_cents, SUM(unit_price_cents) OVER () AS listed_total FROM products WHERE category_id = 4 ORDER BY sku;
SELECT sku FROM products WHERE SUM(unit_price_cents) OVER () > 0;
```

## Resultados esperados

As linhas do pedido 1 mostram 7 unidades para o pedido e as do pedido 5 mostram 6. A consulta de fração devolve 58, 77 e 100 por cento para os cabos e 100, 32 e 25 para as ferramentas, com divisão inteira. A consulta de Storage mostra um total de 3220 em cada linha, a soma apenas dos três produtos filtrados. A última consulta falha: o SQLite informa misuse of window function SUM() e o PostgreSQL informa window functions are not allowed in WHERE.

## Erros comuns

Esperar que uma window function reduza o número de linhas. Filtrar por um resultado de janela no WHERE. Esquecer PARTITION BY e calcular sobre o resultado inteiro.

## Segurança

Window functions apenas leem dados. Em tabelas grandes cada janela distinta pode exigir sua própria ordenação; reutilize a mesma cláusula OVER quando puder.

## Atividade guiada

Para cada produto, devolva na mesma linha o seu preço e o preço médio do seu fornecedor, arredondado com ROUND. Depois mantenha só os produtos acima da média do fornecedor envolvendo a consulta em uma tabela derivada.

## Resumo

Window functions acrescentam um valor calculado sobre linhas relacionadas mantendo todas as linhas; OVER, PARTITION BY e ORDER BY definem a janela, depois de WHERE e GROUP BY.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: CTEs recursivas](../recursive-ctes/README.pt-BR.md) · [Próxima: Funções de ranking](../ranking-functions/README.pt-BR.md)
