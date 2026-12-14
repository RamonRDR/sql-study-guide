# Savepoints e recuperação de erros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar savepoints para rollback parcial

## Pré-requisitos

[Transações e ACID](../transactions/README.pt-BR.md).

## Conceitos

Um savepoint marca um ponto dentro de uma transação. ROLLBACK TO SAVEPOINT nome desfaz o trabalho feito depois desse ponto e mantém a transação e o trabalho anterior. RELEASE SAVEPOINT nome remove a marca e mantém o trabalho. Os dois motores suportam savepoints com a mesma sintaxe; no SQLite, um SAVEPOINT fora de uma transação também inicia uma.

Savepoints são a forma de se recuperar de um erro sem perder a transação inteira. No PostgreSQL, voltar a um savepoint criado antes do comando que falhou limpa o estado abortado, e a transação pode continuar. No SQLite a transação não é abortada, mas o mesmo padrão desfaz qualquer trabalho parcial de forma limpa. Voltar a um savepoint que não existe é um erro.

## Exemplos

Desfaça só o produto e mantenha a categoria:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SAVEPOINT before_products;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
ROLLBACK TO SAVEPOINT before_products;
SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products;
ROLLBACK;
```

Mantenha os dois liberando o savepoint:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SAVEPOINT before_products;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
RELEASE SAVEPOINT before_products;
SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products;
ROLLBACK;
```

Recupere-se de um comando que falhou e continue:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
SAVEPOINT before_move_in;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment');
ROLLBACK TO SAVEPOINT before_move_in;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
```

Um savepoint que nunca foi criado:

```sql
BEGIN;
ROLLBACK TO SAVEPOINT never_created;
ROLLBACK;
```

## Resultados esperados

Depois de ROLLBACK TO SAVEPOINT há 5 categorias e 12 produtos; depois de RELEASE há 5 categorias e 13 produtos. No exemplo de recuperação, o INSERT ruim falha, o retorno a before_move_in o limpa e o INSERT corrigido funciona: o estoque mostra 43 no armazém 1 e 5 no armazém 2 antes do ROLLBACK final. O savepoint inexistente falha com no such savepoint: never_created ou savepoint "never_created" does not exist.

## Erros comuns

Esperar que ROLLBACK TO SAVEPOINT termine a transação. Esquecer que RELEASE não confirma nada. Reutilizar o mesmo nome de savepoint para propósitos diferentes. Tentar continuar no PostgreSQL depois de um erro sem voltar a um savepoint.

## Segurança

Savepoints não substituem COMMIT nem ROLLBACK; a transação externa continua decidindo. Estes exemplos terminam com ROLLBACK.

## Atividade guiada

Dentro de uma transação, insira três clientes novos, cada um depois do seu próprio savepoint, sendo que o segundo reutiliza um e-mail existente. Recupere-se desse erro com o savepoint e confira que o primeiro e o terceiro continuam lá antes de desfazer.

## Resumo

Savepoints marcam pontos dentro de uma transação; ROLLBACK TO desfaz o trabalho posterior, RELEASE o mantém, e os dois permitem recuperar-se de erros.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Transações e ACID](../transactions/README.pt-BR.md) · [Próxima: Níveis de isolamento e anomalias](../isolation-levels/README.pt-BR.md)
