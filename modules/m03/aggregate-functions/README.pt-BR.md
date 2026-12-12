# Funções de agregação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar COUNT, SUM, AVG, MIN e MAX e explicar como tratam NULL

## Pré-requisitos

[Filtrando com WHERE](../../m02/where-filters/README.pt-BR.md).

## Conceitos

Uma função de agregação lê muitas linhas e devolve um único valor. COUNT conta, SUM soma, AVG calcula a média aritmética, e MIN e MAX devolvem o menor e o maior valor. Sem GROUP BY, todo o resultado filtrado é um único grupo, então a consulta devolve exatamente uma linha.

Agregações sobre uma coluna ignoram valores NULL: SUM, AVG, MIN, MAX e COUNT de uma coluna só enxergam as linhas em que a coluna tem valor. COUNT(*) conta linhas, seja qual for o conteúdo. Sobre zero linhas, COUNT devolve 0 e as outras agregações devolvem NULL; COALESCE transforma esse NULL em um valor como 0 quando o relatório precisa de um.

O dataset declara todas as colunas como NOT NULL, então esta aula cria uma pequena tabela temporária, stock_counts, em que uma contagem está faltando. O tipo de AVG muda por motor: o SQLite devolve um número de ponto flutuante, enquanto o PostgreSQL devolve um valor numeric exato com muitas casas decimais. ROUND mantém o significado portável, mas a exibição ainda difere: 1723.0 no SQLite e 1723 no PostgreSQL.

## Exemplos

Crie a tabela temporária; o DROP permite executar a preparação de novo na mesma conexão:

```sql
DROP TABLE IF EXISTS stock_counts;
CREATE TEMP TABLE stock_counts (product_id INTEGER PRIMARY KEY, counted INTEGER);
INSERT INTO stock_counts (product_id, counted) VALUES (1, 10), (2, NULL), (3, 4);
```

Agregações com um NULL, agregações sobre o catálogo, a média de uma categoria e uma entrada vazia:

```sql
SELECT COUNT(*) AS row_count, COUNT(counted) AS counted_rows, SUM(counted) AS total, AVG(counted) AS average, MIN(counted) AS lowest, MAX(counted) AS highest FROM stock_counts;
SELECT COUNT(*) AS products, MIN(unit_price_cents) AS cheapest, MAX(unit_price_cents) AS dearest, SUM(unit_price_cents) AS price_sum FROM products;
SELECT AVG(unit_price_cents) AS avg_price FROM products WHERE category_id = 1;
SELECT ROUND(AVG(unit_price_cents)) AS avg_price FROM products WHERE category_id = 1;
SELECT SUM(quantity) AS units, COUNT(*) AS lines FROM order_items WHERE product_id = 99;
SELECT COALESCE(SUM(quantity), 0) AS units FROM order_items WHERE product_id = 99;
```

## Resultados esperados

A primeira consulta devolve 3 linhas, 2 linhas contadas, total 14, menor 4 e maior 10; a média é 7.0 no SQLite e 7.0000000000000000 no PostgreSQL, porque a linha com NULL é ignorada. A consulta do catálogo devolve 12 produtos, 450, 3490 e 17650. A média da categoria 1 é 1723.3333333333333 no SQLite e 1723.3333333333333333 no PostgreSQL; arredondada, é 1723.0 e 1723. Nenhuma linha de pedido tem o produto 99, então SUM devolve NULL e COUNT devolve 0; com COALESCE o resultado é 0.

## Erros comuns

Esperar que AVG de uma coluna conte linhas NULL como zero. Esperar que SUM de um resultado vazio seja 0 em vez de NULL. Comparar resultados de AVG como texto entre motores, em que o número de casas decimais difere. Somar preços em ponto flutuante em vez de centavos inteiros.

## Segurança

Agregações apenas leem dados. A tabela temporária desaparece quando a conexão fecha e não altera o dataset.

## Atividade guiada

Escreva uma consulta que devolva o número de linhas de pedido, o total de unidades e a maior quantidade em uma única linha da tabela order_items. Depois filtre para o pedido 5 e confira o resultado à mão.

## Resumo

COUNT, SUM, AVG, MIN e MAX transformam muitas linhas em um valor, ignoram NULL em colunas e devolvem NULL sobre entrada vazia, exceto COUNT; arredonde AVG quando os motores precisam concordar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: GROUP BY](../group-by/README.pt-BR.md)
