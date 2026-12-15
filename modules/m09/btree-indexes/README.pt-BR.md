# Índices B-tree

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar índices e explicar quando ajudam ou prejudicam

## Pré-requisitos

[Lendo planos de execução](../execution-plans/README.pt-BR.md) · [CREATE TABLE](../../m06/create-table/README.pt-BR.md).

## Conceitos

Um índice é uma estrutura separada e ordenada que liga valores de coluna às linhas. A maioria dos índices é B-tree: árvores balanceadas que encontram um valor, ou o início de um intervalo, em poucos passos e depois leem os vizinhos em ordem. Um índice ajuda quando uma consulta seleciona uma parte pequena da tabela pela coluna indexada, ordena por ela ou faz join por ela. Chaves primárias e restrições UNIQUE criam índices automaticamente, e um índice único também garante a regra.

Índices não são de graça. Todo INSERT, UPDATE e DELETE também precisa manter cada índice, e índices ocupam espaço. Um índice raramente ajuda quando uma condição atende a uma grande parte das linhas: ler quase toda a tabela em sequência sai mais barato do que saltar pelo índice para cada linha. O PostgreSQL usa estatísticas sobre a frequência dos valores para fazer essa escolha; as estatísticas padrão do SQLite são mais simples, e ele tende a continuar usando um índice disponível.

Crie um índice para uma necessidade medida, como uma consulta frequente com condição seletiva, e confira o plano antes e depois. Remova índices que nenhuma consulta usa.

## Exemplos

Reconstrua a tabela de laboratório:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
```

Crie um índice em customer_no, compare o plano com o da aula anterior e confira que o resultado não muda:

```sql
CREATE INDEX idx_event_lab_customer ON event_lab (customer_no);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

```text
SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?)
```

Um índice único em uma coluna com valores repetidos não pode ser criado:

```sql
CREATE UNIQUE INDEX idx_event_lab_customer_unique ON event_lab (customer_no);
```

Um índice em status, uma coluna em que 90% das linhas são ok, depois de atualizar as estatísticas:

```sql
CREATE INDEX idx_event_lab_status ON event_lab (status);
ANALYZE event_lab;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
```

Remova o índice de cliente e veja o plano de novo:

```sql
DROP INDEX idx_event_lab_customer;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

## Resultados esperados

Com o índice, o SQLite mostra SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?), e o plano do PostgreSQL cita idx_event_lab_customer em um Index Scan ou Bitmap Index Scan em vez de um Seq Scan. A contagem continua 20. O índice único falha com UNIQUE constraint failed: event_lab.customer_no no SQLite e could not create unique index no PostgreSQL. Para status = 'ok', o PostgreSQL escolhe Seq Scan on event_lab mesmo com o índice, enquanto o SQLite ainda usa idx_event_lab_status. Depois do DROP INDEX, os dois motores voltam a ler a tabela inteira.

## Erros comuns

Indexar todas as colunas por precaução. Esperar que um índice ajude uma condição que atende à maioria das linhas. Esquecer que índices deixam as escritas mais lentas. Criar um índice sem conferir se o plano o usa.

## Segurança

Os índices são criados na tabela temporária de laboratório e somem com ela.

## Atividade guiada

Indexe status e compare os planos do PostgreSQL para status = 'ok' e status = 'error' depois de ANALYZE event_lab. Explique por que o planejador trata os dois de forma diferente.

## Resumo

Um índice B-tree encontra linhas seletivas rapidamente e pode garantir unicidade, mas custa escritas e espaço e só ajuda quando o plano o usa de fato.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Lendo planos de execução](../execution-plans/README.pt-BR.md) · [Próxima: Índices compostos e de cobertura](../composite-indexes/README.pt-BR.md)
