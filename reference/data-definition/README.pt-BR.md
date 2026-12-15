# Definição de dados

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

Aulas relacionadas: [CREATE TABLE](../../modules/m06/create-table/README.pt-BR.md) · [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md) · [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md) · [Removendo objetos com segurança](../../modules/m06/dropping-safely/README.pt-BR.md) · [Views](../../modules/m06/views/README.pt-BR.md) · [Colunas geradas](../../modules/m06/generated-columns/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Criar uma tabela · `m12.data-definition.create-table`

Definir uma tabela com colunas tipadas e uma chave primária.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [CREATE TABLE](../../modules/m06/create-table/README.pt-BR.md)

**SQL padrão** · `standard`: `CREATE TABLE name (id INTEGER PRIMARY KEY, body VARCHAR(200) NOT NULL)`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_notes (note_id INTEGER PRIMARY KEY, body TEXT NOT NULL);
INSERT INTO ref_notes (note_id, body) VALUES (1, 'first');
SELECT note_id, body FROM ref_notes;
```

Resultado:

```text
1 | first
```

Nota: O SQLite aplica afinidade de tipo e aceita quase qualquer nome de tipo; o PostgreSQL impõe os tipos declarados.

### Criar uma tabela se não existir · `m12.data-definition.create-table-if-missing`

Pular a criação sem erro quando a tabela já existe; a definição existente é mantida como está.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [CREATE TABLE](../../modules/m06/create-table/README.pt-BR.md) · [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE IF NOT EXISTS categories (category_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
SELECT count(*) FROM categories;
```

Resultado:

```text
4
```

Nota: IF NOT EXISTS confere apenas o nome: uma definição existente diferente não é informada.

### Adicionar uma coluna · `m12.data-definition.add-column`

Adicionar uma coluna a uma tabela existente; as linhas existentes recebem o valor padrão.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md)

**SQL padrão** · `standard`: `ALTER TABLE name ADD COLUMN label VARCHAR(40) DEFAULT 'unlabeled' NOT NULL`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY);
INSERT INTO ref_bins (bin_id) VALUES (1);
ALTER TABLE ref_bins ADD COLUMN label TEXT NOT NULL DEFAULT 'unlabeled';
SELECT bin_id, label FROM ref_bins;
```

Resultado:

```text
1 | unlabeled
```

Nota: O SQLite exige um valor padrão não NULL ao adicionar uma coluna NOT NULL.

### Renomear uma coluna · `m12.data-definition.rename-column`

Mudar o nome de uma coluna; consultas e views que usam o nome antigo precisam ser atualizadas.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY, label TEXT);
INSERT INTO ref_bins (bin_id, label) VALUES (1, 'A');
ALTER TABLE ref_bins RENAME COLUMN label TO tag;
SELECT tag FROM ref_bins;
```

Resultado:

```text
A
```

### Renomear uma tabela · `m12.data-definition.rename-table`

Mudar o nome de uma tabela mantendo as suas linhas.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY);
INSERT INTO ref_bins (bin_id) VALUES (1);
ALTER TABLE ref_bins RENAME TO ref_boxes;
SELECT count(*) FROM ref_boxes;
```

Resultado:

```text
1
```

### Remover uma coluna · `m12.data-definition.drop-column`

Remover uma coluna e os seus dados de uma tabela.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md) · [Removendo objetos com segurança](../../modules/m06/dropping-safely/README.pt-BR.md)

**SQL padrão** · `standard`: `ALTER TABLE name DROP COLUMN legacy RESTRICT`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY, legacy TEXT, label TEXT);
INSERT INTO ref_bins (bin_id, legacy, label) VALUES (1, 'old', 'A');
ALTER TABLE ref_bins DROP COLUMN legacy;
SELECT * FROM ref_bins;
```

Resultado:

```text
1 | A
```

Nota: O SQLite suporta DROP COLUMN desde a 3.35 e o recusa para colunas usadas por chaves, índices ou restrições.

### Remover uma tabela se existir · `m12.data-definition.drop-table-if-exists`

Remover uma tabela sem erro quando ela já não existe; isso apaga os seus dados.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Removendo objetos com segurança](../../modules/m06/dropping-safely/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `verified`

```sql
CREATE TABLE ref_tmp (x INTEGER);
DROP TABLE IF EXISTS ref_tmp;
DROP TABLE IF EXISTS ref_tmp;
SELECT count(*) FROM sqlite_schema WHERE name = 'ref_tmp';
```

Resultado:

```text
0
```

**PostgreSQL** · `verified`

```sql
CREATE TABLE ref_tmp (x INTEGER);
DROP TABLE IF EXISTS ref_tmp;
DROP TABLE IF EXISTS ref_tmp;
SELECT to_regclass('ref_tmp') IS NULL;
```

Resultado:

```text
t
```

Nota: A verificação difere: o SQLite lista objetos em sqlite_schema e o PostgreSQL resolve nomes com to_regclass.

### Criar uma view · `m12.data-definition.create-view`

Salvar uma consulta com um nome e consultá-la como uma tabela.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Views](../../modules/m06/views/README.pt-BR.md)

**SQL padrão** · `standard`: `CREATE VIEW name AS SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE VIEW ref_active_products AS SELECT sku FROM products WHERE active = 1;
SELECT count(*) FROM ref_active_products;
```

Resultado:

```text
11
```

### Remover uma view · `m12.data-definition.drop-view`

Remover uma view; as tabelas e linhas subjacentes não são alteradas.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Views](../../modules/m06/views/README.pt-BR.md) · [Removendo objetos com segurança](../../modules/m06/dropping-safely/README.pt-BR.md)

**SQL padrão** · `standard`: `DROP VIEW name RESTRICT`

**SQLite** · `verified`

```sql
CREATE VIEW ref_view AS SELECT sku FROM products;
DROP VIEW ref_view;
SELECT * FROM ref_view;
```

Erro esperado contendo: `no such table: ref_view`

**PostgreSQL** · `verified`

```sql
CREATE VIEW ref_view AS SELECT sku FROM products;
DROP VIEW ref_view;
SELECT * FROM ref_view;
```

Erro esperado contendo: `relation "ref_view" does not exist`

### Coluna gerada · `m12.data-definition.generated-column`

Derivar uma coluna de outras colunas da mesma linha; ela não pode ser escrita diretamente.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Colunas geradas](../../modules/m06/generated-columns/README.pt-BR.md)

**SQL padrão** · `standard`: `total INTEGER GENERATED ALWAYS AS (qty * price)`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_lines (qty INTEGER NOT NULL, price INTEGER NOT NULL, total INTEGER GENERATED ALWAYS AS (qty * price) STORED);
INSERT INTO ref_lines (qty, price) VALUES (3, 250);
SELECT total FROM ref_lines;
```

Resultado:

```text
750
```

Nota: O SQLite suporta colunas geradas desde a 3.31, VIRTUAL por padrão. O PostgreSQL 16 exige STORED, por isso o exemplo usa STORED nos dois.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Window functions](../window-functions/README.pt-BR.md) · [Próximo: Restrições](../constraints/README.pt-BR.md)
