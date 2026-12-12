# LIMIT e OFFSET

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Paginar resultados e explicar por que a ordenação estável é necessária

## Pré-requisitos

[Ordenando com ORDER BY](../order-by/README.pt-BR.md).

## Conceitos

LIMIT limita a quantidade de linhas e OFFSET pula linhas antes de devolvê-las; juntos eles paginam um resultado. A paginação só é correta com um ORDER BY que identifique as linhas de forma única; caso contrário, uma linha pode aparecer em duas páginas ou em nenhuma.

OFFSET ainda lê e descarta as linhas puladas, então páginas profundas ficam mais lentas. A paginação por chave (keyset) pede as linhas depois da última chave vista, por exemplo sku maior que o último sku da página anterior, e continua rápida. O padrão SQL também define FETCH FIRST n ROWS ONLY, que o PostgreSQL suporta; LIMIT funciona nos dois motores.

## Exemplos

Páginas de quatro produtos por sku, uma página por chave e um desempate em valor repetido:

```sql
SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 4;
SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 8;
SELECT sku FROM products WHERE sku > 'OFF-003' ORDER BY sku LIMIT 3;
SELECT order_id, product_id, quantity FROM order_items ORDER BY quantity DESC, order_id, product_id LIMIT 3;
```

## Resultados esperados

A página dois devolve OFF-002, OFF-003, STO-001 e STO-002. A página três devolve STO-003, TOL-001, TOL-002 e TOL-003. A consulta por chave devolve STO-001, STO-002 e STO-003. A última devolve o pedido 6 produto 11 (6), o pedido 1 produto 7 (5) e o pedido 4 produto 10 (4).

## Erros comuns

Paginar sem ORDER BY. Ordenar só por uma coluna com valores repetidos, como quantity, e obter páginas instáveis. Calcular o OFFSET como número da página vezes o tamanho da página; com páginas numeradas a partir de um, o OFFSET é (número da página - 1) vezes o tamanho da página, então a página dois de quatro linhas usa OFFSET 4.

## Segurança

LIMIT não é rede de proteção para UPDATE ou DELETE; esses comandos precisam de uma cláusula WHERE correta.

## Atividade guiada

Escreva a consulta da página três de pedidos, dois por página, ordenados por ordered_on e order_id. Depois reescreva-a como consulta por chave usando a última linha da página dois.

## Resumo

LIMIT e OFFSET só paginam com uma ordem única e estável; prefira paginação por chave para páginas profundas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ordenando com ORDER BY](../order-by/README.pt-BR.md) · [Próxima: DISTINCT e duplicatas](../distinct/README.pt-BR.md)
