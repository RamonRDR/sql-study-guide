# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Especificação](README.pt-BR.md) · [Contrato de integração](integration-contract.pt-BR.md)

Apenas referência; não está ativo. O pin de conteúdo é o commit da release v1.0.0 (tag `v1.0.0`); a revisão das ferramentas que o conferem, a revisão deste handoff e qualquer futura tag ou commit de release são aprovadas e registradas separadamente, nunca embutidas como um SHA autorreferente. O lock de referência é um fixture de teste, não um lock ativo de registro ou de site.

- Revisão do conteúdo: `7fbe37bea9fda46fd5ae0e2978df021985e11920`
- Tree: `7dcbdce5b3121f99cc8fa2955975ba98774f9666`
- 622 arquivos regulares (100644), 182 diretórios, 4.791.885 bytes; maior arquivo com 367.816 bytes.
- [Lock de referência](../../../tests/fixtures/learning-hub/reference-lock.json) · [Schema do lock](../../../schemas/revision-lock.schema.json) · [Consumidor](../../../scripts/learning_hub_consumer.py) · [Testes](../../../tests/test_learning_hub_consumer.py)

Rode a partir de ferramentas aprovadas separadamente, com um repositório local existente que já contenha os objetos fixados e um lock aprovado de forma independente. O consumidor não adquire nada: objetos ausentes resultam em HOLD. Saída 0 significa PASS depois de todas as checagens; saída 1 é HOLD com uma categoria fixa; saída 2 é erro de uso. Este comando é documentação para mantenedores, não um requisito para quem estuda.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Manutenção: o consumidor checa um snapshot fixado com os validadores e renderizadores confiáveis atuais. Uma mudança na saída gerada, num schema ou num validador, portanto, faz um pin antigo dar HOLD (content). Planeje essa mudança junto com uma atualização revisada à parte do lock de referência para uma revisão que as novas ferramentas aceitem; o lock nunca pode apontar para o próprio commit da mudança.

Situação da integração: o registro do Learning Hub lista este guia com o adaptador sql revisado e o lock da v1.0.0 ([learning-hub#10](https://github.com/RamonRDR/learning-hub/pull/10), [#11](https://github.com/RamonRDR/learning-hub/pull/11)); os links recíprocos nos READMEs estão nos repositórios do Python ([#124](https://github.com/RamonRDR/python-study-guide/pull/124)), do Git ([#28](https://github.com/RamonRDR/git-study-guide/pull/28)) e do perfil ([#6](https://github.com/RamonRDR/RamonRDR/pull/6)). O pin de referência anterior era o commit de encerramento da Sprint 17, `711f4c9`, cujos blobs travados são idênticos aos da v1.0.0. [Guias relacionados](related-guides.pt-BR.md)
