# Configurações de conexão e segredos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Manter credenciais fora do código e do controle de versão

## Pré-requisitos

[Consultas parametrizadas](../parameterized-queries/README.pt-BR.md).

## Conceitos

Uma conexão precisa de configurações, como o arquivo do banco, host, porta, nome do banco e usuário, e muitas vezes de um segredo, como uma senha. As configurações mudam entre o seu computador, um servidor de testes e a produção; segredos nunca devem ser escritos no código, versionados, impressos em logs nem compartilhados em chats. Quando um segredo chega a um repositório, considere-o comprometido e troque-o, porque o histórico e os forks o guardam.

O padrão comum é ler as configurações de variáveis de ambiente e falhar com clareza quando falta uma obrigatória. Arquivos como .env, que guardam valores locais, entram no .gitignore, assim como arquivos de banco. Clientes PostgreSQL baseados na libpq leem PGHOST, PGPORT, PGDATABASE e PGUSER, e leem senhas de um arquivo de senhas, ~/.pgpass, que só pode ser legível pelo dono. Sistemas em produção usam um gerenciador de segredos em vez de arquivos.

Prefira formas de autenticação que evitem senhas em arquivos quando possível, e mantenha as senhas guardadas no servidor com hash SCRAM, o padrão desde o PostgreSQL 14.

## Exemplos

Ler o caminho do banco de uma variável de ambiente, com um padrão para a prática local:

```python
import os
import sqlite3

database_path = os.environ.get("INVENTORY_DB_PATH", "inventory-practice.db")
connection = sqlite3.connect(database_path)
count = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]
print(database_path, count)
connection.close()
```

```text
inventory-practice.db 12
```

```sh
INVENTORY_DB_PATH=other-practice.db python3 count_products.py
```

Falhar com clareza quando falta um segredo obrigatório, sem imprimir nenhum valor:

```python
import os

try:
    password = os.environ["INVENTORY_DB_PASSWORD"]
except KeyError:
    raise SystemExit("INVENTORY_DB_PASSWORD is not set")
```

```text
INVENTORY_DB_PASSWORD is not set
```

Linhas para o .gitignore:

```text
.env
*.db
.pgpass
```

O formato de cada linha do ~/.pgpass e uma sessão que pega as configurações do ambiente:

```text
hostname:port:database:username:password
```

```sh
export PGHOST=localhost
export PGDATABASE=sql_guide_practice
chmod 600 ~/.pgpass
psql -X
```

Como o servidor guarda senhas:

```sql
-- PostgreSQL
SHOW password_encryption;
```

## Resultados esperados

Sem INVENTORY_DB_PATH, o programa usa inventory-practice.db e imprime inventory-practice.db 12; com a variável definida, ele abre o arquivo indicado. O segundo programa para com status 1 e a mensagem INVENTORY_DB_PASSWORD is not set, sem nunca imprimir o valor. SHOW password_encryption retorna scram-sha-256 numa instalação padrão do PostgreSQL 16.

## Erros comuns

Escrever senhas ou strings de conexão com senha no código. Versionar arquivos .env ou arquivos de banco. Imprimir as configurações, segredos incluídos, durante a depuração. Deixar o ~/.pgpass com permissões que outros usuários podem ler, o que faz a libpq ignorá-lo.

## Segurança

Use valores inventados na prática e nunca cole credenciais reais em lições, issues, chats ou commits. Se um segredo vazar, troque-o primeiro e limpe depois.

## Atividade guiada

Altere o primeiro programa para que ele também leia uma configuração obrigatória INVENTORY_DB_TIMEOUT, converta-a em número e a passe ao sqlite3.connect como timeout, falhando com uma mensagem clara quando a configuração faltar ou não for um número.

## Resumo

Mantenha configurações no ambiente, segredos fora do código e dos repositórios, e falhe com clareza quando faltar algo obrigatório.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Roles e privilégios](../roles-privileges/README.pt-BR.md) · [Próxima: Backup e restauração](../backup-restore/README.pt-BR.md)
