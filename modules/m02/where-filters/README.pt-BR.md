# Filtrando com WHERE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Filtrar linhas com operadores de comparação e lógicos

## Pré-requisitos

[SELECT e lista de colunas](../select-columns/README.pt-BR.md).

## Conceitos

WHERE mantém as linhas cuja condição é verdadeira. Os operadores de comparação são =, o operador de diferente, maior que, menor que e suas formas com igual. Operadores lógicos combinam condições: AND exige as duas, OR exige pelo menos uma e NOT inverte uma condição.

AND tem precedência sobre OR, então a OR b AND c significa a OR (b AND c). Parênteses deixam o agrupamento desejado explícito e valem a pena sempre que AND e OR aparecem juntos.

## Exemplos

Combinando condições, invertendo uma e o efeito dos parênteses:

```sql
SELECT sku FROM products WHERE unit_price_cents > 2000 AND active = 1 ORDER BY sku;
SELECT sku FROM products WHERE category_id = 2 OR supplier_id = 2 ORDER BY sku;
SELECT sku FROM products WHERE NOT (active = 1);
SELECT COUNT(*) AS matches FROM products WHERE category_id = 1 OR category_id = 2 AND active = 0;
SELECT COUNT(*) AS matches FROM products WHERE (category_id = 1 OR category_id = 2) AND active = 0;
```

## Resultados esperados

A primeira consulta devolve CAB-003, OFF-003 e TOL-001. A segunda devolve sete produtos: CAB-001, CAB-002, OFF-001, STO-003, TOL-001, TOL-002 e TOL-003. A terceira devolve TOL-003. As duas últimas devolvem 4 e 1: sem parênteses, todos os produtos da categoria 1 entram; com eles, só o produto inativo das categorias 1 e 2.

## Erros comuns

Misturar AND e OR sem parênteses e filtrar as linhas erradas. Escrever um intervalo como uma única comparação encadeada, que o SQL não suporta. Comparar texto e números de tipos diferentes.

## Segurança

Mais adiante no guia, a cláusula WHERE também limita UPDATE e DELETE; uma condição errada ali altera as linhas erradas. Sempre teste a condição com SELECT antes.

## Atividade guiada

Escreva uma consulta para os produtos ativos do fornecedor 3 que custam 1000 centavos ou mais. Depois acrescente uma segunda condição com OR e use parênteses para que o filtro de ativos continue valendo nos dois ramos.

## Resumo

WHERE mantém as linhas cuja condição é verdadeira; combine condições com AND, OR e NOT e use parênteses para controlar o agrupamento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: SELECT e lista de colunas](../select-columns/README.pt-BR.md) · [Próxima: Filtrando valores NULL](../null-filters/README.pt-BR.md)
