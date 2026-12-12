# Ordenando com ORDER BY

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar por uma ou mais colunas e explicar a ordenação de NULL e resultados determinísticos

## Pré-requisitos

[SELECT e lista de colunas](../select-columns/README.pt-BR.md).

## Conceitos

ORDER BY é a única forma de garantir a ordem de um resultado. Ele ordena de forma crescente por padrão; DESC inverte uma chave. Várias chaves ordenam pela primeira e desempatam pela seguinte. Um resultado só é determinístico quando as chaves identificam cada linha de forma única; caso contrário, linhas empatadas podem vir em qualquer ordem.

A posição de NULL muda: o SQLite coloca NULL primeiro na ordem crescente, enquanto o PostgreSQL o coloca por último. NULLS FIRST e NULLS LAST deixam a posição explícita e funcionam nos dois motores. Esta aula reutiliza a tabela temporária supplier_contacts.

## Exemplos

Ordene por preço com desempate e depois por duas chaves:

```sql
SELECT sku, unit_price_cents FROM products ORDER BY unit_price_cents DESC, sku LIMIT 3;
SELECT category_id, sku FROM products WHERE active = 1 ORDER BY category_id, unit_price_cents DESC LIMIT 4;
```

Crie a tabela temporária e ordene os NULLs:

```sql
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

```sql
SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone, supplier_id;
SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone NULLS LAST, supplier_id;
```

## Resultados esperados

A primeira consulta devolve TOL-001 (3490), OFF-003 (2490) e CAB-003 (2190). A segunda devolve CAB-003, CAB-002 e CAB-001 da categoria 1 e depois TOL-001 da categoria 2. Ordenar por phone devolve os fornecedores 2, 3, 1 no SQLite e 1, 2, 3 no PostgreSQL; com NULLS LAST os dois motores devolvem 1, 2, 3.

## Erros comuns

Confiar na ordem de inserção sem ORDER BY. Ordenar por uma chave não única e esperar ordem estável. Esquecer que DESC vale só para a chave logo antes dele.

## Segurança

Ordenar apenas lê dados. Ordenações grandes usam memória e tempo; o módulo de desempenho mostra como os índices ajudam.

## Atividade guiada

Liste os pedidos por status e, dentro de cada status, da data mais recente para a mais antiga, com order_id como último critério de desempate. Explique por que esse desempate é necessário.

## Resumo

ORDER BY define a ordem; acrescente desempates para resultados determinísticos e declare a posição de NULL quando ela importar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: IN, BETWEEN e LIKE](../in-between-like/README.pt-BR.md) · [Próxima: LIMIT e OFFSET](../limit-offset/README.pt-BR.md)
