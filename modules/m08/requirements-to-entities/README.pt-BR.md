# Dos requisitos às entidades

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar entidades, atributos e relacionamentos a partir de requisitos

## Pré-requisitos

[Declarando chaves primárias e estrangeiras](../../m06/key-constraints/README.pt-BR.md).

## Conceitos

A modelagem de dados começa por requisitos escritos em linguagem comum. Substantivos que o negócio acompanha ao longo do tempo, como cliente, pedido ou fornecedor, viram entidades candidatas, e cada entidade vira uma tabela. Fatos sobre uma entidade, como o e-mail de um cliente, viram atributos, e cada atributo vira uma coluna. Verbos que ligam entidades, como um cliente faz pedidos, viram relacionamentos, implementados com chaves estrangeiras.

Para cada relacionamento, faça duas perguntas nos dois sentidos: quantos, e é obrigatório? Cada pedido pertence a exatamente um cliente; um cliente pode fazer muitos pedidos, ou nenhum. Confira essas respostas com quem é dono do requisito e com os dados existentes, porque os dados costumam revelar regras que ninguém escreveu.

Esta aula modela um novo requisito: compras. O negócio compra produtos de fornecedores; cada pedido de compra tem um fornecedor, uma data, um status e uma ou mais linhas, e cada linha cita um produto e uma quantidade positiva. O modelo é construído em tabelas temporárias, então o dataset não muda. Em um schema permanente, supplier_id e product_id referenciariam as tabelas do dataset; tabelas temporárias do SQLite só podem referenciar outras tabelas temporárias, então essas duas chaves não são declaradas aqui.

## Exemplos

Teste duas suposições sobre o modelo existente contra os dados:

```sql
SELECT COUNT(*) AS orders_without_customer FROM orders WHERE customer_id IS NULL;
SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id HAVING COUNT(*) > 1 ORDER BY customer_id;
```

O requisito de compras como entidades e relacionamentos:

```text
suppliers       (1) ---- (0..*) purchase_orders
purchase_orders (1) ---- (1..*) purchase_lines (0..*) ---- (1) products
```

O modelo como tabelas, com um pedido de compra e duas linhas:

```sql
DROP TABLE IF EXISTS purchase_lines;
DROP TABLE IF EXISTS purchase_orders;
CREATE TEMP TABLE purchase_orders (purchase_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, ordered_on DATE NOT NULL, status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'received')));
CREATE TEMP TABLE purchase_lines (purchase_id INTEGER NOT NULL REFERENCES purchase_orders (purchase_id), line_no INTEGER NOT NULL, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL CHECK (quantity > 0), PRIMARY KEY (purchase_id, line_no));
INSERT INTO purchase_orders (purchase_id, supplier_id, ordered_on) VALUES (1, 2, '2026-02-03');
INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (1, 1, 1, 30), (1, 2, 12, 50);
SELECT po.purchase_id, po.status, pl.line_no, pl.product_id, pl.quantity FROM purchase_orders AS po JOIN purchase_lines AS pl ON pl.purchase_id = po.purchase_id ORDER BY pl.line_no;
```

Uma linha para um pedido de compra que não existe:

```sql
INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (2, 1, 5, 10);
```

## Resultados esperados

Nenhum pedido está sem cliente, e os clientes 1 e 2 têm dois pedidos cada, então um cliente pode ter muitos pedidos. O modelo de compras devolve a compra 1, com status open vindo do default, e linhas do produto 1 (30 unidades) e do produto 12 (50 unidades). A linha órfã falha com FOREIGN KEY constraint failed ou violates foreign key constraint.

## Erros comuns

Transformar todo substantivo em tabela, incluindo valores como um status, que cabem em uma coluna com CHECK. Guardar um relacionamento como texto em vez de chave. Pular a pergunta sobre se um relacionamento é obrigatório. Confiar em requisitos sem conferir dados reais.

## Segurança

Modele em tabelas temporárias ou em um banco descartável. As consultas ao dataset apenas o leem.

## Atividade guiada

Amplie o modelo de compras com recebimentos: uma linha de compra pode ser recebida em várias entregas, cada uma com data e quantidade. Escreva as frases do requisito, liste entidades, atributos e relacionamentos e crie a tabela temporária.

## Resumo

Requisitos fornecem entidades, atributos e relacionamentos; pergunte quantos e se cada relacionamento é obrigatório, e confira as respostas nos dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Diagramas ER e cardinalidade](../er-diagrams/README.pt-BR.md)
