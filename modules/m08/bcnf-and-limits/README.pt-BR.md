# BCNF e quando parar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar a BCNF e os limites práticos da normalização

## Pré-requisitos

[Segunda e terceira formas normais](../second-third-normal-forms/README.pt-BR.md).

## Conceitos

A forma normal de Boyce-Codd (BCNF) é uma 3FN mais rígida: para toda dependência funcional A → B, A precisa ser uma chave da tabela. Uma tabela pode estar em 3FN e ainda violar a BCNF quando uma coluna não chave determina parte de uma chave. Em uma escala de turnos com chave armazém e turno, se cada supervisor trabalha em exatamente um armazém, então supervisor → armazém, mas supervisor não é chave. Nada impede uma linha que manda um supervisor para um segundo armazém.

Decompor em uma tabela de supervisores com chave supervisor aplica a regra. Decomposições em BCNF são sem perdas, mas podem perder uma dependência que só uma verificação entre tabelas conseguiria aplicar. Formas normais mais altas, como 4FN e 5FN, tratam dependências multivaloradas e de junção e são raras na prática.

Saiba quando parar. Normalize até que cada fato esteja guardado uma vez e as regras que importam ao negócio sejam aplicadas por chaves. Pare quando dividir mais só acrescenta joins sem eliminar uma anomalia real, e registre as dependências que você escolheu não aplicar.

## Exemplos

A escala de turnos e a verificação da dependência:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1;
```

Uma linha que quebra a regra é aceita:

```sql
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-S', 'evening', 'Rita');
SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1;
```

Reconstrua a escala, decomponha a regra do supervisor em uma tabela própria e tente a mesma atribuição:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
DROP TABLE IF EXISTS supervisors;
CREATE TEMP TABLE supervisors (supervisor TEXT PRIMARY KEY, warehouse_code TEXT NOT NULL);
INSERT INTO supervisors (supervisor, warehouse_code) SELECT DISTINCT supervisor, warehouse_code FROM shift_plan;
INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Rita', 'WH-S');
```

## Resultados esperados

A verificação não devolve linhas enquanto cada supervisor trabalha em um armazém. Depois da nova linha, Rita aparece em 2 armazéns e nada rejeitou isso. Com a tabela supervisors, a mesma atribuição falha com UNIQUE constraint failed: supervisors.supervisor ou duplicate key value violates unique constraint.

## Erros comuns

Supor que 3FN sempre significa nenhuma anomalia. Decompor até perguntas simples precisarem de muitos joins. Aplicar formas normais mais altas sem uma dependência multivalorada real. Não documentar as dependências que o schema deixa sem aplicar.

## Segurança

Todas as tabelas desta aula são temporárias.

## Atividade guiada

Uma tabela de sessões de curso tem chave sala e horário, e cada instrutor dá aula em uma única sala. Nomeie a dependência que quebra a BCNF, decomponha a tabela e explique qual pergunta agora precisa de um join.

## Resumo

A BCNF exige que todo determinante seja uma chave; normalize até cada fato estar guardado uma vez e pare quando dividir não eliminar mais anomalias reais.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Segunda e terceira formas normais](../second-third-normal-forms/README.pt-BR.md) · [Próxima: Trade-offs da desnormalização](../denormalization/README.pt-BR.md)
