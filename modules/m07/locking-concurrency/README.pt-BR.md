# Bloqueios e concorrência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar a contenção de escrita no SQLite e o bloqueio por linha no PostgreSQL

## Pré-requisitos

[Níveis de isolamento e anomalias](../isolation-levels/README.pt-BR.md).

## Conceitos

Bloqueios impedem que escritas concorrentes corrompam umas às outras. O SQLite bloqueia o arquivo inteiro do banco para escrita: muitas conexões podem ler, mas só uma transação pode escrever por vez. BEGIN inicia uma transação adiada, que só pega o bloqueio de escrita na primeira mudança; BEGIN IMMEDIATE o pega na hora. Um segundo escritor recebe database is locked (SQLITE_BUSY) ou espera até o busy timeout definido na sua conexão. No modo de journal WAL, leitores continuam lendo um retrato consistente enquanto um escritor trabalha, e veem a mudança depois do COMMIT.

O PostgreSQL bloqueia linhas individuais. UPDATE, DELETE e SELECT ... FOR UPDATE bloqueiam as linhas que tocam até a transação terminar; outra transação que quer mudar as mesmas linhas espera, enquanto leituras simples nunca esperam, porque cada uma vê um retrato. NOWAIT falha na hora em vez de esperar, e SKIP LOCKED pula linhas bloqueadas, que é como filas de tarefas distribuem trabalho. Quando duas transações esperam uma pela outra, o PostgreSQL detecta o deadlock e aborta uma delas.

Os exemplos do SQLite usam duas conexões com o mesmo arquivo de banco de prática. Os testes de fumaça os executam com duas conexões reais; os comandos de bloqueio do PostgreSQL são verificados em uma única sessão.

## Exemplos

SQLite, a conexão A pega o bloqueio de escrita:

```sql
BEGIN IMMEDIATE;
```

SQLite, a conexão B tenta escrever e depois lê:

```sql
BEGIN IMMEDIATE;
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

SQLite, a conexão A termina sua transação:

```sql
ROLLBACK;
```

SQLite em modo WAL, a conexão A muda um preço sem confirmar:

```sql
PRAGMA journal_mode = WAL;
BEGIN;
UPDATE products SET unit_price_cents = 1390 WHERE sku = 'CAB-001';
```

A conexão B lê:

```sql
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

A conexão A confirma:

```sql
COMMIT;
```

A conexão B lê de novo:

```sql
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

Só no PostgreSQL, bloqueie linhas para atualização, pule linhas bloqueadas ou falhe em vez de esperar:

```sql
BEGIN;
SELECT sku, unit_price_cents FROM products WHERE sku = 'CAB-001' FOR UPDATE;
SELECT order_id FROM orders WHERE status = 'pending' ORDER BY order_id LIMIT 1 FOR UPDATE SKIP LOCKED;
SELECT order_id FROM orders WHERE order_id = 6 FOR UPDATE NOWAIT;
ROLLBACK;
```

## Resultados esperados

O BEGIN IMMEDIATE da conexão B falha com database is locked, mas o SELECT dela ainda devolve 1290. No modo WAL, PRAGMA journal_mode devolve wal; B lê 1290 enquanto a mudança de A não está confirmada e 1390 depois que A confirma. Em uma única sessão do PostgreSQL, FOR UPDATE devolve CAB-001 com 1290, SKIP LOCKED devolve o pedido pendente 3 e NOWAIT devolve o pedido 6; uma segunda sessão esperaria, pularia ou falharia nessas linhas.

## Erros comuns

Manter uma transação de escrita do SQLite aberta enquanto espera uma ação do usuário. Não definir busy timeout nas aplicações. Bloquear mais linhas que o necessário com FOR UPDATE. Pegar bloqueios em ordens diferentes em transações diferentes, o que favorece deadlocks.

## Segurança

Use um arquivo de banco descartável nos passos do SQLite: journal_mode = WAL fica gravado no arquivo e persiste depois que a conexão fecha. Mantenha curtas as transações que seguram bloqueios e termine toda transação que iniciar.

## Atividade guiada

Com duas conexões do SQLite a um arquivo de prática, defina um busy timeout de 5000 milissegundos na conexão B com PRAGMA busy_timeout, repita o conflito de escrita e confirme A em até cinco segundos. Descreva o que B percebe. Depois explique como SKIP LOCKED deixaria dois workers do PostgreSQL pegarem pedidos pendentes diferentes.

## Resumo

O SQLite permite um escritor para o banco inteiro, com o WAL deixando os leitores continuarem; o PostgreSQL bloqueia linhas e oferece FOR UPDATE, NOWAIT e SKIP LOCKED para controlar a espera.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Níveis de isolamento e anomalias](../isolation-levels/README.pt-BR.md)
