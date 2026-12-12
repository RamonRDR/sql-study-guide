# Expressões CASE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Derivar categorias e rótulos com expressões CASE

## Pré-requisitos

[Filtrando com WHERE](../where-filters/README.pt-BR.md).

## Conceitos

Uma expressão CASE devolve um valor escolhido por condições e pode aparecer onde quer que caiba um valor. Um CASE pesquisado testa condições em ordem e usa a primeira verdadeira. Um CASE simples compara uma expressão com vários valores. ELSE dá o valor quando nada corresponde; sem ELSE o resultado é NULL.

CASE deriva categorias e rótulos sem alterar os dados guardados, por exemplo faixas de preço para um relatório ou nomes legíveis para códigos de status.

## Exemplos

Um CASE pesquisado, um CASE simples e um CASE sem ELSE:

```sql
SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'premium' WHEN unit_price_cents >= 1000 THEN 'standard' ELSE 'budget' END AS price_band FROM products WHERE category_id = 1 OR category_id = 3 ORDER BY sku;
SELECT order_id, CASE status WHEN 'shipped' THEN 'done' WHEN 'pending' THEN 'open' ELSE 'closed' END AS stage FROM orders ORDER BY order_id;
SELECT sku, CASE WHEN active = 0 THEN 'inactive' END AS flag FROM products WHERE category_id = 2 ORDER BY sku;
```

## Resultados esperados

A primeira consulta rotula CAB-001 e CAB-002 como standard, CAB-003 como premium, OFF-001 e OFF-002 como budget e OFF-003 como premium. A segunda devolve done, done, open, closed, done e open para os pedidos 1 a 6. A terceira devolve NULL para TOL-001 e TOL-002 e inactive para TOL-003.

## Erros comuns

Ordenar as condições da mais ampla para a mais estreita, de modo que os ramos seguintes nunca correspondem. Esquecer o ELSE e receber NULLs inesperados. Devolver valores de tipos diferentes em ramos diferentes.

## Segurança

CASE só calcula valores no resultado; os dados guardados não mudam.

## Atividade guiada

Rotule cada movimentação de estoque como entrada quando quantity é positiva e saída caso contrário, e acrescente um terceiro rótulo para ajustes com base na coluna reason. Confira se toda linha recebe um rótulo.

## Resumo

CASE devolve o valor do primeiro ramo que corresponde, ou do ELSE, ou NULL; use-o para derivar rótulos sem alterar dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: DISTINCT e duplicatas](../distinct/README.pt-BR.md) · [Próxima: Funções de texto](../text-functions/README.pt-BR.md)
