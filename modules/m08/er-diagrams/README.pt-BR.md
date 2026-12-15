# Diagramas ER e cardinalidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Desenhar diagramas ER com cardinalidade e opcionalidade

## Pré-requisitos

[Dos requisitos às entidades](../requirements-to-entities/README.pt-BR.md).

## Conceitos

Um diagrama entidade-relacionamento (ER) desenha entidades como caixas e relacionamentos como linhas. Cada ponta de uma linha informa a cardinalidade, quantas linhas podem estar relacionadas, e a opcionalidade, se pelo menos uma é obrigatória. Este guia escreve as duas como um intervalo: (1) significa exatamente um, (0..1) no máximo um, (0..*) qualquer quantidade incluindo nenhuma e (1..*) pelo menos um. Pé de galinha e outras notações mostram os mesmos fatos com símbolos.

O diagrama é um modelo de regras, e só algumas regras são aplicadas pelo schema. Uma chave estrangeira NOT NULL aplica o lado (1): cada pedido tem exatamente um cliente. Nada no schema obriga um pedido a ter pelo menos um item; esse (1..*) é uma regra de negócio que a aplicação precisa manter. Um relacionamento um-para-um é aplicado tornando a chave estrangeira também a chave primária, ou UNIQUE, na tabela dependente. Consultas podem testar o que o diagrama afirma sobre os dados atuais.

## Exemplos

O dataset como diagrama ER:

```text
categories (1) ---- (0..*) products (0..*) ---- (1) suppliers
customers  (1) ---- (0..*) orders
orders     (1) ---- (1..*) order_items (0..*) ---- (1) products
products   (1) ---- (0..*) stock_movements (0..*) ---- (1) warehouses
```

Clientes sem pedidos e o menor e o maior número de produtos por categoria:

```sql
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id);
SELECT MIN(products) AS fewest, MAX(products) AS most FROM (SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id) AS per_category;
```

Um relacionamento um-para-um aplicado pela chave primária e uma segunda linha para a mesma conta:

```sql
DROP TABLE IF EXISTS account_settings;
DROP TABLE IF EXISTS accounts;
CREATE TEMP TABLE accounts (account_id INTEGER PRIMARY KEY, login TEXT NOT NULL UNIQUE);
CREATE TEMP TABLE account_settings (account_id INTEGER PRIMARY KEY REFERENCES accounts (account_id), language TEXT NOT NULL);
INSERT INTO accounts (account_id, login) VALUES (1, 'ana'), (2, 'bruno');
INSERT INTO account_settings (account_id, language) VALUES (1, 'pt-BR');
SELECT a.login, s.language FROM accounts AS a LEFT JOIN account_settings AS s ON s.account_id = a.account_id ORDER BY a.account_id;
INSERT INTO account_settings (account_id, language) VALUES (1, 'es');
```

## Resultados esperados

Elena Mock não tem pedidos, o que confirma a ponta (0..*) em orders. Toda categoria tem exatamente 3 produtos, mas o schema permitiria 0. A conta ana tem configurações pt-BR e bruno não tem nenhuma, então o lado dependente é (0..1). Uma segunda linha de configurações para a conta 1 falha com UNIQUE constraint failed: account_settings.account_id ou duplicate key value violates unique constraint.

## Erros comuns

Desenhar só o caminho feliz e esquecer a opcionalidade. Confundir uma regra do diagrama com uma restrição que o schema aplica. Modelar um-para-um com uma chave estrangeira comum e sem UNIQUE. Deixar a cardinalidade sem informar em uma das pontas.

## Segurança

Estas consultas apenas leem o dataset; o exemplo um-para-um usa tabelas temporárias.

## Atividade guiada

Desenhe o diagrama ER do modelo de compras, com cardinalidade e opcionalidade nas duas pontas de cada linha. Marque quais pontas o schema aplica e quais só a aplicação consegue manter.

## Resumo

Diagramas ER mostram entidades, relacionamentos, cardinalidade e opcionalidade; só parte do diagrama é aplicada por chaves e restrições.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Dos requisitos às entidades](../requirements-to-entities/README.pt-BR.md) · [Próxima: Relacionamentos muitos-para-muitos](../many-to-many/README.pt-BR.md)
