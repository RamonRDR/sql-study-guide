# Níveis de isolamento e anomalias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar leituras sujas, não repetíveis e fantasmas e os níveis de isolamento por dialeto

## Pré-requisitos

[Savepoints e recuperação de erros](../savepoints/README.pt-BR.md).

## Conceitos

O isolamento decide o que uma transação vê de outras transações rodando ao mesmo tempo. O padrão SQL nomeia anomalias a evitar. Uma leitura suja vê a mudança ainda não confirmada de outra transação. Uma leitura não repetível lê a mesma linha duas vezes e obtém valores confirmados diferentes. Uma leitura fantasma repete uma consulta e encontra linhas novas. Os níveis de isolamento trocam proteção por concorrência: READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ e SERIALIZABLE.

O PostgreSQL usa READ COMMITTED por padrão. Ele nunca mostra leituras sujas, mesmo quando READ UNCOMMITTED é pedido. REPEATABLE READ dá à transação um único retrato dos dados, o que no PostgreSQL também evita fantasmas. SERIALIZABLE, além disso, aborta transações cujo efeito combinado não poderia acontecer em nenhuma ordem serial, com uma falha de serialização que a aplicação precisa repetir. Escolha o nível ao iniciar a transação, com BEGIN ISOLATION LEVEL.

O SQLite permite um escritor por vez, então suas transações são serializáveis. Um leitor nunca vê mudanças não confirmadas de outra conexão; PRAGMA read_uncommitted só importa no modo de cache compartilhado, pouco usado. A próxima aula mostra os bloqueios do SQLite na prática.

As anomalias precisam de duas sessões concorrentes. Os testes de fumaça verificam os níveis que cada motor informa e o comportamento do SQLite com duas conexões, mas não cenários do PostgreSQL com duas sessões; teste esses com duas janelas do psql em um banco descartável.

## Exemplos

Só no PostgreSQL, o nível atual:

```sql
SELECT current_setting('transaction_isolation') AS isolation;
```

Só no SQLite, a configuração read_uncommitted:

```sql
PRAGMA read_uncommitted;
```

Só no PostgreSQL, inicie transações em níveis mais rígidos:

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT current_setting('transaction_isolation') AS isolation;
ROLLBACK;
BEGIN ISOLATION LEVEL SERIALIZABLE;
SELECT current_setting('transaction_isolation') AS isolation;
ROLLBACK;
```

Para ver uma leitura não repetível no PostgreSQL, abra duas sessões em um banco descartável. Na sessão A, execute BEGIN e leia o preço de CAB-001. Na sessão B, atualize esse preço e confirme. Leia de novo em A: em READ COMMITTED o preço novo aparece; em REPEATABLE READ o antigo continua até A terminar.

## Resultados esperados

O PostgreSQL informa read committed por padrão e depois repeatable read e serializable dentro das transações explícitas. O SQLite devolve 0 para read_uncommitted.

## Erros comuns

Supor que READ COMMITTED dá uma visão estável durante a transação inteira. Usar SERIALIZABLE sem repetir as falhas de serialização. Esperar que o PostgreSQL mostre leituras sujas em READ UNCOMMITTED. Esperar que o SQLite permita dois escritores ao mesmo tempo.

## Segurança

Experimente concorrência apenas em um banco descartável e termine toda transação que abrir, ou ela vai segurar bloqueios e retratos.

## Atividade guiada

Com duas sessões do PostgreSQL, reproduza a leitura não repetível em READ COMMITTED, repita o experimento em REPEATABLE READ e descreva a diferença. Anote quais comandos executou em cada sessão e em que ordem.

## Resumo

Níveis de isolamento decidem quais anomalias uma transação pode ver; o PostgreSQL usa READ COMMITTED por padrão e oferece níveis mais rígidos, enquanto o SQLite serializa os escritores.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Savepoints e recuperação de erros](../savepoints/README.pt-BR.md) · [Próxima: Bloqueios e concorrência](../locking-concurrency/README.pt-BR.md)
