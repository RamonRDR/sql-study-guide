# Relacionamentos muitos-para-muitos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar relacionamentos muitos-para-muitos com tabelas associativas

## Pré-requisitos

[Diagramas ER e cardinalidade](../er-diagrams/README.pt-BR.md).

## Conceitos

Em um relacionamento muitos-para-muitos, cada linha de um lado se relaciona com muitas linhas do outro, e vice-versa. Um pedido contém muitos produtos, e um produto aparece em muitos pedidos. Uma coluna não consegue guardar isso, e uma lista em uma coluna quebra a primeira forma normal. A resposta relacional é uma tabela de junção, também chamada de associativa ou de ligação, com uma chave estrangeira para cada lado e uma linha por par.

Faça do par a chave primária, ou declare-o UNIQUE, para que o mesmo par não possa ser guardado duas vezes. Uma tabela de junção costuma carregar atributos do próprio relacionamento: order_items guarda a quantidade e o preço unitário no momento do pedido, que não pertencem só ao pedido nem só ao produto. Consultas atravessam um relacionamento muitos-para-muitos com dois joins.

## Exemplos

Os pedidos que contêm CAB-001, pela tabela de junção order_items:

```sql
SELECT o.order_id, p.sku FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE p.sku = 'CAB-001' ORDER BY o.order_id;
```

Tags de produtos, como relacionamento muitos-para-muitos:

```text
products (1) ---- (0..*) product_tags (0..*) ---- (1) tags
```

Crie e preencha as tabelas de tags e depois encontre os produtos volumosos e conte as tags por produto:

```sql
DROP TABLE IF EXISTS product_tags;
DROP TABLE IF EXISTS tags;
CREATE TEMP TABLE tags (tag_id INTEGER PRIMARY KEY, label TEXT NOT NULL UNIQUE);
CREATE TEMP TABLE product_tags (product_id INTEGER NOT NULL, tag_id INTEGER NOT NULL REFERENCES tags (tag_id), PRIMARY KEY (product_id, tag_id));
INSERT INTO tags (tag_id, label) VALUES (1, 'fragile'), (2, 'bulky'), (3, 'bestseller');
INSERT INTO product_tags (product_id, tag_id) VALUES (1, 3), (3, 1), (9, 2), (10, 2), (10, 3);
SELECT p.sku FROM products AS p JOIN product_tags AS pt ON pt.product_id = p.product_id JOIN tags AS t ON t.tag_id = pt.tag_id WHERE t.label = 'bulky' ORDER BY p.sku;
SELECT pt.product_id, COUNT(*) AS tag_count FROM product_tags AS pt GROUP BY pt.product_id ORDER BY pt.product_id;
```

O mesmo par duas vezes:

```sql
INSERT INTO product_tags (product_id, tag_id) VALUES (10, 3);
```

## Resultados esperados

CAB-001 aparece nos pedidos 1 e 6. Os produtos volumosos são OFF-003 e STO-001. Os produtos 1, 3 e 9 têm uma tag cada e o produto 10 tem duas. O par repetido falha com UNIQUE constraint failed: product_tags.product_id, product_tags.tag_id ou duplicate key value violates unique constraint.

## Erros comuns

Guardar uma lista de chaves em uma coluna. Esquecer o par único, o que deixa duplicados contarem em dobro nos relatórios. Colocar atributos do relacionamento, como a quantidade, em uma das duas tabelas de entidade. Fazer o join pela tabela de junção com só uma das duas condições.

## Segurança

As tabelas de tags são temporárias; a consulta de junção apenas lê o dataset.

## Atividade guiada

Modele quais armazéns estocam quais produtos, com um estoque mínimo por par. Crie a tabela de junção temporária com chave primária composta, adicione três linhas e liste os produtos estocados em WH-N.

## Resumo

Uma tabela de junção com uma chave estrangeira por lado e um par único implementa um relacionamento muitos-para-muitos e pode guardar atributos desse relacionamento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Diagramas ER e cardinalidade](../er-diagrams/README.pt-BR.md) · [Próxima: Primeira forma normal](../first-normal-form/README.pt-BR.md)
