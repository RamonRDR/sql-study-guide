# UPDATE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Atualizar linhas com segurança usando WHERE e verificar as linhas afetadas

## Pré-requisitos

[INSERT](../insert/README.pt-BR.md) e [Filtrando com WHERE](../../m02/where-filters/README.pt-BR.md).

## Conceitos

UPDATE muda colunas nas linhas que atendem ao seu WHERE. Sem WHERE, ele muda todas as linhas da tabela, o que raramente é o desejado. Antes de um UPDATE, execute um SELECT com o mesmo WHERE para ver exatamente quais linhas vão mudar e, depois, confira a contagem de linhas alteradas: o psql a mostra como UPDATE n, e a função changes() do SQLite a devolve.

O novo valor pode usar o antigo, como em unit_price_cents + 50, e o WHERE pode usar uma subquery para escolher linhas por dados de outra tabela. As restrições valem como no INSERT: um update que viola um CHECK ou uma chave estrangeira é rejeitado por inteiro.

## Exemplos

Visualize as linhas antes:

```sql
SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku;
```

Aumente o preço dos materiais de escritório e confira o resultado:

```sql
BEGIN;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3;
SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku;
ROLLBACK;
```

Só no SQLite, conte as linhas alteradas:

```sql
BEGIN;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3;
SELECT changes() AS changed_rows;
ROLLBACK;
```

O que acontece sem WHERE:

```sql
BEGIN;
UPDATE products SET active = 0;
SELECT COUNT(*) AS active_products FROM products WHERE active = 1;
ROLLBACK;
```

Envie os pedidos pendentes de Ana Example, escolhidos com uma subquery:

```sql
BEGIN;
UPDATE orders SET status = 'shipped' WHERE status = 'pending' AND customer_id IN (SELECT customer_id FROM customers WHERE name = 'Ana Example');
SELECT order_id, status FROM orders WHERE status = 'pending' ORDER BY order_id;
ROLLBACK;
```

Um valor que viola uma restrição CHECK:

```sql
UPDATE orders SET status = 'lost' WHERE order_id = 3;
```

## Resultados esperados

A prévia mostra OFF-001 450, OFF-002 790 e OFF-003 2490; depois do update são 500, 840 e 2540, e changes() devolve 3. Sem WHERE todos os produtos ficam inativos, então a contagem de ativos é 0. Depois do update com subquery, só o pedido 6 continua pendente. O status lost falha com CHECK constraint failed ou violates check constraint. Cada ROLLBACK restaura os dados originais.

## Erros comuns

Esquecer o WHERE. Escrever um WHERE que pega mais linhas que o pretendido, por exemplo por um nome que não é único. Não conferir o número de linhas alteradas. Atualizar uma chave que outras tabelas referenciam.

## Segurança

Visualize com SELECT, execute o UPDATE dentro de uma transação, confira a contagem e as linhas e só então decida entre COMMIT e ROLLBACK. Estes exemplos sempre desfazem.

## Atividade guiada

Dentro de uma transação, marque o produto TOL-003 como ativo de novo e reduza seu preço em 10 por cento com aritmética inteira. Visualize, atualize, confira a contagem de linhas alteradas e desfaça.

## Resumo

UPDATE muda as linhas que o WHERE seleciona; visualize-as, confira a contagem e mantenha a mudança dentro de uma transação até verificá-la.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: INSERT](../insert/README.pt-BR.md) · [Próxima: DELETE](../delete/README.pt-BR.md)
