# Views

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encapsular consultas em views e reconhecer seus limites

## Pré-requisitos

[Tabelas derivadas](../../m05/derived-tables/README.pt-BR.md) e [Joins com agregação](../../m04/joins-with-aggregation/README.pt-BR.md).

## Conceitos

Uma view é uma consulta armazenada com um nome. Selecionar dela executa a consulta sobre os dados atuais, então uma view nunca fica desatualizada e não guarda linhas. Views dão um nome estável a uma consulta complexa, escondem colunas que o leitor não precisa e permitem fazer join com uma agregação como se fosse uma tabela.

Views têm limites. Mudar dados por meio de uma view só funciona em alguns casos: o PostgreSQL atualiza automaticamente views simples sobre uma tabela, mas não views com GROUP BY, DISTINCT ou joins; o SQLite nunca muda dados por uma view, a menos que você escreva triggers INSTEAD OF. Uma view também não traz velocidade por si só, porque a consulta roda a cada vez. Como as tabelas deste módulo, as views daqui são temporárias.

## Exemplos

Uma view de totais de pedidos, filtrada e unida a orders:

```sql
DROP VIEW IF EXISTS order_totals;
CREATE TEMP VIEW order_totals AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id;
SELECT order_id, total_cents FROM order_totals WHERE total_cents > 6000 ORDER BY order_id;
SELECT o.status, SUM(t.total_cents) AS revenue_cents FROM orders AS o JOIN order_totals AS t ON t.order_id = o.order_id GROUP BY o.status ORDER BY o.status;
```

A view reflete os dados atuais. Dentro de uma transação, apague os itens de um pedido e conte de novo; depois desfaça:

```sql
BEGIN;
DELETE FROM order_items WHERE order_id = 6;
SELECT COUNT(*) AS orders_with_items FROM order_totals;
ROLLBACK;
```

Inserir na view agregada:

```sql
INSERT INTO order_totals (order_id, total_cents) VALUES (7, 100);
```

Atualizar por uma view simples, dentro de uma transação que é desfeita:

```sql
DROP VIEW IF EXISTS storage_products;
CREATE TEMP VIEW storage_products AS SELECT product_id, sku, unit_price_cents FROM products WHERE category_id = 4;
BEGIN;
UPDATE storage_products SET unit_price_cents = unit_price_cents + 10 WHERE sku = 'STO-001';
ROLLBACK;
```

## Resultados esperados

Os pedidos 2 (8470), 4 (7960) e 5 (6860) têm total acima de 6000. A receita por status é cancelled 7960, pending 8740 e shipped 20160. Depois do delete, a view conta 5 pedidos com itens; ROLLBACK restaura o pedido 6. Inserir em order_totals falha: o SQLite informa cannot modify order_totals because it is a view e o PostgreSQL informa cannot insert into view "order_totals". A atualização pela view simples funciona no PostgreSQL e muda STO-001 em products, e então ROLLBACK a desfaz; o SQLite informa cannot modify storage_products because it is a view.

## Erros comuns

Esperar que uma view guarde um retrato. Escrever por uma view e esquecer que a mudança vai para a tabela base. Empilhar views sobre views até ninguém conseguir ler o plano. Usar SELECT * em uma view e esperar que colunas novas apareçam automaticamente.

## Segurança

Os dois exemplos que mudam dados rodam dentro de BEGIN ... ROLLBACK, então o dataset é restaurado. Sempre confira qual tabela base uma view gravável muda antes de executar UPDATE por ela.

## Atividade guiada

Crie uma view temporária customer_order_counts com o nome de cada cliente e o número de pedidos, incluindo clientes sem nenhum. Consulte-a para achar clientes sem pedidos e explique por que a view continua respondendo certo depois que um novo pedido é inserido.

## Resumo

Uma view dá nome a uma consulta e sempre lê os dados atuais; não guarda nada, não acelera nada por si só e só é gravável em casos limitados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Removendo objetos com segurança](../dropping-safely/README.pt-BR.md) · [Próxima: Colunas geradas](../generated-columns/README.pt-BR.md)
