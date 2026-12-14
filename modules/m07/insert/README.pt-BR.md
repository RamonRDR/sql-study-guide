# INSERT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inserir uma ou várias linhas com lista explícita de colunas

## Pré-requisitos

[NOT NULL e DEFAULT](../../m06/not-null-default/README.pt-BR.md) e [Declarando chaves primárias e estrangeiras](../../m06/key-constraints/README.pt-BR.md).

## Conceitos

INSERT adiciona linhas. Sempre nomeie as colunas de destino: INSERT INTO tabela (colunas) VALUES (valores). A lista documenta a intenção, continua funcionando quando colunas são adicionadas e deixa as colunas omitidas receberem seus defaults. Sem ela, os valores são associados às colunas pela posição, o que quebra, em silêncio ou com erro, quando a tabela muda. Um único VALUES pode conter várias linhas separadas por vírgulas, e INSERT ... SELECT insere as linhas que uma consulta devolve.

Todo insert precisa cumprir as restrições da tabela: NOT NULL, UNIQUE, CHECK e chaves estrangeiras. Uma linha que viola alguma é rejeitada, e o comando não muda nada.

A partir deste módulo, os exemplos mudam as tabelas do dataset. Cada um roda dentro de BEGIN e ROLLBACK, para você ver a mudança e depois desfazê-la; as próximas aulas explicam transações em detalhe. Comandos que devem falhar rodam sozinhos, porque uma falha não muda nada.

## Exemplos

Uma linha e depois duas linhas em um único comando, dentro de uma transação que é desfeita:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SELECT category_id, name FROM categories WHERE category_id = 5;
INSERT INTO customers (customer_id, name, email) VALUES (6, 'Felipe Trial', 'felipe@example.com'), (7, 'Gina Draft', 'gina@example.com');
SELECT COUNT(*) AS customers FROM customers;
ROLLBACK;
```

Um produto cujo fornecedor vem de uma consulta:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) SELECT 13, 'LGT-001', 'Desk lamp', 5, supplier_id, 2590 FROM suppliers WHERE name = 'Atlas Parts Co.';
SELECT sku, supplier_id, active FROM products WHERE product_id = 13;
ROLLBACK;
```

Sem lista de colunas, um nome de categoria duplicado e uma categoria inexistente:

```sql
INSERT INTO categories VALUES ('Lighting');
INSERT INTO categories (category_id, name) VALUES (5, 'Cables');
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
```

## Resultados esperados

Dentro da transação, a categoria 5 é Lighting e a contagem de clientes é 7. O produto inserido devolve LGT-001, fornecedor 1 e active 1, que veio do default da coluna. Depois do ROLLBACK o dataset fica inalterado. Sem lista de colunas, o SQLite informa table categories has 2 columns but 1 values were supplied, e o PostgreSQL tenta colocar Lighting em category_id: invalid input syntax for type integer: "Lighting". O nome duplicado falha com UNIQUE constraint failed: categories.name ou duplicate key value violates unique constraint. O produto da categoria 5 inexistente falha com FOREIGN KEY constraint failed ou violates foreign key constraint.

## Erros comuns

Omitir a lista de colunas. Listar colunas e valores em ordens diferentes. Inserir filhas antes dos pais. Escolher chaves à mão que colidem com linhas existentes.

## Segurança

Execute estes exemplos em um banco descartável e mantenha-os dentro de BEGIN e ROLLBACK enquanto pratica. No SQLite, ligue PRAGMA foreign_keys = ON antes, ou o exemplo da categoria inexistente será aceito.

## Atividade guiada

Dentro de uma transação, adicione um armazém WH-E chamado East Hub e uma entrada de 10 unidades de STO-002 nele. Confira as duas linhas, desfaça e confirme que sumiram.

## Resumo

INSERT com lista explícita de colunas adiciona uma ou várias linhas, ou o resultado de uma consulta; restrições rejeitam linhas inválidas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: UPDATE](../update/README.pt-BR.md)
