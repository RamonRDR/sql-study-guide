# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Especificação](README.pt-BR.md) · [Contrato de integração](integration-contract.pt-BR.md)

Apenas referência; não está ativo. O pin de conteúdo é o commit de encerramento da Sprint 17 na main; a revisão das ferramentas que o conferem, a revisão deste handoff e qualquer futura tag ou commit de release são aprovadas e registradas separadamente, nunca embutidas como um SHA autorreferente. O lock de referência é um fixture de teste, não um lock ativo de registro ou de site.

- Revisão do conteúdo: `711f4c9cb4dfdfb12d079996c107b9077f29d63d`
- Tree: `59cdbbd926af25fa16da4581543dece2d8ff3567`
- 554 arquivos regulares (100644), 172 diretórios, 3.994.045 bytes; maior arquivo com 367.816 bytes.
- [Lock de referência](../../../tests/fixtures/learning-hub/reference-lock.json) · [Schema do lock](../../../schemas/revision-lock.schema.json) · [Consumidor](../../../scripts/learning_hub_consumer.py) · [Testes](../../../tests/test_learning_hub_consumer.py)

Rode a partir de ferramentas aprovadas separadamente, com um repositório local existente que já contenha os objetos fixados e um lock aprovado de forma independente. O consumidor não adquire nada: objetos ausentes resultam em HOLD. Saída 0 significa PASS depois de todas as checagens; saída 1 é HOLD com uma categoria fixa; saída 2 é erro de uso. Este comando é documentação para mantenedores, não um requisito para quem estuda.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Manutenção: o consumidor checa um snapshot fixado com os validadores e renderizadores confiáveis atuais. Uma mudança na saída gerada, num schema ou num validador, portanto, faz um pin antigo dar HOLD (content). Planeje essa mudança junto com uma atualização revisada à parte do lock de referência para uma revisão que as novas ferramentas aceitem; o lock nunca pode apontar para o próprio commit da mudança.

Próximos passos fora desta sprint, cada um com aprovação própria: a identidade visual do repositório, o social preview e uma release com tag; depois, uma mudança revisada no registro que acrescente um adaptador sql, inclua este guia depois dos guias já publicados com o pin da release aprovada e acrescente links recíprocos nos READMEs do Learning Hub.
