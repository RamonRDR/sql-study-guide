# Simulado Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

- Concluir um simulado Junior de 30 minutos com autoavaliação
- Explicar consultas básicas, joins e uma alteração segura de uma linha num simulado de 30 minutos

## Pré-requisitos

[Quizzes Junior](../../../quizzes/junior/README.pt-BR.md) · [Perguntas de entrevista técnica](../../../interviews/questions/README.pt-BR.md)

## Instruções

Faça o simulado sozinho ou com uma pessoa como entrevistadora e respeite a agenda. Responda em voz alta ou por escrito usando só o cenário e o dataset fictício de prática; se testar SQL, use um banco descartável, nunca um real. Leia só o cenário e as rodadas antes de responder; as notas abaixo são para a pessoa entrevistadora, ou para você depois de responder. Quem entrevista faz a pergunta de cada rodada e o aprofundamento dentro do tempo da rodada, esclarece sem dar a resposta nem mudar os fatos e registra evidências para cada nota. Quando o tempo de uma rodada acabar, siga em frente; o que ficar sem resposta vale 0.

[Catálogo canônico](../../../curriculum/mock-catalog.json) · [Especificação técnica](../../../docs/specs/mock-interviews/README.pt-BR.md)

## Cenário

Primeira semana na equipe de dados de uma pequena loja. A loja usa o dataset fictício de inventário no SQLite, com uma cópia em PostgreSQL para testes. Os pedidos vêm de vendas e do suporte; explique seu raciocínio, não sintaxe decorada.

Dificuldade: Fundamental · Senioridade recomendada: Junior.

## Agenda

- Abertura · 3 min
- MJ01-R1 · Um relatório de pedidos recentes · 7 min
- MJ01-R2 · Contar pedidos por cliente · 8 min
- MJ01-R3 · Cancelar um pedido com segurança · 8 min
- Encerramento · 4 min

**Total: 30 min**

## Rodadas

### MJ01-R1 · Um relatório de pedidos recentes (7 min)

Referências curriculares: [Filtrando com WHERE](../../../modules/m02/where-filters/README.pt-BR.md) · [Ordenando com ORDER BY](../../../modules/m02/order-by/README.pt-BR.md) · [LIMIT e OFFSET](../../../modules/m02/limit-offset/README.pt-BR.md) · [INNER JOIN](../../../modules/m04/inner-join/README.pt-BR.md)

**Pergunta:** Vendas quer os pedidos enviados mais recentes, no máximo cinco, com o nome do cliente. Descreva a consulta e como você saberia que o resultado está certo.

**Aprofundamento:** Vendas agora também quer os clientes que nunca tiveram um pedido enviado, listados sem pedido. O que muda?

### MJ01-R2 · Contar pedidos por cliente (8 min)

Referências curriculares: [LEFT JOIN e correspondências ausentes](../../../modules/m04/left-join/README.pt-BR.md) · [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../../modules/m03/count-variants/README.pt-BR.md) · [NULL e lógica de três valores](../../../modules/m01/null-semantics/README.pt-BR.md)

**Pergunta:** Um relatório do suporte lista todos os clientes com sua quantidade de pedidos. Um cliente que nunca fez pedido aparece com 1. Explique a causa e a correção.

**Aprofundamento:** O suporte agora quer contar só pedidos enviados. Onde WHERE o.status = 'shipped' dá errado?

### MJ01-R3 · Cancelar um pedido com segurança (8 min)

Referências curriculares: [UPDATE](../../../modules/m07/update/README.pt-BR.md) · [Transações e ACID](../../../modules/m07/transactions/README.pt-BR.md) · [Restrições UNIQUE e CHECK](../../../modules/m06/unique-and-check/README.pt-BR.md)

**Pergunta:** Numa cópia descartável do banco, um cliente pede para cancelar um pedido pendente. Explique os passos que você seguiria e o que faria você parar.

**Aprofundamento:** O UPDATE informa 0 linhas alteradas. O que você faz?

## Notas para a pessoa entrevistadora

Leia depois de responder. A resposta modelo é uma boa resposta, não a única: aceite raciocínios tecnicamente equivalentes e justificados.

### MJ01-R1 · Um relatório de pedidos recentes

**Resposta modelo:** Faça join de orders com customers por customer_id, filtre WHERE o.status = 'shipped' e ordene com ORDER BY o.ordered_on DESC, o.order_id DESC antes do LIMIT 5: a data carrega o significado e o order_id único desempata, então as linhas retornadas são determinísticas. Um inner join é seguro aqui porque customer_id é uma chave estrangeira obrigatória. Para conferir, conte antes os pedidos enviados (o dataset de prática tem três, então o relatório retorna três linhas, não cinco) e compare uma linha com a tabela orders à mão.

