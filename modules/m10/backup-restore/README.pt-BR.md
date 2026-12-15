# Backup e restauração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer backup e restaurar bancos SQLite e PostgreSQL e verificar o resultado

## Pré-requisitos

[Scripts com psql](../psql-scripting/README.pt-BR.md).

## Conceitos

Um backup só é útil se puder ser restaurado; por isso, todo procedimento de backup termina com um teste de restauração: restaure num lugar separado, verifique a integridade e compare contagens de linhas ou totais com a origem.

Copiar um arquivo SQLite enquanto um programa grava nele pode produzir uma cópia danificada. Há dois métodos seguros. VACUUM INTO grava uma cópia compacta e consistente num arquivo novo e se recusa a sobrescrever um existente. O método backup do módulo sqlite3 do Python, e o comando .backup do shell, copiam um banco em uso página por página. PRAGMA integrity_check verifica o resultado e retorna ok para um arquivo saudável.

No PostgreSQL, o pg_dump exporta um banco de forma consistente enquanto ele está em uso; o formato custom, -Fc, é compactado e restaurado com pg_restore num banco vazio. O pg_dump copia um banco; roles e outras configurações do servidor inteiro precisam do pg_dumpall com a opção globals-only. Sistemas grandes acrescentam arquivamento contínuo para recuperação a um ponto no tempo. Backups contêm todos os dados, inclusive dados pessoais; proteja-os e expire-os como o próprio banco.

## Exemplos

Gravar uma cópia consistente do banco de prática SQLite:

```sql
-- SQLite
VACUUM INTO 'inventory-backup.db';
```

Abra inventory-backup.db e verifique-o:

```sql
-- SQLite
PRAGMA integrity_check;
SELECT COUNT(*) AS products FROM products;
```

O mesmo com o método backup do Python, seguido de uma restauração num terceiro arquivo:

```python
import sqlite3

source = sqlite3.connect("inventory-practice.db")
target = sqlite3.connect("inventory-backup.db")
source.backup(target)
for table in ("products", "customers", "orders"):
    query = "SELECT COUNT(*) FROM " + table
    print(table, source.execute(query).fetchone()[0], target.execute(query).fetchone()[0])
print(target.execute("PRAGMA integrity_check").fetchone()[0])
source.close()
target.close()
```

```python
import sqlite3

backup = sqlite3.connect("inventory-backup.db")
restored = sqlite3.connect("inventory-restored.db")
backup.backup(restored)
print(restored.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0])
print(restored.execute("PRAGMA integrity_check").fetchone()[0])
backup.close()
restored.close()
```

```text
products 12 12
customers 5 5
orders 6 6
ok
20
ok
```

Um backup PostgreSQL e um teste de restauração num banco separado, pelo terminal:

```sh
pg_dump -Fc -d sql_guide_practice -f inventory.dump
createdb sql_guide_restore
pg_restore -d sql_guide_restore inventory.dump
psql -X -d sql_guide_restore -c "SELECT COUNT(*) FROM products"
dropdb sql_guide_restore
```

Uma consulta de comparação para rodar na origem e na cópia restaurada:

```sql
SELECT (SELECT COUNT(*) FROM products) AS products, (SELECT COUNT(*) FROM customers) AS customers, (SELECT COUNT(*) FROM orders) AS orders;
```

## Resultados esperados

VACUUM INTO cria inventory-backup.db; executá-lo de novo falha com output file already exists. A cópia passa na verificação de integridade e tem 12 produtos. Os programas Python imprimem contagens iguais, 12, 5 e 6, e depois ok; o arquivo restaurado tem 20 movimentações de estoque e também está ok. A consulta de comparação retorna 12, 5 e 6 nos dois motores; no PostgreSQL, execute-a em sql_guide_practice e em sql_guide_restore e compare.

## Erros comuns

Copiar um arquivo de banco que está em uso. Nunca testar uma restauração. Restaurar no banco de produção em vez de num banco separado. Guardar backups no mesmo lugar do banco, ou sem criptografia onde outros podem lê-los.

## Segurança

Restaure apenas em bancos e arquivos novos e descartáveis, e apague-os depois. As verificações do guia executam os exemplos SQLite; os comandos PostgreSQL são documentados e não são executados por elas.

## Atividade guiada

Faça um backup, apague uma movimentação de estoque do banco de prática, restaure o backup num arquivo novo e escreva uma consulta que encontre a movimentação presente no backup e ausente no banco de prática.

## Resumo

Faça backups com ferramentas que produzem cópias consistentes e comprove cada backup restaurando-o e comparando o resultado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Configurações de conexão e segredos](../connection-secrets/README.pt-BR.md) · [Próxima: Dados sensíveis e privacidade](../data-privacy/README.pt-BR.md)
