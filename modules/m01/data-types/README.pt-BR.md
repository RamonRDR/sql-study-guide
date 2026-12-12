# Tipos de dados essenciais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Selecionar tipos numéricos, de texto, booleanos e de data/hora adequados

## Pré-requisitos

[Tabelas, linhas e colunas](../tables-rows-columns/README.pt-BR.md).

## Conceitos

Um tipo de dado define quais valores uma coluna aceita e como eles se comparam, ordenam e calculam. As famílias essenciais são inteiros, decimais exatos, números aproximados de ponto flutuante, texto, booleanos e datas ou timestamps.

Dinheiro e quantidades precisam de aritmética exata. Tipos de ponto flutuante guardam aproximações binárias, então 0.1 + 0.2 não é exatamente 0.3. Este dataset guarda preços em centavos inteiros para ser exato em qualquer motor. Datas usam texto ISO 8601, como 2026-01-20, que ordena corretamente como texto e é entendido pelos dois motores. Guarde booleanos em um tipo booleano de verdade quando existir, ou em valores 0 e 1 com restrição.

## Exemplos

Centavos inteiros exatos, uma comparação de literais decimais e um filtro de data:

```sql
SELECT sku, unit_price_cents FROM products WHERE unit_price_cents BETWEEN 1000 AND 1500 ORDER BY unit_price_cents;
SELECT 0.1 + 0.2 = 0.3 AS exact;
SELECT order_id, ordered_on FROM orders WHERE ordered_on >= '2026-01-20' ORDER BY ordered_on;
```

## Resultados esperados

A primeira consulta devolve TOL-002 com 1150 e CAB-001 com 1290. A segunda devolve 0 no SQLite, que usa ponto flutuante, e t (verdadeiro) no PostgreSQL, que trata esses literais como numeric exato. A terceira devolve os pedidos 5 (2026-01-20) e 6 (2026-01-28).

## Erros comuns

Guardar dinheiro em colunas de ponto flutuante. Guardar datas em formato local como 20/01/2026, que não ordena nem compara corretamente. Guardar números como texto e obter ordenação de texto, em que 10 vem antes de 9.

## Segurança

Estas consultas apenas leem dados. Quando você desenhar tabelas mais adiante, escolha os tipos primeiro no banco de prática e teste valores-limite.

## Atividade guiada

Para cada coluna de orders e order_items, diga a família do tipo e explique por que ela é adequada. Depois calcule de cabeça o preço de cada produto em unidades de moeda dividindo unit_price_cents por 100, e confira dois deles no dataset.

## Resumo

Escolha tipos exatos para dinheiro, datas ISO para tempo e booleanos de verdade ou flags com restrição; tipos definem valores válidos e comparações corretas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Chaves estrangeiras e relacionamentos](../foreign-keys/README.pt-BR.md) · [Próxima: Afinidade de tipos e tabelas STRICT no SQLite](../sqlite-type-affinity/README.pt-BR.md)
