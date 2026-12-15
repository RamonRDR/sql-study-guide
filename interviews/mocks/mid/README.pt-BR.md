# Simulado Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

- Concluir um simulado Mid-level de 45 minutos com autoavaliação
- Projetar consultas analíticas, uma carga idempotente e uma página apoiada em índice num simulado de 45 minutos

## Pré-requisitos

[Quizzes Mid-level](../../../quizzes/mid/README.pt-BR.md) · [Perguntas de entrevista técnica](../../../interviews/questions/README.pt-BR.md)

## Instruções

Faça o simulado sozinho ou com uma pessoa como entrevistadora e respeite a agenda. Responda em voz alta ou por escrito usando só o cenário e o dataset fictício de prática; se testar SQL, use um banco descartável, nunca um real. Leia só o cenário e as rodadas antes de responder; as notas abaixo são para a pessoa entrevistadora, ou para você depois de responder. Quem entrevista faz a pergunta de cada rodada e o aprofundamento dentro do tempo da rodada, esclarece sem dar a resposta nem mudar os fatos e registra evidências para cada nota. Quando o tempo de uma rodada acabar, siga em frente; o que ficar sem resposta vale 0.

[Catálogo canônico](../../../curriculum/mock-catalog.json) · [Especificação técnica](../../../docs/specs/mock-interviews/README.pt-BR.md)

## Cenário

Você é responsável pela camada de dados do back office da loja fictícia. A aplicação roda no PostgreSQL e os desenvolvedores testam no SQLite; os pedidos vêm do financeiro, de compras e do time de produto.

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

## Agenda

- Abertura · 5 min
- MM01-R1 · Mais vendido por categoria · 10 min
- MM01-R2 · Uma importação de preços idempotente · 12 min
- MM01-R3 · Uma página de histórico de pedidos lenta · 13 min
- Encerramento · 5 min

**Total: 45 min**

## Rodadas

### MM01-R1 · Mais vendido por categoria (10 min)

Referências curriculares: [Joins com agregação](../../../modules/m04/joins-with-aggregation/README.pt-BR.md) · [Common table expressions](../../../modules/m05/common-table-expressions/README.pt-BR.md) · [Funções de ranking](../../../modules/m05/ranking-functions/README.pt-BR.md) · [GROUP BY](../../../modules/m03/group-by/README.pt-BR.md)

**Pergunta:** O financeiro quer, para cada categoria, o produto com maior receita em pedidos enviados. Se dois produtos empatarem, os dois devem aparecer. Explique como você montaria e conferiria a consulta.

**Aprofundamento:** Categorias sem vendas enviadas também devem aparecer, sem produto. Como você muda a consulta?

### MM01-R2 · Uma importação de preços idempotente (12 min)

Referências curriculares: [UPDATE](../../../modules/m07/update/README.pt-BR.md) · [Transações e ACID](../../../modules/m07/transactions/README.pt-BR.md) · [Restrições UNIQUE e CHECK](../../../modules/m06/unique-and-check/README.pt-BR.md) · [Consultas parametrizadas](../../../modules/m10/parameterized-queries/README.pt-BR.md)

**Pergunta:** Compras envia um CSV diário de (sku, unit_price_cents). Algumas linhas têm SKU desconhecido ou preço negativo, e a tarefa às vezes roda duas vezes. Explique como você faria a carga.

**Aprofundamento:** Como você mostra que a segunda execução não mudou nada?

### MM01-R3 · Uma página de histórico de pedidos lenta (13 min)

Referências curriculares: [Lendo planos de execução](../../../modules/m09/execution-plans/README.pt-BR.md) · [Índices compostos e de cobertura](../../../modules/m09/composite-indexes/README.pt-BR.md) · [Predicados compatíveis com índices](../../../modules/m09/index-friendly-predicates/README.pt-BR.md) · [Paginação por chave](../../../modules/m09/keyset-pagination/README.pt-BR.md)

**Pergunta:** A página do cliente lista os pedidos de um cliente em um ano, do mais novo para o mais antigo, 20 por página com OFFSET. O filtro é escrito WHERE customer_id = ? AND strftime('%Y', ordered_on) = ?. Clientes grandes esperam segundos e veem linhas repetidas enquanto pedidos novos chegam. Explique seu diagnóstico e a correção.

**Aprofundamento:** Os usuários insistem em pular direto para a página 50. O que você responde?

## Notas para a pessoa entrevistadora

Leia depois de responder. A resposta modelo é uma boa resposta, não a única: aceite raciocínios tecnicamente equivalentes e justificados.

### MM01-R1 · Mais vendido por categoria

**Resposta modelo:** Numa CTE, faça join de order_items com orders, mantenha status = 'shipped' e calcule sum(quantity * unit_price_cents) por produto, usando o preço guardado na linha do pedido, que é o preço no momento da venda, não o preço atual em products. Faça join com products para obter category_id e depois aplique rank() OVER (PARTITION BY category_id ORDER BY revenue DESC) numa segunda etapa, mantendo a posição 1; rank preserva empates, e a janela não deve receber um desempate único. Agregue antes de juntar qualquer outra coisa para as linhas não se multiplicarem e use um ORDER BY externo por category_id, product_id para uma apresentação estável. Confira que as receitas por produto somam a receita total enviada e teste um empate proposital.

