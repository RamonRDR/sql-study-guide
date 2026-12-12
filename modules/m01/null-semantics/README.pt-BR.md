# NULL e lógica de três valores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Raciocinar sobre NULL, resultados desconhecidos e lógica de três valores

## Pré-requisitos

[Tipos de dados essenciais](../data-types/README.pt-BR.md).

## Conceitos

NULL marca um valor ausente ou desconhecido; não é zero nem texto vazio. Qualquer comparação com NULL, mesmo NULL = NULL, resulta em desconhecido em vez de verdadeiro ou falso. Por isso o SQL usa lógica de três valores: verdadeiro, falso e desconhecido.

WHERE mantém apenas as linhas cuja condição é verdadeira, então linhas com condição desconhecida desaparecem. Para testar NULL, use IS NULL ou IS NOT NULL. COALESCE devolve o primeiro argumento não NULL e é útil para valores padrão na exibição. Restrições NOT NULL, usadas em todo este dataset, impedem valores ausentes onde eles não fazem sentido.

## Exemplos

Compare NULL de formas diferentes:

```sql
SELECT NULL = NULL AS equals_null, NULL IS NULL AS is_null;
SELECT COUNT(*) AS matches FROM products WHERE NULL = NULL;
SELECT COALESCE(NULL, 'unknown') AS label;
```

## Resultados esperados

A primeira consulta devolve NULL em equals_null e verdadeiro em is_null: o SQLite mostra verdadeiro como 1, o PostgreSQL como t, e os clientes podem mostrar NULL como célula vazia. A segunda devolve 0, porque uma condição desconhecida nunca mantém uma linha. A terceira devolve unknown.

## Erros comuns

Escrever coluna = NULL em vez de coluna IS NULL, o que nunca encontra nada. Esperar que NOT (condição) devolva as linhas que a condição excluiu: linhas com resultado desconhecido continuam excluídas. Confundir NULL com texto vazio ou zero.

## Segurança

Estas consultas apenas leem dados. Quando você criar colunas que aceitam NULL, decida explicitamente o que NULL significa em cada uma.

## Atividade guiada

Preveja o resultado de NULL + 1, NULL OR TRUE e NULL AND FALSE, depois execute no seu motor e compare. Explique cada resultado com a lógica de três valores.

## Resumo

NULL significa desconhecido; comparações com ele são desconhecidas, WHERE descarta linhas desconhecidas e IS NULL é o teste correto.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tipos do PostgreSQL](../postgresql-types/README.pt-BR.md) · [Próxima: Nomenclatura e identificadores](../naming-and-identifiers/README.pt-BR.md)
