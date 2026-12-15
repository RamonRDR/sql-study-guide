# Modificação e transações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 10 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [INSERT](../../modules/m07/insert/README.pt-BR.md) · [UPDATE](../../modules/m07/update/README.pt-BR.md) · [DELETE](../../modules/m07/delete/README.pt-BR.md) · [UPSERT com ON CONFLICT](../../modules/m07/upsert/README.pt-BR.md) · [RETURNING](../../modules/m07/returning/README.pt-BR.md) · [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md) · [Savepoints e recuperação de erros](../../modules/m07/savepoints/README.pt-BR.md) · [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Inserir linhas · `m12.modification-transactions.insert-values`

Adicionar linhas com colunas e valores explícitos.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [INSERT](../../modules/m07/insert/README.pt-BR.md)

**SQL padrão** · `standard`: `INSERT INTO name (column_a, column_b) VALUES (1, 'x')`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub');
SELECT count(*) FROM warehouses;
```

Resultado:

```text
3
```

### Inserir a partir de uma consulta · `m12.modification-transactions.insert-select`

Copiar para uma tabela as linhas retornadas por uma consulta.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [INSERT](../../modules/m07/insert/README.pt-BR.md)

**SQL padrão** · `standard`: `INSERT INTO target (column_a) SELECT column_a FROM source WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_archive (order_id INTEGER PRIMARY KEY, status TEXT NOT NULL);
INSERT INTO ref_archive (order_id, status) SELECT order_id, status FROM orders WHERE status = 'cancelled';
SELECT order_id, status FROM ref_archive;
```

Resultado:

```text
4 | cancelled
```

### Atualizar linhas · `m12.modification-transactions.update-rows`

Mudar valores de colunas nas linhas que atendem ao WHERE; sem WHERE, todas as linhas mudam.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [UPDATE](../../modules/m07/update/README.pt-BR.md)

**SQL padrão** · `standard`: `UPDATE name SET column_a = column_a + 100 WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
UPDATE products SET unit_price_cents = unit_price_cents + 100 WHERE category_id = 4;
SELECT sum(unit_price_cents) FROM products WHERE category_id = 4;
```

Resultado:

```text
3520
```

### Excluir linhas · `m12.modification-transactions.delete-rows`

Remover as linhas que atendem ao WHERE; confira a condição com um SELECT antes.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [DELETE](../../modules/m07/delete/README.pt-BR.md)

**SQL padrão** · `standard`: `DELETE FROM name WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
DELETE FROM stock_movements WHERE reason = 'adjustment';
SELECT count(*) FROM stock_movements;
```

Resultado:

```text
19
```

### Inserir ou atualizar · `m12.modification-transactions.upsert`

Inserir uma linha ou atualizar a existente quando a chave entra em conflito.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [UPSERT com ON CONFLICT](../../modules/m07/upsert/README.pt-BR.md)

**SQL padrão** · `standard`: `MERGE INTO target USING source ON ... WHEN MATCHED THEN UPDATE ... WHEN NOT MATCHED THEN INSERT ...`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (4, 'Bins') ON CONFLICT (category_id) DO UPDATE SET name = excluded.name;
SELECT name FROM categories WHERE category_id = 4;
```

Resultado:

```text
Bins
```

Nota: INSERT ... ON CONFLICT é uma extensão comum aos dois motores. O MERGE padrão existe no PostgreSQL desde a 15 e não está disponível no SQLite.

### Retornar as linhas alteradas · `m12.modification-transactions.returning`

Receber de volta as linhas inseridas, atualizadas ou excluídas com RETURNING.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [RETURNING](../../modules/m07/returning/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub') RETURNING warehouse_id, code;
```

Resultado:

```text
3 | WH-E
```

Nota: RETURNING é uma extensão; o SQLite a suporta desde a 3.35.

### Confirmar uma transação · `m12.modification-transactions.commit-transaction`

Agrupar comandos para que tenham efeito juntos quando o COMMIT for bem-sucedido.

Efeito: Controla os limites da transação. · Aulas relacionadas: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

**SQL padrão** · `standard`: `START TRANSACTION; ...; COMMIT`

**SQLite · PostgreSQL** · `documentary`

```sql
BEGIN; UPDATE products SET active = 0 WHERE product_id = 6; COMMIT;
```

Evidência: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

Nota: As verificações da referência rodam dentro da própria transação, então o controle de transações é coberto pelas verificações de sessão do M07.

### Desfazer uma transação · `m12.modification-transactions.rollback-transaction`

Descartar todas as alterações feitas desde o BEGIN.

Efeito: Controla os limites da transação. · Aulas relacionadas: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

**SQL padrão** · `standard`: `START TRANSACTION; ...; ROLLBACK`

**SQLite · PostgreSQL** · `documentary`

```sql
BEGIN; DELETE FROM order_items WHERE order_id = 6; ROLLBACK;
```

Evidência: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

### Savepoint · `m12.modification-transactions.savepoint`

Desfazer parte de uma transação voltando a um savepoint nomeado.

Efeito: Controla os limites da transação. · Aulas relacionadas: [Savepoints e recuperação de erros](../../modules/m07/savepoints/README.pt-BR.md)

**SQL padrão** · `standard`: `SAVEPOINT name; ...; ROLLBACK TO SAVEPOINT name`

**SQLite · PostgreSQL** · `verified`

```sql
SAVEPOINT ref_step;
UPDATE products SET active = 0 WHERE product_id = 1;
ROLLBACK TO SAVEPOINT ref_step;
RELEASE SAVEPOINT ref_step;
SELECT active FROM products WHERE product_id = 1;
```

Resultado:

```text
1
```

### Escolher um nível de isolamento · `m12.modification-transactions.isolation-level`

Escolher o quanto uma transação enxerga de alterações concorrentes.

Efeito: Controla os limites da transação. · Aulas relacionadas: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

**SQL padrão** · `standard`: `SET TRANSACTION ISOLATION LEVEL REPEATABLE READ`

**SQLite** · `unsupported`. O motor não tem equivalente direto; veja a nota.

**PostgreSQL** · `documentary`

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT count(*) FROM orders; COMMIT;
```

Evidência: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md)

Nota: O SQLite não tem configuração de nível de isolamento: as transações são serializáveis, e BEGIN IMMEDIATE obtém o bloqueio de escrita antes. O PostgreSQL usa READ COMMITTED por padrão.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Restrições](../constraints/README.pt-BR.md) · [Próximo: Índices e desempenho](../indexes-performance/README.pt-BR.md)
