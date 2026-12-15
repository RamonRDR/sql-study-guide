# Segurança e administração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 6 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md) · [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md) · [SQL injection](../../modules/m10/sql-injection/README.pt-BR.md) · [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md) · [Tabelas, linhas e colunas](../../modules/m01/tables-rows-columns/README.pt-BR.md) · [Clientes e ferramentas SQL](../../modules/m00/sql-clients/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Criar uma role · `m12.security-administration.create-role`

Criar uma role de banco que pode ser dona de objetos ou receber privilégios.

Efeito: Altera roles ou privilégios; use apenas um servidor descartável. · Aulas relacionadas: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

**SQL padrão** · `standard`: `CREATE ROLE inventory_reader`

**SQLite** · `unsupported`. O motor não tem equivalente direto; veja a nota.

**PostgreSQL** · `documentary`

```sql
CREATE ROLE inventory_reader NOLOGIN;
```

Evidência: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

Nota: O SQLite não tem usuários nem roles: o acesso é controlado pelas permissões do arquivo e pela aplicação. A sessão de roles do M10 roda num servidor PostgreSQL descartável na CI.

### Conceder um privilégio · `m12.security-administration.grant-privilege`

Permitir que uma role execute uma ação num objeto, e nada além disso.

Efeito: Altera roles ou privilégios; use apenas um servidor descartável. · Aulas relacionadas: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

**SQL padrão** · `standard`: `GRANT SELECT ON products TO inventory_reader`

**SQLite** · `unsupported`. O motor não tem equivalente direto; veja a nota.

**PostgreSQL** · `documentary`

```sql
GRANT SELECT ON products TO inventory_reader;
```

Evidência: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

Nota: O SQLite não tem GRANT: restrinja o acesso com permissões de arquivo e uma conexão somente leitura. Conceda o menor privilégio de que a aplicação precisa.

### Revogar um privilégio · `m12.security-administration.revoke-privilege`

Remover de uma role um privilégio concedido antes.

Efeito: Altera roles ou privilégios; use apenas um servidor descartável. · Aulas relacionadas: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

**SQL padrão** · `standard`: `REVOKE SELECT ON products FROM inventory_reader`

**SQLite** · `unsupported`. O motor não tem equivalente direto; veja a nota.

**PostgreSQL** · `documentary`

```sql
REVOKE SELECT ON products FROM inventory_reader;
```

Evidência: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

Nota: O SQLite não tem REVOKE. No PostgreSQL, privilégios concedidos a PUBLIC continuam valendo depois de revogados de uma role.

### Comando parametrizado · `m12.security-administration.parameterized-statement`

Enviar os valores separados do texto SQL para que a entrada nunca seja interpretada como SQL.

Efeito: Apenas lê dados. · Aulas relacionadas: [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md) · [SQL injection](../../modules/m10/sql-injection/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `documentary`

```sql
SELECT sku FROM products WHERE category_id = ?;
```

Evidência: [Módulo sqlite3 do Python (opcional)](../../modules/m10/python-sqlite3/README.pt-BR.md)

**PostgreSQL** · `verified`

```sql
PREPARE ref_by_category (integer) AS SELECT sku FROM products WHERE category_id = $1 ORDER BY sku;
EXECUTE ref_by_category(4);
```

Resultado:

```text
STO-001
STO-002
STO-003
```

Nota: Os placeholders dependem do driver: o sqlite3 do Python usa ?, o PostgreSQL usa $1 no PREPARE e drivers como o psycopg usam %s. Nunca monte SQL concatenando entradas.

### Fazer backup de um banco · `m12.security-administration.backup-copy`

Gravar uma cópia consistente de um banco num arquivo que possa ser restaurado depois.

Efeito: Grava um arquivo fora do banco; confira o caminho de destino antes. · Aulas relacionadas: [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `documentary`

```sql
VACUUM INTO 'inventory-backup.db';
```

Evidência: [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md)

**PostgreSQL** · `documentary`

```sql
pg_dump --format=custom --file=inventory.dump inventory_practice;
```

Evidência: nenhuma

Nota: VACUUM INTO é SQL e as verificações do M10 o executam num arquivo de prática. O pg_dump é um programa cliente, não SQL, e é documentado sem ser executado. Guarde backups fora do repositório.

### Inspecionar colunas de uma tabela · `m12.security-administration.inspect-columns`

Listar as colunas de uma tabela pelo catálogo em vez de adivinhá-las.

Efeito: Apenas lê dados. · Aulas relacionadas: [Tabelas, linhas e colunas](../../modules/m01/tables-rows-columns/README.pt-BR.md) · [Clientes e ferramentas SQL](../../modules/m00/sql-clients/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT column_name FROM information_schema.columns WHERE table_name = 'products'`

**SQLite** · `verified`

```sql
SELECT count(*) FROM pragma_table_info('products');
```

Resultado:

```text
7
```

**PostgreSQL** · `verified`

```sql
SELECT count(*) FROM information_schema.columns WHERE table_name = 'products' AND table_schema = current_schema();
```

Resultado:

```text
7
```

Nota: O SQLite expõe metadados de tabela por PRAGMA table_info; o PostgreSQL implementa o information_schema padrão.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Índices e desempenho](../indexes-performance/README.pt-BR.md)
