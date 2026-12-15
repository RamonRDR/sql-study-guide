# Otimização de desempenho de consultas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Melhorar consultas lentas com planos, índices e evidências de antes e depois

## Pré-requisitos

[Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md) · [Paginação por chave](../../modules/m09/keyset-pagination/README.pt-BR.md).

## Cenário

Três consultas numa tabela de 20000 eventos foram relatadas como lentas: os eventos grandes de um cliente, uma contagem por prefixo do código do cliente e uma página profunda de uma listagem. Você vai coletar evidências antes de mudar qualquer coisa, aplicar correções direcionadas e provar que os resultados continuam iguais enquanto os planos melhoram.

## Tarefas

1. Construa a tabela event_lab do módulo de desempenho.
2. Execute as três consultas lentas, guarde os resultados e leia os planos.
3. Acrescente um índice composto para o filtro de cliente e valor, um índice em customer_code e um índice único em event_id, e depois execute ANALYZE.
4. Reescreva o filtro de prefixo como um intervalo e a página profunda com OFFSET como uma página por chave.
5. Compare resultados e planos antes e depois e escreva um resumo curto de antes e depois.

## Resultados esperados

Construa a tabela de laboratório:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
```

As consultas lentas e os seus resultados:

```sql
SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 19000;
```

```text
4042 | 4554
9042 | 4554
14042 | 4554
19042 | 4554

200

19001 | 3037
19002 | 3074
19003 | 3111
```

Planos antes das mudanças:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
```

Planos depois das mudanças:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
EXPLAIN QUERY PLAN SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
EXPLAIN QUERY PLAN SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
EXPLAIN (COSTS OFF) SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
EXPLAIN (COSTS OFF) SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
```

```text
query          before                      after
range filter   SCAN / Seq Scan             idx_event_lab_customer_amount
code prefix    SCAN / Seq Scan             idx_event_lab_code, after the range rewrite
deep page      skips 19000 rows            idx_event_lab_id, event_id > 19000
```

## Validação

A otimização é aprovada quando cada consulta reescrita retorna exatamente as linhas guardadas na tarefa 2 e os planos mudam como no resumo: antes dos índices os dois motores percorrem a tabela inteira; depois, o filtro de intervalo usa idx_event_lab_customer_amount, a contagem por prefixo só busca em idx_event_lab_code depois da reescrita como intervalo, porque com a função todas as entradas ainda precisam ser lidas, então o SQLite no máximo percorre o índice inteiro e o PostgreSQL percorre a tabela, e a página por chave busca em idx_event_lab_id a partir do event_id 19000. Compare o formato dos planos, nunca custos ou tempos.

## Solução de referência

Tente as tarefas antes de ler isto:

```sql
CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents);
CREATE INDEX idx_event_lab_code ON event_lab (customer_code);
CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id);
ANALYZE event_lab;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
```

## Rubrica

- Evidência, 35%: resultados e planos são registrados antes e depois de cada mudança.
- Correção, 30%: as consultas reescritas retornam as mesmas linhas.
- Correções direcionadas, 25%: cada índice atende a uma consulta nomeada, e a função sobre a coluna é removida em vez de indexada às cegas.
- Comunicação, 10%: o resumo diz o que mudou e por quê.

## Segurança

Trabalhe apenas no seu banco de prática descartável. A tabela de laboratório e os seus índices são temporários e desaparecem quando a conexão é fechada.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Migração e refatoração de schema](../schema-migration-refactoring/README.pt-BR.md) · [Próximo: Camada segura de acesso a dados](../secure-data-access-layer/README.pt-BR.md)
