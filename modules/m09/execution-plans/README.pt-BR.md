# Lendo planos de execução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ler EXPLAIN QUERY PLAN no SQLite e EXPLAIN ANALYZE no PostgreSQL

## Pré-requisitos

[Como uma consulta é executada](../query-execution/README.pt-BR.md).

## Conceitos

Um plano de execução é a receita que o planejador escolheu para uma consulta. O SQLite o mostra com EXPLAIN QUERY PLAN, uma linha por passo: SCAN significa ler todas as linhas de uma tabela, e SEARCH significa usar um índice ou uma chave primária para chegar só às linhas que atendem à condição. O SQLite 3.35 escreve SCAN TABLE e SEARCH TABLE; a partir da 3.36 a palavra TABLE é omitida. O PostgreSQL mostra planos com EXPLAIN como uma árvore de nós, como Seq Scan, Index Scan, Bitmap Heap Scan, Nested Loop ou Hash Join, e o nó mais recuado roda primeiro.

O EXPLAIN do PostgreSQL mostra estimativas; o EXPLAIN ANALYZE também executa a consulta e informa o que aconteceu de fato, como as linhas reais de cada nó. As opções COSTS OFF, TIMING OFF e SUMMARY OFF removem números que mudam entre execuções, o que deixa os planos legíveis e comparáveis. Como o EXPLAIN ANALYZE executa o comando, envolva comandos que alteram dados em uma transação que você desfaz.

Para ter algo que valha planejar, este módulo constrói uma tabela temporária, event_lab, com 20000 linhas geradas: um event_id, um customer_no de 0 a 999, um valor em centavos, um status que é error em uma de cada dez linhas e um customer_code como C1007. Os planos dependem do tamanho das tabelas, das estatísticas e da versão do motor, então leia a forma do plano em vez de decorá-lo.

## Exemplos

Construa a tabela de laboratório e confira seu tamanho e os eventos de um cliente:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
SELECT COUNT(*) AS events, COUNT(DISTINCT customer_no) AS customers FROM event_lab;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

Pergunte a cada motor como ele encontra os eventos do cliente 7:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

```text
SQLite      SCAN event_lab
PostgreSQL  Seq Scan on event_lab
              Filter: (customer_no = 7)
```

No PostgreSQL, execute a consulta e veja as contagens reais de linhas, sem tempos:

```sql
-- PostgreSQL
EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

Um plano para um join no dataset:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id;
```

```text
SCAN p
SEARCH c USING INTEGER PRIMARY KEY (rowid=?)
```

## Resultados esperados

A tabela de laboratório tem 20000 eventos para 1000 clientes, e o cliente 7 tem 20. Sem índice, o SQLite mostra SCAN event_lab e o PostgreSQL mostra Seq Scan on event_lab com um filtro: todas as linhas são lidas para achar 20. O EXPLAIN ANALYZE mostra actual rows=20 na varredura, junto com o número de linhas descartadas pelo filtro. No join, o SQLite percorre products e encontra cada categoria pela chave primária inteira; o PostgreSQL pode escolher um nested loop ou um hash join em tabelas tão pequenas, e seu plano cita as duas tabelas.

## Erros comuns

Ler a primeira linha de um plano do PostgreSQL como o primeiro passo. Comparar planos com custos e tempos ligados. Rodar EXPLAIN ANALYZE em um UPDATE ou DELETE fora de uma transação. Supor que o plano em uma tabela pequena de desenvolvimento é igual ao de produção.

## Segurança

A tabela de laboratório é temporária e some quando a conexão fecha; EXPLAIN sem ANALYZE não executa a consulta.

## Atividade guiada

Peça o plano de uma consulta que filtra event_lab por status = 'error'. Depois peça ao PostgreSQL o EXPLAIN ANALYZE da mesma consulta e compare as linhas estimadas e as reais.

## Resumo

EXPLAIN QUERY PLAN e EXPLAIN mostram como uma consulta vai rodar; EXPLAIN ANALYZE mostra o que aconteceu de fato, e opções estáveis tornam os planos comparáveis.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Como uma consulta é executada](../query-execution/README.pt-BR.md) · [Próxima: Índices B-tree](../btree-indexes/README.pt-BR.md)
