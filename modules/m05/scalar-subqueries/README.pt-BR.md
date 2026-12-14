# Subqueries escalares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar subqueries de valor único em SELECT e WHERE

## Pré-requisitos

[INNER JOIN](../../m04/inner-join/README.pt-BR.md) e [Funções de agregação](../../m03/aggregate-functions/README.pt-BR.md).

## Conceitos

Uma subquery é uma consulta entre parênteses dentro de outro comando. Uma subquery escalar devolve uma coluna e no máximo uma linha, então pode ficar em qualquer lugar onde cabe um único valor: no WHERE, para comparar com um valor calculado como o preço médio, ou no SELECT, para acrescentar esse valor a cada linha. Quando não devolve nenhuma linha, seu valor é NULL.

Uma subquery escalar que devolve mais de uma linha é um erro. O PostgreSQL para com uma mensagem de erro. O SQLite não: usa em silêncio a primeira linha que a subquery produz, então a consulta executa e pode responder a outra pergunta. Faça a subquery devolver uma linha por construção, com uma agregação ou um filtro por uma chave única.

## Exemplos

Produtos acima do preço médio, a distância até o preço mais barato, uma subquery vazia e uma subquery que devolve duas linhas:

```sql
SELECT sku FROM products WHERE unit_price_cents > (SELECT AVG(unit_price_cents) FROM products) ORDER BY sku;
SELECT sku, unit_price_cents - (SELECT MIN(unit_price_cents) FROM products) AS above_cheapest_cents FROM products WHERE category_id = 2 ORDER BY sku;
SELECT (SELECT sku FROM products WHERE product_id = 99) AS missing_sku;
SELECT sku FROM products WHERE supplier_id = (SELECT supplier_id FROM suppliers WHERE country_code <> 'BR' ORDER BY supplier_id) ORDER BY sku;
```

## Resultados esperados

O preço médio é de cerca de 1470.83 centavos, então a primeira consulta devolve CAB-002, CAB-003, OFF-003, STO-001 e TOL-001. Os produtos da categoria 2 estão 3040, 700 e 440 centavos acima do preço mais barato, 450. A subquery vazia devolve NULL. A última subquery devolve os fornecedores 2 e 3: o SQLite usa o fornecedor 2, a primeira linha, e devolve CAB-001, CAB-002, OFF-001 e STO-003; o PostgreSQL falha com more than one row returned by a subquery used as an expression.

## Erros comuns

Escrever uma subquery escalar que pode devolver várias linhas e confiar na escolha silenciosa do SQLite. Esquecer que uma subquery escalar vazia produz NULL, o que torna as comparações desconhecidas. Recalcular a mesma subquery escalar em vários lugares em vez de uma vez em uma CTE.

## Segurança

Aqui as subqueries apenas leem dados. Teste antes a subquery escalar sozinha e confira que ela devolve exatamente uma linha.

## Atividade guiada

Devolva os pedidos feitos na mesma data do pedido mais recente, usando uma subquery escalar com MAX. Depois devolva o preço de cada produto como porcentagem do produto mais caro, usando divisão inteira.

## Resumo

Uma subquery escalar fornece um valor ao WHERE ou ao SELECT; é NULL quando vazia, e mais de uma linha é erro no PostgreSQL mas é aceita em silêncio no SQLite.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Subqueries com IN e EXISTS](../in-exists-subqueries/README.pt-BR.md)
