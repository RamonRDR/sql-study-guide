# Estatísticas e manutenção

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar ANALYZE, VACUUM e seu efeito nos planos

## Pré-requisitos

[Lendo planos de execução](../execution-plans/README.pt-BR.md).

## Conceitos

O planejador estima quantas linhas cada passo vai devolver e escolhe o plano mais barato para essas estimativas. As estimativas vêm de estatísticas: contagem de linhas, valores distintos e os valores mais comuns com suas frequências. O ANALYZE as coleta. No PostgreSQL, o daemon autovacuum analisa as tabelas depois de mudanças suficientes, mas não as tabelas temporárias, e uma tabela que nunca foi analisada tem reltuples igual a -1. No SQLite, o ANALYZE guarda um resumo por índice em sqlite_stat1, e o PRAGMA optimize o executa quando parece útil.

Estatísticas desatualizadas ou ausentes levam a planos ruins: o planejador pode usar um índice para um valor que atende a quase todas as linhas, ou percorrer uma tabela por um valor que atende a poucas. Rode ANALYZE depois de cargas em massa e de grandes mudanças, e antes de ler planos que importam.

O VACUUM é outra tarefa. O PostgreSQL mantém versões antigas das linhas depois de updates e deletes; o VACUUM torna esse espaço reutilizável e atualiza a informação de visibilidade de que os index-only scans precisam, e o autovacuum o executa automaticamente. O VACUUM do SQLite reconstrói o arquivo do banco para recuperar espaço. Nenhum dos dois pode rodar dentro de uma transação, então esta aula explica o VACUUM mas não o executa.

## Exemplos

Reconstrua a tabela de laboratório com um índice em status e veja o plano antes de existir qualquer estatística:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_status ON event_lab (status);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass;
```

Colete estatísticas e veja de novo:

```sql
ANALYZE event_lab;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass;
```

Leia as estatísticas que cada motor guardou:

```sql
-- SQLite
SELECT tbl, idx, stat FROM temp.sqlite_stat1 WHERE tbl = 'event_lab';
-- PostgreSQL
SELECT n_distinct, most_common_vals::text, most_common_freqs::text FROM pg_stats WHERE tablename = 'event_lab' AND attname = 'status';
```

## Resultados esperados

Antes do ANALYZE, o PostgreSQL não tem estatísticas, reltuples é -1, e seu plano para status = 'ok' usa idx_event_lab_status como se poucas linhas atendessem. Depois do ANALYZE, reltuples é 20000 e o plano passa a ser Seq Scan on event_lab, porque as estatísticas mostram que ok cobre 90% das linhas: pg_stats informa n_distinct 2, os valores ok e error e as frequências 0.9 e 0.1. O SQLite guarda event_lab, idx_event_lab_status, 20000 10000 em sqlite_stat1, ou seja, 20000 linhas e cerca de 10000 linhas por valor de status, e continua usando o índice nas duas vezes.

## Erros comuns

Ler planos de uma tabela que nunca foi analisada. Esquecer o ANALYZE depois de uma carga em massa. Rodar VACUUM dentro de uma transação. Esperar que o autovacuum analise tabelas temporárias.

## Segurança

O ANALYZE só lê a tabela temporária de laboratório e grava estatísticas sobre ela.

## Atividade guiada

Antes do ANALYZE, compare os planos do PostgreSQL para status = 'ok' e status = 'error'. Rode ANALYZE event_lab, compare de novo e explique qual plano mudou e por quê.

## Resumo

O ANALYZE dá ao planejador as estatísticas de que ele precisa; mantenha-as atualizadas depois de grandes mudanças e deixe a recuperação de espaço para o VACUUM e o autovacuum.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Paginação por chave](../keyset-pagination/README.pt-BR.md)
