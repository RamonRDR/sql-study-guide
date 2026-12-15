# Índices compostos e de cobertura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Projetar índices compostos e de cobertura pela ordem das colunas

## Pré-requisitos

[Índices B-tree](../btree-indexes/README.pt-BR.md).

## Conceitos

Um índice composto cobre várias colunas em uma ordem fixa: ordenado pela primeira coluna, depois pela segunda dentro de cada valor da primeira, e assim por diante, como uma lista telefônica ordenada por sobrenome e depois por nome. Ele atende a condições sobre um prefixo inicial das suas colunas: um índice em (customer_no, amount_cents) ajuda customer_no = 7 e customer_no = 7 AND amount_cents >= 2500, mas não amount_cents sozinho, assim como uma lista telefônica não ajuda a achar todo mundo chamado Ana. O PostgreSQL 18 acrescenta skip scans, que podem usar esse índice sem a primeira coluna quando ela tem poucos valores distintos, mas o plano precisa mostrar isso.

Ordene as colunas pelas suas consultas: coloque primeiro as colunas comparadas por igualdade e depois uma coluna de intervalo ou de ordenação. Um índice de cobertura contém todas as colunas de que uma consulta precisa, então o motor pode responder só com o índice. O SQLite mostra isso como USING COVERING INDEX; o PostgreSQL pode mostrar um Index Only Scan, que também depende de quando a tabela passou por VACUUM.

Cada coluna a mais deixa o índice maior e sua manutenção mais cara, então cubra só as consultas que importam.

## Exemplos

Reconstrua a tabela de laboratório, crie um índice composto e filtre pelas duas colunas:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
```

```text
SEARCH event_lab USING INDEX idx_event_lab_customer_amount (customer_no=? AND amount_cents>?)
```

Filtre só pela segunda coluna:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE amount_cents = 37;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE amount_cents = 37;
```

Peça só colunas que o índice contém:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT amount_cents FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT amount_cents FROM event_lab WHERE customer_no = 7;
```

```text
SEARCH event_lab USING COVERING INDEX idx_event_lab_customer_amount (customer_no=?)
```

## Resultados esperados

Com as duas colunas, o SQLite busca com customer_no=? AND amount_cents>? e o plano do PostgreSQL cita idx_event_lab_customer_amount; o cliente 7 tem 8 desses eventos. Só com amount_cents, o SQLite percorre a tabela e a contagem é 4; o PostgreSQL 16 em geral também percorre a tabela, enquanto o PostgreSQL 18 pode escolher um skip scan. Pedir só amount_cents permite que o SQLite use o índice de cobertura sem tocar na tabela.

## Erros comuns

Colocar uma coluna de intervalo antes de uma coluna de igualdade. Esperar que um índice composto atenda sozinho à sua segunda coluna. Criar índices sobrepostos, como (a) e (a, b), sem necessidade. Acrescentar colunas para cobrir consultas que rodam raramente.

## Segurança

Os índices são criados na tabela temporária de laboratório e somem com ela.

## Atividade guiada

Crie um índice em (amount_cents, customer_no) e compare os planos das três consultas acima. Decida qual ordem de colunas serve a um relatório que lista os eventos de um cliente por valor.

## Resumo

Um índice composto atende a um prefixo inicial das suas colunas; ordene as colunas por igualdade e depois intervalo, e cubra só consultas frequentes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Índices B-tree](../btree-indexes/README.pt-BR.md) · [Próxima: Predicados compatíveis com índices](../index-friendly-predicates/README.pt-BR.md)
