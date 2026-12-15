# Contrato de integração

[English](integration-contract.md) · [Português](integration-contract.pt-BR.md) · [Español](integration-contract.es.md) · [Especificação](README.pt-BR.md) · [Handoff](handoff.pt-BR.md)

## Identidade e inventário

O guia independente com licença MIT é canônico; o inglês é o idioma principal, com paridade em português e espanhol. Contrato do manifesto 0.2.0; catálogos de referência, avaliações, entrevistas e simulados 1.0.0; dataset v1.0.0. Na revisão fixada: 14 módulos, 122 entradas publicadas (94 aulas, 8 projetos, 12 categorias de referência, 8 entradas de navegação de avaliação), 366 caminhos localizados, nenhuma planejada, status do guia publicado. Registros de avaliação: 160 quizzes (64/64/32), 30 exercícios SQL (12/12/6), 60 perguntas técnicas (24/24/12) e 3 simulados (1/1/1; 30/45/60 minutos), além de 8 projetos (3/3/2) e 100 operações de referência. Idiomas, variantes de dialeto e entradas de navegação não somam atividades. Um consumidor mantém os IDs nativos, a ordem a partir de 1, os pré-requisitos, os mapas de idioma, a dificuldade e a senioridade recomendada como campos distintos, e os campos nativos de vínculo (entryId, sourceIds, IDs de rodada); deriva anterior e próximo da ordem do manifesto e não inventa mapeamentos.

As respostas dos quizzes mantêm a semântica tipada exata; os exercícios mantêm as linhas esperadas exatas por motor; as perguntas técnicas valem C/J/V/S 0–8 e os simulados 0–24, avaliados por uma pessoa, com a prioridade da segurança. Sem certificação, promessa de resposta oculta nem agregado de proficiência.

## Lock

O lock 1.0.0 é JSON UTF-8 estrito de no máximo 32 KiB: lockVersion, guideId, uma revisão e uma tree completas de 40 hexadecimais minúsculos, as versões exatas (manifesto 0.2.0; referências, avaliações, entrevistas e simulados 1.0.0) e os IDs de blob do Git de exatamente estes doze caminhos:

| Caminho |
| --- |
| `curriculum/manifest.json` |
| `curriculum/reference-catalog.json` |
| `curriculum/assessment-catalog.json` |
| `curriculum/interview-catalog.json` |
| `curriculum/mock-catalog.json` |
| `schemas/curriculum-manifest.schema.json` |
| `schemas/reference-catalog.schema.json` |
| `schemas/assessment-catalog.schema.json` |
| `schemas/interview-catalog.schema.json` |
| `schemas/mock-catalog.schema.json` |
| `dataset/inventory/schema.sql` |
| `dataset/inventory/seed.sql` |

## Fronteira de confiança offline

Um lock só é adotado depois que quem chama o compara com o pin aprovado separadamente; um lock autoconsistente não é uma aprovação, e a identidade de objetos do Git não é verificação de assinatura. O consumidor roda a partir de ferramentas confiáveis contra um repositório local existente. Ele desativa replacement objects, lazy fetch, todo protocolo de transferência, a configuração de sistema e global do Git e o fsmonitor, recusa clones parciais e chama o Git sem shell com timeout de 60 segundos por comando. Nunca faz checkout, fetch, escrita, importação nem execução de conteúdo do snapshot. Lê o commit e a tree pelo ID completo, lista a tree recursiva completa, incluindo cada entrada de diretório, e aceita só diretórios e blobs 100644 com caminhos ASCII de letras, dígitos, ponto, hífen e sublinhado, com no máximo 240 caracteres e 16 níveis, sem segmentos de ponto, sem nomes reservados do Windows e sem colisões de maiúsculas ou de arquivo e diretório, dentro de 2.048 entradas (arquivos e diretórios), 4 MiB por blob e 32 MiB no total. Cada blob é lido pelo ID completo e seu hash do Git é recalculado.

## Validação

Os cinco schemas do snapshot precisam ser idênticos byte a byte aos schemas das ferramentas confiáveis. Em seguida os validadores confiáveis rodam em memória: o manifesto com suas páginas publicadas, os quatro catálogos com suas páginas geradas byte a byte e todo link Markdown local resolvido contra o inventário exato do snapshot; links externos não são buscados. Uma execução retorna PASS (saída 0) ou HOLD (saída 1) com uma categoria fixa, lock, objects, tree ou content, e nunca imprime caminhos, erros ou saída de processos brutos; erros de uso saem com 2. Quando as ferramentas confiáveis mudam um renderizador ou um schema, o lock de referência precisa passar para uma revisão produzida por essas ferramentas.

## Responsabilidades e limites

O registro em RamonRDR/learning-hub hoje lista só os adaptadores python e git; um adaptador sql é uma mudança futura, revisada separadamente, que precisa mapear estes tipos explicitamente, incluindo reference-category e o tipo de exercício SQL. O futuro registro ou site é responsável por ativação, sanitização, renderização, alternativa acessível e progresso por ID estável e revisão, sem requisições ao GitHub por visitante nem shell no servidor. Esta sprint não ativa entrada de registro, release, tag, chamada para ação, trilha de carreira, site, runtime nem corretor.
