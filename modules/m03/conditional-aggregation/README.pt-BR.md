# Agregação condicional

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir resumos em formato pivô com CASE ou FILTER

## Pré-requisitos

[GROUP BY](../group-by/README.pt-BR.md) e [Expressões CASE](../../m02/case-expressions/README.pt-BR.md).

## Conceitos

A agregação condicional calcula várias agregações filtradas em uma só passada, o que transforma linhas em colunas, como uma tabela dinâmica. Uma expressão CASE dentro da agregação decide o que cada linha contribui: SUM(CASE WHEN condição THEN 1 ELSE 0 END) conta as linhas que atendem à condição, e COUNT(CASE WHEN condição THEN 1 END) faz o mesmo porque um CASE sem ELSE produz NULL, que o COUNT ignora.

O padrão SQL também define a cláusula FILTER: COUNT(*) FILTER (WHERE condição). O PostgreSQL a suporta, e o SQLite também a partir da versão 3.30, então ela funciona nos dois motores deste guia. CASE dentro da agregação continua sendo a forma mais portável para outros motores.

## Exemplos

Pedidos por status como colunas, escritos com FILTER e com CASE, unidades que entram e saem por depósito e linhas de volume por pedido:

```sql
SELECT COUNT(*) FILTER (WHERE status = 'shipped') AS shipped, COUNT(*) FILTER (WHERE status = 'pending') AS pending, COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled FROM orders;
SELECT COUNT(CASE WHEN status = 'shipped' THEN 1 END) AS shipped, COUNT(CASE WHEN status = 'pending' THEN 1 END) AS pending, COUNT(CASE WHEN status = 'cancelled' THEN 1 END) AS cancelled FROM orders;
SELECT warehouse_id, SUM(CASE WHEN quantity > 0 THEN quantity ELSE 0 END) AS units_in, SUM(CASE WHEN quantity < 0 THEN -quantity ELSE 0 END) AS units_out FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id;
SELECT order_id, SUM(CASE WHEN quantity >= 3 THEN 1 ELSE 0 END) AS bulk_lines, COUNT(*) AS lines FROM order_items GROUP BY order_id ORDER BY order_id;
```

## Resultados esperados

As duas consultas de status devolvem 3 enviados, 2 pendentes e 1 cancelado. O depósito 1 recebeu 280 unidades e despachou 10; o depósito 2 recebeu 155 e despachou 7, incluindo o ajuste. Os pedidos 1 a 6 têm 1, 0, 1, 1, 1 e 1 linhas de volume, de 2, 2, 2, 1, 3 e 2 linhas.

## Erros comuns

Escrever SUM(CASE WHEN condição THEN 1 END) e obter NULL em vez de 0 quando nenhuma linha atende. Colocar a condição no WHERE e perder as linhas de que as outras colunas precisam. Esquecer um status e deixar linhas de fora de todas as colunas sem perceber.

## Segurança

Estas consultas apenas leem dados. Confira se as colunas de uma tabela dinâmica somam o total de linhas, para que nenhuma categoria fique de fora.

## Atividade guiada

Para cada category_id, devolva o número de produtos ativos e inativos em duas colunas, uma vez com FILTER e outra com CASE. Depois adicione uma coluna com COUNT(*) e confira que as duas colunas somam esse valor.

## Resumo

Coloque uma expressão CASE ou uma cláusula FILTER dentro de uma agregação para calcular vários resumos filtrados em uma consulta; CASE é a forma mais portável.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../count-variants/README.pt-BR.md) · [Próxima: Armadilhas de agrupamento](../grouping-pitfalls/README.pt-BR.md)
