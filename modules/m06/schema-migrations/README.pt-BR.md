# Fundamentos de migração de schema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever scripts de migração ordenados e reversíveis e registrar versões do schema

## Pré-requisitos

[ALTER TABLE](../alter-table/README.pt-BR.md) e [Removendo objetos com segurança](../dropping-safely/README.pt-BR.md).

## Conceitos

Uma migração é um script numerado que leva um schema de uma versão para a próxima. Aplicar os scripts em ordem reconstrói o mesmo schema em qualquer banco: o notebook de quem desenvolve, um servidor de testes ou a produção. Cada migração tem uma parte up, que faz a mudança, e, quando possível, uma parte down, que a reverte.

Registre o que foi aplicado em uma tabela de versões, como schema_migrations com chave primária em version. Insira a versão na mesma transação da mudança; os dois motores suportam DDL transacional, então ROLLBACK desfaz a mudança e o registro juntos. Pare no primeiro erro e execute ROLLBACK você mesmo. O PostgreSQL se recusa a confirmar uma transação depois de um erro, e o COMMIT dele então desfaz tudo; o SQLite desfaz só o comando que falhou e mantém a transação aberta, então um COMMIT manteria os comandos bem-sucedidos, por exemplo uma coluna nova sem o registro da versão. A chave primária faz uma segunda aplicação da mesma versão falhar em vez de mudar o schema duas vezes em silêncio.

Mantenha migrações pequenas, nunca edite uma que já foi aplicada em outro lugar e crie uma nova no lugar. Algumas mudanças não são reversíveis: uma migração down não recupera os dados de uma coluna removida.

## Exemplos

A migração 1 cria a tabela de versões e uma tabela supplier_notes. Os dois primeiros comandos só reiniciam esta prática; uma migração real nunca apaga a tabela de versões:

```sql
BEGIN;
DROP TABLE IF EXISTS schema_migrations;
DROP TABLE IF EXISTS supplier_notes;
CREATE TEMP TABLE schema_migrations (version INTEGER PRIMARY KEY, description TEXT NOT NULL);
CREATE TEMP TABLE supplier_notes (note_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, note TEXT NOT NULL);
INSERT INTO schema_migrations (version, description) VALUES (1, 'create supplier_notes');
COMMIT;
```

Migração 2, up: adicione uma coluna e registre a versão:

```sql
BEGIN;
ALTER TABLE supplier_notes ADD COLUMN reviewed INTEGER NOT NULL DEFAULT 0;
INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed');
COMMIT;
```

Confira as versões registradas:

```sql
SELECT version, description FROM schema_migrations ORDER BY version;
SELECT MAX(version) AS current_version FROM schema_migrations;
```

No SQLite, liste as colunas da tabela temporária:

```sql
SELECT name FROM pragma_table_info('supplier_notes', 'temp') ORDER BY cid;
```

No PostgreSQL, liste as mesmas colunas:

```sql
SELECT column_name FROM information_schema.columns WHERE table_name = 'supplier_notes' ORDER BY ordinal_position;
```

Registrar a migração 2 de novo:

```sql
INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed');
```

Migração 2, down: remova a coluna e o registro e confira de novo com as consultas de colunas acima:

```sql
BEGIN;
ALTER TABLE supplier_notes DROP COLUMN reviewed;
DELETE FROM schema_migrations WHERE version = 2;
COMMIT;
SELECT version, description FROM schema_migrations ORDER BY version;
```

## Resultados esperados

Depois da migração 2, schema_migrations lista 1 create supplier_notes e 2 add supplier_notes.reviewed, e a versão atual é 2. As listas de colunas são note_id, supplier_id, note e reviewed nos dois motores. Registrar a versão 2 de novo falha: o SQLite informa UNIQUE constraint failed: schema_migrations.version e o PostgreSQL informa duplicate key value violates unique constraint. Depois da migração down resta só a versão 1, e as colunas são note_id, supplier_id e note.

## Erros comuns

Aplicar migrações à mão em uma ordem diferente em cada banco. Editar uma migração que já rodou. Registrar a versão fora da transação que faz a mudança. Executar COMMIT no SQLite depois que um comando da migração falhou. Escrever uma migração down que promete restaurar dados que não consegue recuperar.

## Segurança

Aplique migrações a uma cópia descartável antes de qualquer banco compartilhado e mantenha um backup. Estes exemplos usam apenas tabelas temporárias; a tabela de versões e supplier_notes desaparecem com a conexão.

## Atividade guiada

Escreva a migração 3, que adiciona a supplier_notes uma coluna obrigatória priority com default 3 e um CHECK entre 1 e 5. Escreva as partes up e down, aplique e reverta, e confira schema_migrations e as colunas após cada passo.

## Resumo

Migrações são scripts pequenos e ordenados, registrados em uma tabela de versões e aplicados em transações; escreva uma parte down quando a mudança puder ser revertida.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Colunas geradas](../generated-columns/README.pt-BR.md)
