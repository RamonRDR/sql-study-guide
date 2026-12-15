# SQL injection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar como ocorre SQL injection por meio de uma demonstração local e segura

## Pré-requisitos

[INSERT](../../m07/insert/README.pt-BR.md).

## Conceitos

SQL injection acontece quando uma aplicação monta um comando colando a entrada do usuário no texto SQL. O banco não sabe qual parte do texto veio do desenvolvedor e qual veio do usuário; por isso, uma entrada com aspas ou palavras-chave muda o significado do comando em vez de ser tratada como valor.

O caso clássico é um formulário de login ou uma busca que procura um cliente pelo email. O desenvolvedor espera um email entre as aspas; o atacante digita uma aspa e depois OR '1' = '1, e a cláusula WHERE fica verdadeira para todas as linhas. Outros payloads acrescentam um UNION para ler outra tabela, encerram o comando antes da hora ou chamam funções que alteram dados. O estrago depende do que a conta do banco pode fazer, e é por isso que injection e privilégios são estudados juntos.

Escapar aspas manualmente, como no último exemplo abaixo, transforma o payload num literal inofensivo, mas é frágil: uma chamada esquecida, uma regra de aspas diferente ou um campo numérico sem aspas reabre a falha. A defesa confiável é nunca montar SQL a partir da entrada e enviar os valores separadamente, como parâmetros, assunto da próxima lição.

## Exemplos

A busca que o desenvolvedor pretendia, com um email real no literal:

```sql
SELECT customer_id, name FROM customers WHERE email = 'ana@example.com';
```

O mesmo comando depois que a entrada ' OR '1' = '1 foi colada entre as aspas:

```sql
SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1';
```

Como esse comando costuma ser montado no código da aplicação. Este é o padrão a evitar:

```python
import sqlite3

email = "' OR '1' = '1"
query = "SELECT customer_id, name FROM customers WHERE email = '" + email + "'"
connection = sqlite3.connect("inventory-practice.db")
rows = connection.execute(query).fetchall()
print(query)
print(len(rows), "rows")
connection.close()
```

```text
SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1'
5 rows
```

A mesma entrada com cada aspa duplicada, para que fique dentro de um único literal:

```sql
SELECT customer_id, name FROM customers WHERE email = ''' OR ''1'' = ''1';
```

## Resultados esperados

A busca pretendida retorna uma linha, 1 Ana Example. O comando injetado retorna os cinco clientes, porque '1' = '1' é verdadeiro para todas as linhas. O programa Python imprime o comando que montou e 5 rows. Com as aspas duplicadas, o payload inteiro é comparado com a coluna email como uma única string e nenhuma linha corresponde; o resultado é vazio nos dois motores.

## Erros comuns

Concatenar ou formatar a entrada do usuário no texto SQL, inclusive com f-strings. Confiar na entrada porque ela vem de uma lista suspensa, de um cookie ou de outro serviço. Escapar manualmente em vez de usar parâmetros. Mostrar mensagens de erro do banco aos usuários, o que ajuda atacantes a refinar os payloads.

## Segurança

Teste payloads apenas no seu banco de prática descartável e nunca em sistemas que não são seus. Os exemplos apenas leem dados.

## Atividade guiada

Escreva o comando que o programa Python montaria para a entrada x' OR email LIKE '%a%, preveja quantas linhas ele retorna e confira a previsão executando esse comando diretamente no banco de prática.

## Resumo

Injection transforma entrada em SQL; duplicar aspas pode neutralizar um payload, mas só parâmetros mantêm dados e código separados de forma confiável.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Consultas parametrizadas](../parameterized-queries/README.pt-BR.md)
