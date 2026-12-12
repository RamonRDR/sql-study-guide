# Subqueries com IN e EXISTS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre IN e EXISTS e tratar NULL com NOT IN

## Pré-requisitos

[Subqueries escalares](../scalar-subqueries/README.pt-BR.md) e [Semi-joins e anti-joins](../../m04/semi-anti-joins/README.pt-BR.md).

## Conceitos

IN com uma subquery mantém as linhas cujo valor aparece na única coluna da subquery. EXISTS mantém as linhas para as quais uma subquery correlacionada devolve pelo menos uma linha. Para perguntas positivas, as duas costumam dar a mesma resposta; escolha a que fica mais clara e confie no otimizador dos dois motores para planejar bem qualquer uma delas em tabelas pequenas e médias.

As formas negativas são diferentes. NOT IN compara o valor com cada linha da lista, e se a lista contém um NULL, cada comparação com ele é desconhecida, então nenhuma linha se qualifica e o resultado fica vazio. NOT EXISTS ignora NULL na subquery e devolve o que se espera. Prefira NOT EXISTS ou retire o NULL da lista explicitamente. Esta aula cria uma tabela temporária review_list que contém um NULL.

## Exemplos

Produtos pedidos em volume, escritos com IN e com EXISTS:

```sql
SELECT sku FROM products WHERE product_id IN (SELECT product_id FROM order_items WHERE quantity >= 3) ORDER BY sku;
SELECT p.sku FROM products AS p WHERE EXISTS (SELECT 1 FROM order_items AS oi WHERE oi.product_id = p.product_id AND oi.quantity >= 3) ORDER BY p.sku;
```

Crie a tabela temporária:

```sql
DROP TABLE IF EXISTS review_list;
CREATE TEMP TABLE review_list (customer_id INTEGER);
INSERT INTO review_list (customer_id) VALUES (3), (NULL);
```

NOT IN contra uma lista com NULL, NOT EXISTS e NOT IN com o NULL filtrado:

```sql
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list);
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM review_list AS r WHERE r.customer_id = c.customer_id) ORDER BY c.name;
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list WHERE customer_id IS NOT NULL) ORDER BY name;
```

## Resultados esperados

As duas consultas de volume devolvem OFF-001, OFF-002, STO-001, STO-002 e STO-003. NOT IN contra review_list não devolve nenhuma linha, nos dois motores. NOT EXISTS e o NOT IN filtrado devolvem Ana Example, Bruno Sample, Diego Test e Elena Mock: todos os clientes menos o cliente 3.

## Erros comuns

Usar NOT IN com uma subquery que pode devolver NULL. Escrever IN com uma subquery que devolve mais de uma coluna. Supor que um resultado vazio de NOT IN significa que todas as linhas corresponderam.

## Segurança

Estas consultas apenas leem dados. A tabela temporária desaparece quando a conexão fecha; o DROP permite executar a preparação de novo.

## Atividade guiada

Encontre os fornecedores que não têm produto na categoria Storage, uma vez com NOT IN e outra com NOT EXISTS. Depois explique qual das duas quebraria se um produto pudesse ter supplier_id NULL.

## Resumo

IN e EXISTS respondem às mesmas perguntas positivas; para as negativas prefira NOT EXISTS, porque NOT IN não devolve nada quando a lista contém NULL.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Subqueries escalares](../scalar-subqueries/README.pt-BR.md) · [Próxima: Subqueries correlacionadas](../correlated-subqueries/README.pt-BR.md)
