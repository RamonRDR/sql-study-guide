# Por que joins existem

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar como chaves conectam tabelas e por que os dados são divididos entre elas

## Pré-requisitos

[Chaves estrangeiras e relacionamentos](../../m01/foreign-keys/README.pt-BR.md) e [SELECT e lista de colunas](../../m02/select-columns/README.pt-BR.md).

## Conceitos

Um banco relacional guarda cada fato uma única vez, na tabela a que ele pertence. Uma linha de pedido guarda só o product_id do produto vendido; o sku, o nome e o preço do produto ficam em products. Dividir os dados assim evita contradições, como dois nomes diferentes para o mesmo produto, mas uma pergunta que precisa de fatos das duas tabelas tem de juntá-los de novo.

Um join faz exatamente isso: combina as linhas de duas tabelas cujos valores de chave coincidem, normalmente uma chave estrangeira de um lado e a chave primária a que ela se refere do outro. A cláusula ON declara a condição de correspondência. Aliases de tabela, como oi para order_items e p para products, deixam a consulta curta e tornam cada referência de coluna inequívoca.

## Exemplos

As chaves do pedido 2, os produtos a que elas se referem e o join que lê os dois de uma vez:

```sql
SELECT order_id, product_id, quantity FROM order_items WHERE order_id = 2 ORDER BY product_id;
SELECT product_id, sku, name FROM products WHERE product_id IN (4, 9) ORDER BY product_id;
SELECT oi.order_id, p.sku, p.name, oi.quantity FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id WHERE oi.order_id = 2 ORDER BY p.sku;
```

## Resultados esperados

O pedido 2 tem duas linhas: o produto 4 com quantidade 1 e o produto 9 com quantidade 2. O produto 4 é TOL-001, Screwdriver set, e o produto 9 é OFF-003, A4 paper ream. O join devolve as mesmas duas linhas com sku e nome: OFF-003, A4 paper ream, 2 e TOL-001, Screwdriver set, 1.

## Erros comuns

Copiar nomes para todas as tabelas para evitar joins e depois deixar as cópias divergirem. Fazer join por colunas que só parecem relacionadas, como duas colunas chamadas id, em vez da chave estrangeira declarada. Esquecer a cláusula ON.

## Segurança

Joins apenas leem dados. Chaves estrangeiras declaradas documentam quais joins fazem sentido; o dataset as declara para todos os relacionamentos.

## Atividade guiada

Liste as linhas do pedido 5 só com product_id e procure cada produto à mão em products. Por fim escreva o join que devolve sku, nome e quantidade do pedido 5 e compare com a sua busca manual.

## Resumo

Os dados são divididos entre tabelas para que cada fato exista uma vez; joins casam valores de chave para combinar esses fatos de novo em uma consulta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: INNER JOIN](../inner-join/README.pt-BR.md)
