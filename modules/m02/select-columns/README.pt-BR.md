# SELECT e lista de colunas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Selecionar colunas explícitas, expressões e aliases em vez de SELECT *

## Pré-requisitos

[Tabelas, linhas e colunas](../../m01/tables-rows-columns/README.pt-BR.md).

## Conceitos

A lista do SELECT indica as colunas e expressões que o resultado deve ter, em ordem. Listar colunas explicitamente documenta a intenção, devolve só o necessário e continua funcionando quando alguém acrescenta uma coluna à tabela. SELECT * é prático para uma primeira olhada, mas frágil em código de aplicação e relatórios.

Uma expressão calcula um valor por linha, como quantity * unit_price_cents. Um alias, escrito com AS, dá nome a uma coluna do resultado. Aliases deixam o resultado legível e dão um nome estável a colunas calculadas; eles não renomeiam nada na tabela.

## Exemplos

Uma coluna calculada com alias e duas colunas renomeadas:

```sql
SELECT order_id, product_id, quantity * unit_price_cents AS line_total_cents FROM order_items WHERE order_id = 1 ORDER BY product_id;
SELECT sku AS code, name AS product_name FROM products WHERE product_id = 3;
```

## Resultados esperados

A primeira consulta devolve duas linhas do pedido 1: produto 1 com 2580 centavos e produto 7 com 2250 centavos. A segunda devolve CAB-003 e HDMI cable 2 m com os nomes code e product_name.

## Erros comuns

Usar SELECT * em consultas salvas e quebrar quando as colunas mudam. Esquecer o AS e criar um alias por acidente, por exemplo quando falta uma vírgula entre dois nomes de coluna. Esperar que um alias definido no SELECT possa ser usado no WHERE: o WHERE é avaliado antes do SELECT.

## Segurança

SELECT apenas lê. Prefira colunas explícitas também para não expor colunas sensíveis que uma tabela venha a ganhar.

## Atividade guiada

Escreva uma consulta que devolva o sku de cada produto e o preço em unidades inteiras de moeda, como unit_price_cents dividido por 100, com o nome price_units. Depois reescreva um SELECT * em customers como uma lista explícita de colunas.

## Resumo

Liste as colunas de que precisa, calcule valores com expressões e dê nomes com AS; evite SELECT * fora de explorações rápidas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Filtrando com WHERE](../where-filters/README.pt-BR.md)
