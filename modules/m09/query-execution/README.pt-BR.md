# Como uma consulta é executada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever análise, planejamento e execução em alto nível

## Pré-requisitos

[Common table expressions](../../m05/common-table-expressions/README.pt-BR.md).

## Conceitos

Um comando SQL passa por quatro etapas gerais. A análise sintática (parsing) confere o texto contra a gramática e monta uma árvore. A vinculação, também chamada de análise semântica, resolve cada nome: tabelas, colunas, funções e aliases. O planejamento escolhe como obter as linhas, por exemplo qual tabela ler primeiro e se vale usar um índice. A execução roda esse plano e produz as linhas. Um erro indica qual etapa falhou: uma palavra-chave escrita errado falha na análise sintática, uma coluna desconhecida falha na vinculação, e uma divisão por zero só pode falhar na execução, porque depende dos dados.

SQL é declarativo: você descreve o resultado e o planejador decide os passos. As cláusulas são avaliadas em uma ordem lógica diferente da ordem em que você as escreve: FROM e joins, WHERE, GROUP BY, HAVING, SELECT, ORDER BY e depois LIMIT. Por isso um alias definido no SELECT é visível no ORDER BY, mas, pelo padrão, não no WHERE. O SQLite é tolerante e resolve o alias também no WHERE; o PostgreSQL segue o padrão e o rejeita.

Os motores também diferem na execução. O PostgreSQL gera um erro para uma divisão inteira por zero; o SQLite devolve NULL. Conhecer as etapas ajuda a ler mensagens de erro e explica por que a mesma consulta pode ser rápida ou lenta conforme o plano que o planejador escolhe.

## Exemplos

Dois comandos que falham antes de ler qualquer linha, o primeiro na análise sintática e o segundo na vinculação:

```sql
SELEC sku FROM products;
SELECT nme FROM products;
```

Um alias usado no WHERE, que só o SQLite aceita:

```sql
SELECT sku, unit_price_cents / 100 AS price_units FROM products WHERE price_units >= 20 ORDER BY sku;
```

O mesmo alias no ORDER BY, que os dois motores aceitam:

```sql
SELECT sku, unit_price_cents / 100 AS price_units FROM products ORDER BY price_units DESC, sku LIMIT 3;
```

Uma falha que depende dos dados, porque CAB-001 está ativo e 1 - active vale 0:

```sql
SELECT sku, unit_price_cents / (1 - active) AS per_inactive FROM products WHERE sku = 'CAB-001';
```

## Resultados esperados

O primeiro comando falha com um erro de sintaxe perto de SELEC nos dois motores. O segundo falha com no such column: nme no SQLite e column "nme" does not exist no PostgreSQL. O alias no WHERE devolve CAB-003 21, OFF-003 24 e TOL-001 34 no SQLite e falha no PostgreSQL com column "price_units" does not exist. O alias no ORDER BY devolve TOL-001 34, OFF-003 24 e CAB-003 21 nos dois. A divisão devolve CAB-001 com NULL no SQLite e falha com division by zero no PostgreSQL.

## Erros comuns

Esperar que as cláusulas rodem na ordem em que são escritas. Depender de aliases no WHERE, o que quebra quando a consulta vai para o PostgreSQL. Tratar o NULL de uma divisão por zero no SQLite como um valor real. Culpar o banco pela lentidão antes de ler o plano que ele escolheu.

## Segurança

Os exemplos apenas leem o dataset; os comandos que falham não alteram nada.

## Atividade guiada

Escreva um comando que falhe na análise sintática, um que falhe na vinculação e um que falhe só para algumas linhas. Para cada um, preveja a etapa antes de executar e compare a mensagem no SQLite e, se tiver, no PostgreSQL.

## Resumo

Um comando é analisado, vinculado, planejado e executado; a ordem lógica das cláusulas explica as regras de alias, e cada mensagem de erro aponta a etapa que falhou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Lendo planos de execução](../execution-plans/README.pt-BR.md)
