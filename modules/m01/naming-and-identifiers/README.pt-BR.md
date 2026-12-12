# Nomenclatura e identificadores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar nomenclatura consistente, regras de aspas e sensibilidade a maiúsculas por dialeto

## Pré-requisitos

[Tabelas, linhas e colunas](../tables-rows-columns/README.pt-BR.md).

## Conceitos

Identificadores dão nome a tabelas, colunas e outros objetos. Uma convenção consistente, como snake_case em minúsculas com nomes de tabela no plural, deixa os schemas fáceis de ler; este dataset a segue. Evite palavras reservadas e espaços nos nomes.

Identificadores sem aspas não diferenciam maiúsculas nos dois motores, mas de formas diferentes: o PostgreSQL os converte para minúsculas, enquanto o SQLite os compara sem considerar maiúsculas. Aspas duplas criam um identificador entre aspas: o PostgreSQL passa a exigir as maiúsculas exatas, então "SKU" não é o mesmo que sku. O SQLite continua comparando sem diferenciar maiúsculas. Identificadores entre aspas permitem espaços, o que é útil em aliases de exibição.

## Exemplos

Nomes sem aspas em maiúsculas, um nome entre aspas em maiúsculas e um alias entre aspas:

```sql
SELECT SKU FROM PRODUCTS WHERE PRODUCT_ID = 1;
SELECT "SKU" FROM products WHERE product_id = 1;
SELECT sku AS "Product Code" FROM products WHERE product_id = 1;
```

## Resultados esperados

A primeira e a terceira consultas devolvem CAB-001 nos dois motores; a terceira rotula a coluna como Product Code. A segunda devolve CAB-001 no SQLite, mas falha no PostgreSQL com column "SKU" does not exist, porque o nome entre aspas mantém as maiúsculas.

## Erros comuns

Criar objetos com nomes entre aspas misturando maiúsculas e minúsculas, que depois precisam de aspas para sempre no PostgreSQL. Usar aspas duplas para valores de texto. Dar a uma coluna o nome de uma palavra reservada, como order ou user.

## Segurança

Estas consultas apenas leem dados. Combine uma convenção de nomes antes de criar tabelas, porque renomear depois afeta todas as consultas.

## Atividade guiada

Reescreva três nomes inventados, como Order Date, customerEmail e USER, na convenção deste guia. Depois explique quais precisariam de aspas no PostgreSQL e por quê.

## Resumo

Use snake_case em minúsculas sem aspas; identificadores entre aspas mantêm as maiúsculas exatas no PostgreSQL e funcionam melhor como aliases de exibição.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: NULL e lógica de três valores](../null-semantics/README.pt-BR.md)