**Resposta esperada ao aprofundamento:** Partir de customers com LEFT JOIN e mover o teste de status para a cláusula ON; no WHERE ele removeria os clientes sem correspondência.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Filtra, faz o join e ordena corretamente com um desempate único
- J: Explica por que o inner join é seguro e por que o desempate importa
- V: Confere a quantidade esperada de linhas e uma linha à mão
- S: Declara as suposições sobre "recente" e as confirma com vendas

**Erros comuns**

- Usar LIMIT sem ORDER BY, ou ordenar só pela data, de modo que empates mudem o resultado entre execuções

### MJ01-R2 · Contar pedidos por cliente

**Resposta modelo:** O relatório usa um LEFT JOIN de customers para orders, o que está certo porque mantém todos os clientes, mas conta com count(*). Para um cliente sem pedidos o join produz uma linha cujas colunas de pedido são NULL, e count(*) conta essa linha. count(o.order_id) conta só valores não NULL, então esse cliente aparece com 0. Mantenha o LEFT JOIN, agrupe pela chave do cliente e confira com o cliente que não tem pedidos (o cliente 5 no dataset de prática) e com um que tem dois.

**Resposta esperada ao aprofundamento:** No WHERE ele remove as linhas com NULL e os clientes sem pedidos enviados somem; ponha a condição na cláusula ON ou conte condicionalmente.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Identifica count(*) sobre a linha preservada como a causa e usa count(o.order_id)
- J: Explica por que o LEFT JOIN fica e como NULL afeta a contagem
- V: Testa com um cliente sem pedidos e outro com vários
- S: Explica o defeito ao suporte sem culpar quem fez o relatório

**Erros comuns**

- Trocar para inner join, o que esconde o cliente em vez de mostrar 0

### MJ01-R3 · Cancelar um pedido com segurança

**Resposta modelo:** Primeiro rode SELECT order_id, status FROM orders WHERE order_id = ? AND status = 'pending' com o ID do pedido como parâmetro e confirme exatamente uma linha. Depois BEGIN, rode UPDATE orders SET status = 'cancelled' WHERE order_id = ? AND status = 'pending', confira que exatamente uma linha mudou e faça COMMIT; caso contrário, ROLLBACK. Manter status = 'pending' no WHERE faz uma segunda tentativa não mudar nada, e o CHECK em status rejeita um valor digitado errado. Atualizar o status mantém o histórico do pedido; excluir a linha o perderia e, com chaves estrangeiras aplicadas, falharia de qualquer forma enquanto order_items a referenciam.

**Resposta esperada ao aprofundamento:** Fazer rollback e investigar: o pedido já não está pendente ou o ID está errado; nunca tentar de novo com um WHERE mais amplo.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Usa um UPDATE protegido numa transação com parâmetro
- J: Explica por que a proteção por status e a transação tornam a alteração segura para repetir
- V: Faz a prévia com SELECT e confere a quantidade de linhas alteradas antes do COMMIT
- S: Para e pergunta quando o resultado é inesperado e trabalha só na cópia

**Erros comuns**

- Rodar o UPDATE sem cláusula WHERE ou excluir o pedido em vez de mudar seu status

## Avaliação humana

Avaliação apenas humana. Em cada rodada, pontue C correção técnica, J justificativa e trade-offs, V verificação e evidências, e S segurança e comunicação com 0 (ausente ou errado), 1 (parcialmente correto, com uma lacuna relevante) ou 2 (completo e fundamentado), usando as âncoras da rodada. Cada rodada vale 0–8 e a sessão 0–24: 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Uma proposta criticamente insegura, como uma escrita não testada ou sem proteção em dados de produção, restaurar por cima da produção perdendo dados, expor dados pessoais ou um segredo, conceder posse ou direitos de superusuário, ou apresentar evidências que não foram coletadas, torna a sessão insuficiente qualquer que seja a nota; registre o motivo e a alternativa segura e mantenha a nota bruta. Abertura, encerramento e aprofundamentos não somam pontos. É prática, não um corretor automático, uma certificação nem uma promessa de contratação.

### Folha de pontuação

| Rodada | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MJ01-R1 |  |  |  |  | /8 |
| MJ01-R2 |  |  |  |  | /8 |
| MJ01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Feedback

Nos minutos de encerramento, registre um ponto forte e uma lacuna, cada um com a rodada e a âncora como evidência; uma melhoria concreta ligada a uma referência curricular acima; as notas C/J/V/S, o total e qualquer veto com sua alternativa segura; e uma data para repetir o simulado com a mesma rubrica e conferir o progresso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Perguntas de entrevista técnica](../../../interviews/questions/README.pt-BR.md) · [Próximo: Simulado Mid-level](../../../interviews/mocks/mid/README.pt-BR.md)
