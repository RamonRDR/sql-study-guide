# COUNT(*), COUNT(coluna) e COUNT(DISTINCT)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher a forma de COUNT que responde à pergunta feita

## Pré-requisitos

[Funções de agregação](../aggregate-functions/README.pt-BR.md).

## Conceitos

COUNT tem três formas que respondem a perguntas diferentes. COUNT(*) conta linhas. COUNT(coluna) conta as linhas em que a coluna não é NULL. COUNT(DISTINCT coluna) conta os valores diferentes e não NULL da coluna.

Comece pela pergunta. Quantas movimentações aconteceram é COUNT(*). Quantos produtos se movimentaram é COUNT(DISTINCT product_id), porque um produto pode se movimentar muitas vezes. Quantos fornecedores têm telefone cadastrado é COUNT(phone). Esta aula reutiliza a tabela temporária supplier_contacts da aula de filtros de NULL.

## Exemplos

Crie a tabela temporária; se ela ainda existir da aula de filtros de NULL na mesma conexão, o DROP a remove antes:

```sql
DROP TABLE IF EXISTS supplier_contacts;
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

Linhas versus valores distintos, compradores entre os pedidos, linhas de pedido e contagem com NULL:

```sql
SELECT COUNT(*) AS movements, COUNT(DISTINCT product_id) AS products_moved, COUNT(DISTINCT warehouse_id) AS warehouses FROM stock_movements;
SELECT COUNT(DISTINCT customer_id) AS buyers FROM orders;
SELECT COUNT(*) AS lines, COUNT(DISTINCT product_id) AS products, COUNT(DISTINCT order_id) AS orders FROM order_items;
SELECT COUNT(*) AS contacts, COUNT(phone) AS with_phone, COUNT(DISTINCT notes) AS distinct_notes FROM supplier_contacts;
```

## Resultados esperados

A consulta de movimentações devolve 20 movimentações, 12 produtos e 2 depósitos. A tabela orders tem 4 compradores diferentes: o cliente 5 nunca fez pedido. A consulta de linhas de pedido devolve 12 linhas, 11 produtos e 6 pedidos, porque o produto 1 aparece em dois pedidos. A consulta de contatos devolve 3 contatos, 1 com telefone e 1 observação distinta: valores NULL não são contados.

## Erros comuns

Usar COUNT(*) quando a pergunta pede entidades distintas. Usar COUNT(coluna) para contar linhas e perder as linhas com NULL. Esperar que COUNT(DISTINCT coluna) conte NULL como um valor.

## Segurança

Estas consultas apenas leem dados. A tabela temporária desaparece quando a conexão fecha e não altera o dataset.

## Atividade guiada

Escreva uma consulta que devolva o número de pedidos, o número de clientes que fizeram pedido e o número de status diferentes na tabela orders. Para cada coluna, escreva a pergunta que ela responde.

## Resumo

COUNT(*) conta linhas, COUNT(coluna) conta valores não NULL e COUNT(DISTINCT coluna) conta valores diferentes não NULL; escolha a forma a partir da pergunta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtrando grupos com HAVING](../having/README.pt-BR.md) · [Próxima: Agregação condicional](../conditional-aggregation/README.pt-BR.md)
