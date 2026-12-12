# Armadilhas de agrupamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar colunas não agregadas, resultados ambíguos e o comportamento de colunas soltas no SQLite

## Pré-requisitos

[GROUP BY](../group-by/README.pt-BR.md).

## Conceitos

O SQLite aceita colunas soltas (bare columns): colunas da lista do SELECT que não estão agrupadas nem agregadas. Quando a consulta tem um único MIN ou MAX, o SQLite pega as colunas soltas da linha que contém esse valor; nos outros casos escolhe uma linha arbitrária do grupo. O PostgreSQL segue o padrão e rejeita a consulta. Código portável nunca depende de colunas soltas; encontrar a linha por trás de um máximo é assunto dos módulos de subconsultas e de funções de janela.

O SQLite também permite que HAVING e GROUP BY usem um alias definido na lista do SELECT, enquanto o PostgreSQL rejeita alias no HAVING porque o alias é definido depois na ordem lógica. Repita a agregação. Por fim, a divisão inteira trunca: SUM dividido por COUNT de colunas inteiras descarta a fração nos dois motores, enquanto AVG a mantém.

## Exemplos

Uma coluna solta, sua forma portável, um alias no HAVING, sua forma portável e uma média calculada por divisão inteira:

```sql
SELECT category_id, sku, MAX(unit_price_cents) AS top_price FROM products GROUP BY category_id ORDER BY category_id;
SELECT category_id, MAX(unit_price_cents) AS top_price FROM products GROUP BY category_id ORDER BY category_id;
SELECT category_id, COUNT(*) AS product_count FROM products GROUP BY category_id HAVING product_count > 2 ORDER BY category_id;
SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id HAVING COUNT(*) > 2 ORDER BY category_id;
SELECT SUM(quantity) / COUNT(*) AS avg_units FROM order_items;
SELECT AVG(quantity) AS avg_units FROM order_items;
```

## Resultados esperados

A consulta com coluna solta devolve CAB-003, TOL-001, OFF-003 e STO-001 com 2190, 3490, 2490 e 1990 no SQLite; o PostgreSQL falha com column products.sku must appear in the GROUP BY clause or be used in an aggregate function. A forma portável devolve os mesmos preços nos dois motores. O alias no HAVING devolve quatro categorias com 3 produtos no SQLite; o PostgreSQL falha com column product_count does not exist. Repetir COUNT(*) funciona nos dois. A divisão inteira devolve 2 nos dois motores; AVG devolve 2.5833333333333335 no SQLite e 2.5833333333333333 no PostgreSQL.

## Erros comuns

Confiar em uma consulta que roda no SQLite e falha em outros motores. Ler uma coluna solta como se viesse de uma linha significativa quando a consulta tem mais de uma agregação. Usar alias no HAVING. Calcular média com divisão inteira.

## Segurança

Execute as consultas que você pretende compartilhar em todos os motores que você suporta; os smoke tests deste guia fazem exatamente isso para cada comando publicado.

## Atividade guiada

Reescreva SELECT supplier_id, sku, COUNT(*) AS products FROM products GROUP BY supplier_id para que seja válida no PostgreSQL, mantendo uma linha por fornecedor. Depois calcule o preço médio da categoria 2 com AVG e com SUM dividido por COUNT e compare.

## Resumo

Selecione só colunas agrupadas ou agregadas, repita agregações em vez de usar alias no HAVING e use AVG em vez de divisão inteira; o SQLite aceita coisas que o PostgreSQL rejeita.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Agregação condicional](../conditional-aggregation/README.pt-BR.md) · [Próxima: Construindo relatórios de resumo](../summary-reports/README.pt-BR.md)
