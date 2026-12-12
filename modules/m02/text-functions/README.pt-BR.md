# Funções de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar funções de concatenação, tamanho, caixa, remoção de espaços e substring por dialeto

## Pré-requisitos

[SELECT e lista de colunas](../select-columns/README.pt-BR.md).

## Conceitos

O operador padrão de concatenação são duas barras verticais e funciona no SQLite e no PostgreSQL. upper e lower mudam maiúsculas e minúsculas, length conta caracteres, trim remove espaços nas pontas, substr extrai parte de um texto a partir de uma posição que começa em 1 e replace substitui texto.

Concatenar NULL resulta em NULL nos dois motores. O PostgreSQL também oferece concat, que ignora NULL; o SQLite só acrescentou concat na versão 3.44, acima do mínimo deste guia, então as aulas usam o operador com COALESCE quando um valor pode faltar.

## Exemplos

Concatenação, maiúsculas, tamanho, remoção de espaços, substrings e substituição:

```sql
SELECT sku || ' - ' || name AS label FROM products WHERE product_id = 4;
SELECT upper(name) AS upper_name, lower(sku) AS lower_sku, length(name) AS name_length FROM products WHERE product_id = 5;
SELECT '[' || trim('  boxed  ') || ']' AS trimmed;
SELECT substr(sku, 1, 3) AS prefix FROM products WHERE product_id = 10;
SELECT replace(sku, '-', '') AS compact_sku FROM products WHERE product_id = 1;
SELECT 'A' || NULL || 'B' AS joined;
```

## Resultados esperados

As consultas devolvem TOL-001 - Screwdriver set; TAPE MEASURE 5 M, tol-002 e 16; [boxed]; STO; CAB001; e NULL na última, porque qualquer parte NULL torna toda a concatenação NULL.

## Erros comuns

Usar o sinal de mais para juntar textos, como outros dialetos fazem, mas não estes motores. Esquecer que substr conta a partir de 1. Esperar que length conte bytes: os dois motores contam caracteres para texto.

## Segurança

Funções de texto só moldam o resultado. Nunca monte comandos SQL concatenando entrada de usuário; use parâmetros.

## Atividade guiada

Monte um rótulo como CAB-001 (Cables) para cada produto da categoria 1 concatenando o sku e um nome de categoria fixo. Depois extraia a parte numérica de cada sku com substr.

## Resumo

Use o operador de concatenação, upper, lower, length, trim, substr e replace; proteja-se de NULL com COALESCE.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Expressões CASE](../case-expressions/README.pt-BR.md) · [Próxima: Funções de data e hora](../date-time-functions/README.pt-BR.md)
