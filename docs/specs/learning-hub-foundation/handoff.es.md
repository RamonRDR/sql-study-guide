# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Especificación](README.es.md) · [Contrato de integración](integration-contract.es.md)

Solo referencia; no está activo. El pin de contenido es el commit de la release v1.0.0 (etiqueta `v1.0.0`); la revisión de las herramientas que lo comprueban, la revisión de este handoff y cualquier futura etiqueta o commit de release se aprueban y registran por separado, nunca se incrustan como un SHA autorreferente. El lock de referencia es un fixture de prueba, no un lock activo de registro ni de sitio.

- Revisión del contenido: `7fbe37bea9fda46fd5ae0e2978df021985e11920`
- Tree: `7dcbdce5b3121f99cc8fa2955975ba98774f9666`
- 622 archivos regulares (100644), 182 directorios, 4.791.885 bytes; archivo más grande de 367.816 bytes.
- [Lock de referencia](../../../tests/fixtures/learning-hub/reference-lock.json) · [Esquema del lock](../../../schemas/revision-lock.schema.json) · [Consumidor](../../../scripts/learning_hub_consumer.py) · [Pruebas](../../../tests/test_learning_hub_consumer.py)

Ejecútelo desde herramientas aprobadas por separado, con un repositorio local existente que ya contenga los objetos fijados y un lock aprobado de forma independiente. El consumidor no adquiere nada: los objetos ausentes dan HOLD. La salida 0 significa PASS tras todas las comprobaciones; la salida 1 es HOLD con una categoría fija; la salida 2 es un error de uso. Este comando es documentación para mantenedores, no un requisito para quien estudia.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Mantenimiento: el consumidor comprueba un snapshot fijado con los validadores y renderizadores de confianza actuales. Un cambio en la salida generada, en un esquema o en un validador, por tanto, hace que un pin antiguo dé HOLD (content). Planifique ese cambio junto con una actualización revisada aparte del lock de referencia a una revisión que las nuevas herramientas acepten; el lock nunca puede apuntar al propio commit del cambio.

Estado de la integración: el registro del Learning Hub incluye esta guía con el adaptador sql revisado y el lock de la v1.0.0 ([learning-hub#10](https://github.com/RamonRDR/learning-hub/pull/10), [#11](https://github.com/RamonRDR/learning-hub/pull/11)); los enlaces recíprocos en los README están en los repositorios de Python ([#124](https://github.com/RamonRDR/python-study-guide/pull/124)), Git ([#28](https://github.com/RamonRDR/git-study-guide/pull/28)) y el perfil ([#6](https://github.com/RamonRDR/RamonRDR/pull/6)). El pin de referencia anterior era el commit de cierre del Sprint 17, `711f4c9`, cuyos blobs bloqueados son idénticos a los de la v1.0.0. [Guías relacionadas](related-guides.es.md)
