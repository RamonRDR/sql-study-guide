# Self joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar uma tabela com ela mesma para hierarquias e comparações

## Pré-requisitos

[INNER JOIN](../inner-join/README.pt-BR.md).

## Conceitos

Um self join junta uma tabela com ela mesma usando dois aliases, de modo que cada alias faz um papel: filho e pai, mais barato e mais caro. Ele responde a perguntas sobre relações entre linhas da mesma tabela.

Hierarquias guardam em cada linha uma chave do pai que aponta para outra linha da mesma tabela. O dataset não tem hierarquia, então esta aula cria uma tabela temporária locations em que corredores pertencem a centros e centros pertencem ao site principal. Um self join alcança o pai; cada nível extra exige outro join, e a aula de CTEs recursivas percorre qualquer profundidade. Um LEFT JOIN mantém a raiz, cujo pai é NULL.

## Exemplos

Crie a tabela temporária:

```sql
DROP TABLE IF EXISTS locations;
CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL, parent_id INTEGER REFERENCES locations (location_id));
INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL), (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3);
```

Cada local com seu pai, a raiz, dois níveis de uma vez e uma comparação entre produtos da mesma categoria:

```sql
SELECT child.name AS location, parent.name AS parent FROM locations AS child JOIN locations AS parent ON parent.location_id = child.parent_id ORDER BY child.location_id;
SELECT child.name AS location, parent.name AS parent FROM locations AS child LEFT JOIN locations AS parent ON parent.location_id = child.parent_id WHERE child.parent_id IS NULL;
SELECT a.name AS aisle, h.name AS hub, s.name AS site FROM locations AS a JOIN locations AS h ON h.location_id = a.parent_id JOIN locations AS s ON s.location_id = h.parent_id ORDER BY a.location_id;
SELECT a.sku AS cheaper, b.sku AS pricier FROM products AS a JOIN products AS b ON b.category_id = a.category_id AND a.unit_price_cents < b.unit_price_cents WHERE a.category_id = 1 ORDER BY a.sku, b.sku;
```

## Resultados esperados

A consulta de pais devolve North Hub e South Hub sob Main site, Aisle N1 e Aisle N2 sob North Hub, e Aisle S1 sob South Hub. A consulta da raiz devolve Main site com pai NULL. A consulta de dois níveis devolve cada corredor com seu centro e Main site. A comparação devolve CAB-001 com CAB-002, CAB-001 com CAB-003 e CAB-002 com CAB-003.

## Erros comuns

Usar o mesmo alias duas vezes ou nenhum alias. Usar INNER JOIN e perder a raiz. Comparar com uma condição de diferença e obter cada par duas vezes, uma em cada ordem.

## Segurança

Joins apenas leem dados. A tabela temporária desaparece quando a conexão fecha e não altera o dataset.

## Atividade guiada

Liste os pares de produtos ativos do mesmo fornecedor cujos preços diferem em menos de 500 centavos, cada par uma única vez. Depois liste os locais que não têm filhos, usando um LEFT JOIN do pai para o filho.

## Resumo

Um self join usa dois aliases de uma tabela para relacionar suas linhas; alcança um nível de uma hierarquia por join e compara linhas dentro de uma tabela.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: RIGHT e FULL OUTER JOIN](../right-full-join/README.pt-BR.md) · [Próxima: CROSS JOIN e produtos cartesianos acidentais](../cross-join/README.pt-BR.md)
