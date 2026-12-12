# O dataset de prática de estoque

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Carregar o dataset fictício de estoque e descrever suas tabelas

## Pré-requisitos

[Clientes e ferramentas SQL](../sql-clients/README.pt-BR.md).

## Conceitos

O guia inteiro usa um único dataset fictício de estoque: categorias, fornecedores, armazéns, produtos, clientes, pedidos, itens de pedido e movimentações de estoque. Todos os nomes são inventados e os e-mails usam o domínio reservado example.com.

O dataset tem dois arquivos: [schema.sql](../../../dataset/inventory/schema.sql) cria as tabelas e suas regras, e [seed.sql](../../../dataset/inventory/seed.sql) insere as linhas. O schema começa removendo as tabelas do dataset, então carregar os dois arquivos de novo recria uma cópia limpa. Os dois arquivos funcionam no SQLite e no PostgreSQL. O SQLite só aplica chaves estrangeiras depois de PRAGMA foreign_keys = ON em cada conexão.

## Exemplos

Na pasta do repositório, carregue o dataset em um arquivo de prática com o sqlite3:

```text
sqlite3 inventory-practice.db
PRAGMA foreign_keys = ON;
.read dataset/inventory/schema.sql
.read dataset/inventory/seed.sql
```

Ou no banco de prática do PostgreSQL:

```sh
psql -d sql_guide_practice -f dataset/inventory/schema.sql
psql -d sql_guide_practice -f dataset/inventory/seed.sql
```

Depois conte as linhas de todas as tabelas:

```sql
SELECT table_name, row_count FROM (
  SELECT 'categories' AS table_name, COUNT(*) AS row_count FROM categories
  UNION ALL SELECT 'suppliers', COUNT(*) FROM suppliers
  UNION ALL SELECT 'warehouses', COUNT(*) FROM warehouses
  UNION ALL SELECT 'products', COUNT(*) FROM products
  UNION ALL SELECT 'customers', COUNT(*) FROM customers
  UNION ALL SELECT 'orders', COUNT(*) FROM orders
  UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
  UNION ALL SELECT 'stock_movements', COUNT(*) FROM stock_movements
) AS counts ORDER BY table_name;
```

## Resultados esperados

Oito linhas em ordem alfabética: categories 4, customers 5, order_items 12, orders 6, products 12, stock_movements 20, suppliers 3, warehouses 2. Carregar os arquivos uma segunda vez dá as mesmas contagens.

## Erros comuns

Executar `.read` a partir de outra pasta, de modo que o caminho relativo não é encontrado. Carregar o seed.sql antes do schema.sql. No PostgreSQL, conectar-se ao banco errado e criar as tabelas lá.

## Segurança

Carregue o dataset apenas em inventory-practice.db, :memory: ou sql_guide_practice. O schema remove tabelas com esses nomes, então nunca o execute em um banco que guarde algo que você queira manter.

## Atividade guiada

Carregue o dataset, execute a consulta de contagem e compare seus números com os resultados esperados. Depois use `.schema` ou `\d` para descrever três tabelas e escreva uma frase sobre o que cada uma guarda.

## Resumo

Um único dataset fictício e recriável sustenta todas as aulas; o schema.sql o define e o seed.sql o preenche, nos dois motores.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Clientes e ferramentas SQL](../sql-clients/README.pt-BR.md) · [Próxima: Suas primeiras consultas](../first-queries/README.pt-BR.md)
