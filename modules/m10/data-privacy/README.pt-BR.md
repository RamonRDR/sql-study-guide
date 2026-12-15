# Dados sensíveis e privacidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Minimizar, mascarar e proteger dados pessoais em bancos de desenvolvimento

## Pré-requisitos

[Configurações de conexão e segredos](../connection-secrets/README.pt-BR.md).

## Conceitos

Dados pessoais identificam pessoas diretamente, como nomes e emails, ou indiretamente, pela combinação de campos. Leis como o GDPR e a LGPD exigem uma finalidade para a coleta, minimização, proteção, limites de retenção e exclusão a pedido. Para quem desenvolve, a regra mais simples é que dados pessoais reais não pertencem a bancos de desenvolvimento, teste ou treinamento.

Minimização significa guardar e expor apenas o que uma tarefa precisa: um relatório de totais de pedidos não precisa de emails. Views e privilégios de coluna expõem subconjuntos. Mascaramento esconde parte de um valor na exibição, como a parte local de um email. Pseudonimização substitui identificadores por outros artificiais, que mantêm os dados úteis para testes; ela só é reversível por um mapeamento separado, que precisa ser protegido ou simplesmente não ser guardado. Anonimização remove qualquer ligação com uma pessoa e é mais difícil do que parece, porque combinações de campos podem identificar pessoas.

Domínios reservados como example.com e example.test, e nomes inventados como os deste dataset, são seguros para exemplos. Depois de transformar os dados, verifique que nada do original permaneceu.

## Exemplos

Mascarar emails para exibição; as funções de texto diferem entre os motores:

```sql
-- SQLite
SELECT customer_id, substr(email, 1, 1) || '***' || substr(email, instr(email, '@')) AS masked_email FROM customers ORDER BY customer_id;
-- PostgreSQL
SELECT customer_id, substr(email, 1, 1) || '***' || substr(email, strpos(email, '@')) AS masked_email FROM customers ORDER BY customer_id;
```

```text
1  a***@example.com
2  b***@example.com
3  c***@example.com
4  d***@example.com
5  e***@example.com
```

Criar uma cópia pseudonimizada dos clientes para desenvolvimento:

```sql
-- SQLite and PostgreSQL
DROP TABLE IF EXISTS dev_customers;
CREATE TEMP TABLE dev_customers AS SELECT customer_id, 'Customer ' || customer_id AS name, 'customer' || customer_id || '@example.test' AS email FROM customers;
SELECT customer_id, name, email FROM dev_customers ORDER BY customer_id;
```

Verificar que nenhum email ou nome original sobreviveu:

```sql
SELECT COUNT(*) AS leaked FROM dev_customers AS d JOIN customers AS c ON c.email = d.email OR c.name = d.name;
```

## Resultados esperados

As duas consultas de mascaramento retornam os cinco clientes com emails mascarados que mantêm apenas a primeira letra, três asteriscos e o domínio. A cópia de desenvolvimento tem Customer 1 a Customer 5, com emails de customer1@example.test a customer5@example.test. A verificação de vazamento retorna 0.

## Erros comuns

Copiar dados de produção para desenvolvimento sem alteração. Mascarar só na tela enquanto exportações e logs guardam os valores completos. Guardar o mapeamento dos pseudônimos para as pessoas junto com os dados. Tratar dados pseudonimizados como anônimos.

## Segurança

O dataset é fictício e usa domínios de exemplo reservados. A cópia de desenvolvimento é uma tabela temporária. Nunca use dados pessoais reais em bancos de prática.

## Atividade guiada

Acrescente uma cópia pseudonimizada de orders que mantenha as datas e os totais dos pedidos, mas se ligue apenas a dev_customers, e escreva uma verificação de que cada total de pedido original aparece na cópia exatamente uma vez.

## Resumo

Colete e exponha o mínimo possível de dados pessoais, mascare ou pseudonimize fora da produção e verifique que nada do original vaza.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Backup e restauração](../backup-restore/README.pt-BR.md)
