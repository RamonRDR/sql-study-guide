# BCNF e quando parar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar a BCNF e os limites práticos da normalização

## Pré-requisitos

[Segunda e terceira formas normais](../second-third-normal-forms/README.pt-BR.md).

## Conceitos

A forma normal de Boyce-Codd (BCNF) é uma 3FN mais rígida: para toda dependência funcional A → B, A precisa ser uma chave da tabela. Uma tabela pode estar em 3FN e ainda violar a BCNF quando uma coluna não chave determina parte de uma chave. Em uma escala de turnos com chave armazém e turno, se cada supervisor trabalha em exatamente um armazém, então supervisor → armazém, mas supervisor não é chave. Nada impede uma linha que manda um supervisor para um segundo armazém.

A decomposição em BCNF substitui a escala por duas tabelas: supervisors, com chave supervisor, guarda o armazém de cada supervisor uma única vez, e shift_assignments guarda qual supervisor cobre qual turno. Como o armazém agora vem do supervisor, um segundo armazém para Rita nem pode ser escrito, e o join das duas tabelas reconstrói as linhas originais. O preço é uma dependência perdida: a antiga chave (armazém, turno) → supervisor não é mais aplicada por nenhuma tabela sozinha, então dois supervisores podem cobrir o mesmo turno no mesmo armazém, a menos que uma verificação entre tabelas impeça. Formas normais mais altas, como 4FN e 5FN, tratam dependências multivaloradas e de junção e são raras na prática.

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

Reconstrua a escala, substitua-a pelas tabelas decompostas e junte-as de volta:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
DROP TABLE IF EXISTS shift_assignments;
DROP TABLE IF EXISTS supervisors;
CREATE TEMP TABLE supervisors (supervisor TEXT PRIMARY KEY, warehouse_code TEXT NOT NULL);
INSERT INTO supervisors (supervisor, warehouse_code) SELECT DISTINCT supervisor, warehouse_code FROM shift_plan;
CREATE TEMP TABLE shift_assignments (shift TEXT NOT NULL, supervisor TEXT NOT NULL REFERENCES supervisors (supervisor), PRIMARY KEY (shift, supervisor));
INSERT INTO shift_assignments (shift, supervisor) SELECT DISTINCT shift, supervisor FROM shift_plan;
DROP TABLE shift_plan;
SELECT s.warehouse_code, a.shift, a.supervisor FROM shift_assignments AS a JOIN supervisors AS s ON s.supervisor = a.supervisor ORDER BY s.warehouse_code, a.shift;
```

Tente mandar Rita para um segundo armazém:

```sql
INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Rita', 'WH-S');
```

A dependência que a decomposição perdeu:

```sql
INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Lena', 'WH-N');
INSERT INTO shift_assignments (shift, supervisor) VALUES ('morning', 'Lena');
SELECT s.warehouse_code, a.shift, COUNT(*) AS supervisors FROM shift_assignments AS a JOIN supervisors AS s ON s.supervisor = a.supervisor GROUP BY s.warehouse_code, a.shift HAVING COUNT(*) > 1;
```

## Resultados esperados

A verificação não devolve linhas enquanto cada supervisor trabalha em um armazém. Depois da nova linha, Rita aparece em 2 armazéns e nada rejeitou isso. Depois da decomposição, o join devolve as 3 linhas originais (WH-N evening Rita, WH-N morning Rita, WH-S morning Omar). Mandar Rita para WH-S falha com UNIQUE constraint failed: supervisors.supervisor ou duplicate key value violates unique constraint. A última verificação devolve WH-N, morning, 2: Lena e Rita agora cobrem o mesmo turno, o que a chave original impedia.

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
