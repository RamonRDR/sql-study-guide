# Revisando um modelo de dados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar um schema quanto a integridade, nomenclatura e riscos de evolução

## Pré-requisitos

[Trade-offs da desnormalização](../denormalization/README.pt-BR.md).

## Conceitos

Uma revisão de modelo confere um schema antes que ele receba dados reais, quando mudar ainda é barato. Revise a integridade: chaves primárias, chaves estrangeiras, NOT NULL em fatos obrigatórios e restrições CHECK para domínios como status. Revise os nomes: um único estilo para tabelas e colunas, singular ou plural usado com consistência e nenhum nome que precise de aspas. Revise a evolução: como novos requisitos vão caber, quais mudanças exigiriam uma migração e quais dependências o schema deixa para a aplicação.

Consultas ao catálogo tornam parte da revisão repetível. Elas diferem por motor: o SQLite expõe funções pragma como pragma_table_info, e o PostgreSQL expõe as views de information_schema. Nomes com maiúsculas e minúsculas mostram por que regras de nomes importam. O PostgreSQL converte identificadores sem aspas para minúsculas, então uma coluna escrita OrderRef é guardada como orderref, enquanto o SQLite mantém a grafia.

## Exemplos

Uma tabela rascunho com vários problemas aceita quase tudo:

```sql
DROP TABLE IF EXISTS draft_shipments;
CREATE TEMP TABLE draft_shipments (shipment_id INTEGER PRIMARY KEY, OrderRef TEXT, shipped TEXT, status TEXT);
INSERT INTO draft_shipments (shipment_id, OrderRef, shipped, status) VALUES (1, NULL, 'yesterday', 'sent?');
SELECT shipment_id, OrderRef, shipped, status FROM draft_shipments ORDER BY shipment_id;
```

Só no SQLite, liste as colunas que aceitam nulos e não fazem parte da chave:

```sql
SELECT name FROM pragma_table_info('draft_shipments', 'temp') WHERE "notnull" = 0 AND pk = 0 ORDER BY cid;
```

Só no PostgreSQL, a mesma lista:

```sql
SELECT column_name FROM information_schema.columns WHERE table_name = 'draft_shipments' AND is_nullable = 'YES' ORDER BY ordinal_position;
```

## Resultados esperados

O rascunho aceita um envio sem referência de pedido, com shipped igual a yesterday e status sent?. O SQLite lista OrderRef, shipped e status como colunas que aceitam nulos; o PostgreSQL lista as mesmas colunas como orderref, shipped e status, porque o nome sem aspas foi convertido para minúsculas.

## Erros comuns

Revisar só os nomes das tabelas e não as restrições. Aceitar texto livre onde cabe um CHECK ou uma tabela de referência. Misturar estilos de nomes. Deixar revisões para quando os dados já dependem do projeto.

## Segurança

Revise rascunhos em tabelas temporárias ou bancos descartáveis e transforme os achados em migrações antes que o schema seja compartilhado.

## Atividade guiada

Revise draft_shipments e escreva uma versão corrigida: uma referência obrigatória a uma tabela temporária de pedidos, um DATE para shipped, um CHECK para status e nomes consistentes em minúsculas. Execute de novo a consulta de colunas que aceitam nulos e explique cada resultado restante.

## Resumo

Uma revisão de modelo confere integridade, nomes e evolução antes da chegada dos dados; consultas ao catálogo a tornam repetível, e elas diferem por motor.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Trade-offs da desnormalização](../denormalization/README.pt-BR.md)
