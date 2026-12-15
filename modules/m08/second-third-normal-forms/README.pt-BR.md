# Segunda e terceira formas normais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar dependências parciais e transitivas

## Pré-requisitos

[Primeira forma normal](../first-normal-form/README.pt-BR.md).

## Conceitos

Uma dependência funcional A → B significa que cada valor de A determina um único valor de B: um product_id determina um nome de produto. A segunda forma normal (2FN) proíbe dependências parciais, em que uma coluna não chave depende só de parte de uma chave composta. A terceira forma normal (3FN) proíbe dependências transitivas, em que uma coluna não chave depende de outra coluna não chave.

Uma tabela achatada de itens de pedido com chave pedido e produto mostra as duas. O nome do produto depende só de product_id, que é parte da chave, e o e-mail do cliente depende de customer_id, que não é chave do item. Cada repetição é uma chance de anomalia de atualização: mude o nome em uma linha e a tabela passa a ter dois nomes para um produto. Um GROUP BY com COUNT(DISTINCT) encontra essas violações nos dados existentes.

A correção decompõe a tabela, levando cada dependência para uma tabela cuja chave é o seu determinante: os nomes dos produtos vão para uma tabela com chave product_id, e as colunas restantes do item guardam só o product_id. Com o nome guardado uma vez, um segundo nome para um produto não pode ser escrito, e uma renomeação muda todos os itens de uma vez. Uma decomposição é sem perdas quando o join das partes devolve exatamente as linhas originais. A tabela de itens restante ainda carrega as colunas do cliente; tirá-las é a atividade guiada. O dataset já está em 3FN; esta aula constrói a tabela achatada a partir dele de propósito.

## Exemplos

Construa a tabela achatada, conte suas linhas e confira as duas dependências:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
SELECT COUNT(*) AS line_rows, COUNT(DISTINCT product_id) AS products FROM order_lines_flat;
SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1;
SELECT customer_id, COUNT(DISTINCT customer_email) AS emails FROM order_lines_flat GROUP BY customer_id HAVING COUNT(DISTINCT customer_email) > 1;
```

Mude uma cópia do nome de um produto e confira de novo:

```sql
UPDATE order_lines_flat SET product_name = 'USB-C cable (1 m)' WHERE order_id = 1 AND product_id = 1;
SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1;
```

Reconstrua a tabela achatada, divida-a em uma tabela de produtos com chave e nas colunas restantes do item, e reconstrua as linhas originais a partir das duas partes:

```sql
DROP TABLE IF EXISTS order_lines_flat;
CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name, o.customer_id, c.email AS customer_email FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id JOIN customers AS c ON c.customer_id = o.customer_id;
DROP TABLE IF EXISTS line_details;
DROP TABLE IF EXISTS line_products;
CREATE TEMP TABLE line_products (product_id INTEGER PRIMARY KEY, product_name TEXT NOT NULL);
INSERT INTO line_products (product_id, product_name) SELECT DISTINCT product_id, product_name FROM order_lines_flat;
CREATE TEMP TABLE line_details (order_id INTEGER NOT NULL, product_id INTEGER NOT NULL REFERENCES line_products (product_id), quantity INTEGER NOT NULL, customer_id INTEGER NOT NULL, customer_email TEXT NOT NULL, PRIMARY KEY (order_id, product_id));
INSERT INTO line_details (order_id, product_id, quantity, customer_id, customer_email) SELECT order_id, product_id, quantity, customer_id, customer_email FROM order_lines_flat;
SELECT COUNT(*) AS rebuilt_rows FROM (SELECT d.order_id, d.product_id, d.quantity, p.product_name, d.customer_id, d.customer_email FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id) AS rebuilt;
SELECT d.order_id, d.product_id, d.quantity, p.product_name, d.customer_id, d.customer_email FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id EXCEPT SELECT order_id, product_id, quantity, product_name, customer_id, customer_email FROM order_lines_flat;
```

Tente guardar um segundo nome para o produto 1:

```sql
INSERT INTO line_products (product_id, product_name) VALUES (1, 'USB-C cable (1 m)');
```

Renomeie o produto no seu único lugar e confira de novo:

```sql
UPDATE line_products SET product_name = 'USB-C cable (1 m)' WHERE product_id = 1;
SELECT d.product_id, COUNT(DISTINCT p.product_name) AS names FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id GROUP BY d.product_id HAVING COUNT(DISTINCT p.product_name) > 1;
```

## Resultados esperados

A tabela achatada tem 12 linhas para 11 produtos, então um nome está guardado duas vezes. As duas verificações de dependência não devolvem linhas no início. Depois do update, o produto 1 tem 2 nomes diferentes, que é a anomalia. O join das duas partes reconstrói 12 linhas, e a consulta com EXCEPT não devolve linhas, então elas são exatamente os itens originais. Um segundo nome para o produto 1 falha com UNIQUE constraint failed: line_products.product_id ou duplicate key value violates unique constraint. Depois da renomeação, a verificação de nomes não devolve linhas: a anomalia não pode mais acontecer.

## Erros comuns

Copiar colunas descritivas para tabelas de itens por conveniência. Tratar uma verificação de dependência que passa hoje como prova do projeto. Decompor por uma coluna que não é determinante, o que perde ou inventa linhas. Normalizar sem conhecer as dependências reais.

## Segurança

As tabelas achatada e decomposta são cópias temporárias; o dataset é apenas lido.

## Atividade guiada

Escreva a verificação de dependência de customer_email na tabela achatada depois de mudar o e-mail de uma linha. Depois decomponha as colunas do cliente em uma tabela própria e prove com um join que a decomposição é sem perdas.

## Resumo

A 2FN elimina dependências parciais e a 3FN elimina as transitivas; decomponha cada dependência em uma tabela cuja chave é o seu determinante e confira que o join não perde linhas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Primeira forma normal](../first-normal-form/README.pt-BR.md) · [Próxima: BCNF e quando parar](../bcnf-and-limits/README.pt-BR.md)
