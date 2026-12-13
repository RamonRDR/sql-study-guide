# Semi-joins e anti-joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar linhas com ou sem linhas relacionadas usando EXISTS, NOT EXISTS e LEFT JOIN com IS NULL

## Pré-requisitos

[LEFT JOIN e correspondências ausentes](../left-join/README.pt-BR.md).

## Conceitos

Um semi-join pergunta quais linhas têm pelo menos uma linha relacionada; um anti-join pergunta quais não têm nenhuma. Nenhum dos dois precisa de colunas da outra tabela, então um join comum é a ferramenta errada: ele repete um cliente uma vez por pedido.

EXISTS executa uma subquery para cada linha externa e é verdadeiro assim que existe uma linha relacionada, então cada cliente aparece uma vez. NOT EXISTS é o anti-join. Um LEFT JOIN com IS NULL em uma chave da tabela da direita é outra forma de escrever um anti-join; coloque toda condição sobre a tabela da direita no ON. Subqueries em geral são assunto do próximo módulo; aqui elas só testam existência, e SELECT 1 é uma convenção porque os valores selecionados não importam.

## Exemplos

Clientes com um pedido enviado, as duplicatas de um join comum, clientes sem pedidos e duas formas de achar produtos sem venda:

```sql
SELECT c.name FROM customers AS c WHERE EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id AND o.status = 'shipped') ORDER BY c.name;
SELECT c.name FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.name;
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id);
SELECT p.sku FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id AND m.reason = 'sale' WHERE m.movement_id IS NULL ORDER BY p.sku;
SELECT p.sku FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM stock_movements AS m WHERE m.product_id = p.product_id AND m.reason = 'sale') ORDER BY p.sku;
```

## Resultados esperados

EXISTS devolve Ana Example, Bruno Sample e Diego Test uma vez cada. O join comum devolve seis nomes, com Ana Example e Bruno Sample duas vezes. NOT EXISTS devolve Elena Mock. Os dois anti-joins devolvem CAB-002, STO-001, STO-002, STO-003 e TOL-003, os produtos sem movimentação de venda.

## Erros comuns

Usar um join para uma pergunta de sim ou não e obter duplicatas. Corrigir essas duplicatas com DISTINCT em vez de EXISTS. Na forma com LEFT JOIN, colocar a condição de reason no WHERE, o que a transforma de volta em inner join e não devolve nenhuma linha.

## Segurança

Estas consultas apenas leem dados. NOT IN se comporta de outro jeito quando a subquery devolve NULL; a aula de subqueries com IN e EXISTS trata dessa armadilha.

## Atividade guiada

Encontre com EXISTS as categorias que têm pelo menos um produto inativo. Depois encontre os depósitos sem nenhuma movimentação de ajuste, uma vez com NOT EXISTS e outra com LEFT JOIN e IS NULL.

## Resumo

EXISTS encontra linhas com uma linha relacionada e NOT EXISTS linhas sem nenhuma, cada linha uma vez; LEFT JOIN com IS NULL em uma chave é um anti-join equivalente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: CROSS JOIN e produtos cartesianos acidentais](../cross-join/README.pt-BR.md) · [Próxima: UNION, INTERSECT e EXCEPT](../set-operations/README.pt-BR.md)