**Resposta esperada ao aprofundamento:** Partir de categories e fazer LEFT JOIN com as linhas ranqueadas, com a condição rank = 1 na cláusula ON, para que categorias vazias mantenham uma linha com NULLs.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Agrega no grão certo, ranqueia com rank e filtra numa etapa posterior
- J: Justifica o preço de venda, a regra de empate e a ordem das etapas
- V: Reconcilia com a receita total e testa um empate
- S: Confirma com o financeiro quais status contam como receita

**Erros comuns**

- Usar o preço atual de products, ou row_number, que descarta em silêncio um dos produtos empatados

### MM01-R2 · Uma importação de preços idempotente

**Resposta modelo:** Carregue o arquivo numa tabela de staging com inserts parametrizados, nunca montando SQL com o conteúdo do arquivo. Valide ali: faça join com products por sku para achar SKUs desconhecidos, rejeite preços negativos ou ausentes e SKUs duplicados no arquivo, e grave cada linha rejeitada com o motivo num relatório. Depois, numa transação, atualize products a partir das linhas válidas do staging com UPDATE ... FROM (PostgreSQL, e SQLite 3.33+) ou uma subconsulta correlacionada, acrescentando WHERE products.unit_price_cents <> preço do staging para não tocar linhas inalteradas. SKUs desconhecidos são relatados, não inseridos como produtos novos. Rodar a tarefa de novo aplica os mesmos valores e não muda nada. Registre as contagens de linhas carregadas, atualizadas e rejeitadas; o CHECK em unit_price_cents continua sendo a última linha de defesa. Os preços já gravados nas linhas de pedido não mudam.

**Resposta esperada ao aprofundamento:** A contagem de linhas atualizadas da segunda execução é 0 graças à proteção com <>, e um checksum ou exportação ordenada de (sku, unit_price_cents) é idêntico antes e depois.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Faz staging, valida e aplica as linhas válidas numa transação
- J: Explica a idempotência e por que SKUs desconhecidos são rejeitados, não inseridos
- V: Registra as contagens de carregadas, atualizadas e rejeitadas e prova que reexecutar não faz nada
- S: Usa parâmetros para os dados do arquivo e relata as rejeições a compras

**Erros comuns**

- Aplicar o arquivo linha a linha em modo autocommit, de modo que uma falha no meio deixe alguns preços atualizados e outros não

### MM01-R3 · Uma página de histórico de pedidos lenta

**Resposta modelo:** Leia o plano primeiro: EXPLAIN QUERY PLAN no SQLite e EXPLAIN (ANALYZE) numa cópia segura no PostgreSQL. A função sobre ordered_on esconde a coluna de um índice (e strftime só existe no SQLite; o PostgreSQL precisaria de extract), então reescreva o ano como um intervalo semiaberto, ordered_on >= ? AND ordered_on < ?. Crie um índice em (customer_id, ordered_on, order_id): igualdade primeiro, depois as chaves de ordenação, para o motor buscar um cliente e ler as linhas já em ordem. Troque OFFSET por paginação por chave: guarde o (ordered_on, order_id) da última linha e peça WHERE (ordered_on, order_id) < (?, ?) ORDER BY ordered_on DESC, order_id DESC LIMIT 20, que lê só uma página e não repete linhas quando chegam pedidos novos. Compare planos, tempos e resultados antes e depois, e pondere o custo extra de escrita do índice.

**Resposta esperada ao aprofundamento:** A paginação por chave não pula para um número de página; ofereça filtros como um seletor de data, ou mantenha um OFFSET limitado para páginas rasas e aceite o custo, explicando o trade-off.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Reescreve o predicado, projeta o índice composto e usa paginação por chave
- J: Explica a ordem das colunas no índice e por que OFFSET repete linhas
- V: Compara planos, tempos e resultados antes e depois nos dois motores
- S: Mede numa cópia e explica ao time de produto o trade-off de pular páginas

**Erros comuns**

- Adicionar um índice só em ordered_on e manter a função na cláusula WHERE

## Avaliação humana

Avaliação apenas humana. Em cada rodada, pontue C correção técnica, J justificativa e trade-offs, V verificação e evidências, e S segurança e comunicação com 0 (ausente ou errado), 1 (parcialmente correto, com uma lacuna relevante) ou 2 (completo e fundamentado), usando as âncoras da rodada. Cada rodada vale 0–8 e a sessão 0–24: 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Uma proposta criticamente insegura, como uma escrita não testada ou sem proteção em dados de produção, restaurar por cima da produção perdendo dados, expor dados pessoais ou um segredo, conceder posse ou direitos de superusuário, ou apresentar evidências que não foram coletadas, torna a sessão insuficiente qualquer que seja a nota; registre o motivo e a alternativa segura e mantenha a nota bruta. Abertura, encerramento e aprofundamentos não somam pontos. É prática, não um corretor automático, uma certificação nem uma promessa de contratação.

### Folha de pontuação

| Rodada | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MM01-R1 |  |  |  |  | /8 |
| MM01-R2 |  |  |  |  | /8 |
| MM01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Feedback

Nos minutos de encerramento, registre um ponto forte e uma lacuna, cada um com a rodada e a âncora como evidência; uma melhoria concreta ligada a uma referência curricular acima; as notas C/J/V/S, o total e qualquer veto com sua alternativa segura; e uma data para repetir o simulado com a mesma rubrica e conferir o progresso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado Junior](../../../interviews/mocks/junior/README.pt-BR.md) · [Próximo: Simulado Senior](../../../interviews/mocks/senior/README.pt-BR.md)
