# Filtrando valores NULL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar IS NULL, IS NOT NULL e COALESCE corretamente

## Pré-requisitos

[Filtrando com WHERE](../where-filters/README.pt-BR.md) e [NULL e lógica de três valores](../../m01/null-semantics/README.pt-BR.md).

## Conceitos

O dataset declara todas as colunas como NOT NULL, então esta aula cria uma pequena tabela temporária, supplier_contacts, em que faltam alguns telefones e observações. Testes de valor ausente precisam usar IS NULL ou IS NOT NULL; uma igualdade com NULL é desconhecida e nunca mantém uma linha.

O operador de diferente também resulta em desconhecido quando um dos lados é NULL, então um filtro como notes diferente de Email only descarta em silêncio as linhas com notes NULL. COALESCE devolve o primeiro argumento não NULL e pode encadear várias alternativas.

## Exemplos

Crie a tabela temporária:

```sql
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

Depois filtre:

```sql
SELECT supplier_id FROM supplier_contacts WHERE phone IS NULL ORDER BY supplier_id;
SELECT supplier_id FROM supplier_contacts WHERE phone = NULL;
SELECT supplier_id FROM supplier_contacts WHERE phone IS NOT NULL;
SELECT supplier_id FROM supplier_contacts WHERE notes <> 'Email only' ORDER BY supplier_id;
SELECT supplier_id, COALESCE(phone, notes, 'no contact') AS contact FROM supplier_contacts ORDER BY supplier_id;
```

## Resultados esperados

IS NULL devolve os fornecedores 2 e 3; a igualdade com NULL não devolve linhas; IS NOT NULL devolve o fornecedor 1. O filtro de diferente não devolve linhas: o fornecedor 2 sai pelo valor e os fornecedores 1 e 3 pelas notes NULL. COALESCE devolve 555-0101, Email only e no contact.

## Erros comuns

Escrever = NULL. Esperar que um filtro de diferente inclua as linhas em que a coluna é NULL. Substituir NULL por um valor que esconde um problema real, como tratar telefone ausente como texto vazio em relatórios.

## Segurança

A tabela temporária some quando a conexão fecha e não altera o dataset.

## Atividade guiada

Escreva uma consulta que devolva os fornecedores cujas notes não são Email only, incluindo os que não têm notes, combinando o teste de diferente com IS NULL.

## Resumo

Use IS NULL e IS NOT NULL para testar valores ausentes, lembre que comparações ignoram linhas com NULL e use COALESCE para alternativas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtrando com WHERE](../where-filters/README.pt-BR.md) · [Próxima: IN, BETWEEN e LIKE](../in-between-like/README.pt-BR.md)
