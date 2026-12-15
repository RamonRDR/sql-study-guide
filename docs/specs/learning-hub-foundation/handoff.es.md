# Handoff

[English](handoff.md) · [Português](handoff.pt-BR.md) · [Español](handoff.es.md) · [Especificación](README.es.md) · [Contrato de integración](integration-contract.es.md)

Solo referencia; no está activo. El pin de contenido es el commit de cierre del Sprint 17 en main; la revisión de las herramientas que lo comprueban, la revisión de este handoff y cualquier futura etiqueta o commit de release se aprueban y registran por separado, nunca se incrustan como un SHA autorreferente. El lock de referencia es un fixture de prueba, no un lock activo de registro ni de sitio.

- Revisión del contenido: `711f4c9cb4dfdfb12d079996c107b9077f29d63d`
- Tree: `59cdbbd926af25fa16da4581543dece2d8ff3567`
- 554 archivos regulares (100644), 172 directorios, 3.994.045 bytes; archivo más grande de 367.816 bytes.
- [Lock de referencia](../../../tests/fixtures/learning-hub/reference-lock.json) · [Esquema del lock](../../../schemas/revision-lock.schema.json) · [Consumidor](../../../scripts/learning_hub_consumer.py) · [Pruebas](../../../tests/test_learning_hub_consumer.py)

Ejecútelo desde herramientas aprobadas por separado, con un repositorio local existente que ya contenga los objetos fijados y un lock aprobado de forma independiente. El consumidor no adquiere nada: los objetos ausentes dan HOLD. La salida 0 significa PASS tras todas las comprobaciones; la salida 1 es HOLD con una categoría fija; la salida 2 es un error de uso. Este comando es documentación para mantenedores, no un requisito para quien estudia.

```text
python -m scripts.learning_hub_consumer --repository PATH --lock PATH
```

Mantenimiento: el consumidor comprueba un snapshot fijado con los validadores y renderizadores de confianza actuales. Un cambio en la salida generada, en un esquema o en un validador, por tanto, hace que un pin antiguo dé HOLD (content). Planifique ese cambio junto con una actualización revisada aparte del lock de referencia a una revisión que las nuevas herramientas acepten; el lock nunca puede apuntar al propio commit del cambio.

Próximos pasos fuera de este sprint, cada uno con su propia aprobación: la identidad visual del repositorio, el social preview y una release con etiqueta; después, un cambio revisado en el registro que añada un adaptador sql, incluya esta guía después de las guías ya publicadas con el pin de la release aprobada y añada enlaces recíprocos en los README del Learning Hub.
