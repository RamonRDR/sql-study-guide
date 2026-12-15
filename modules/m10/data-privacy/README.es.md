# Datos sensibles y privacidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Minimizar, enmascarar y proteger datos personales en bases de desarrollo

## Prerrequisitos

[Configuración de conexión y secretos](../connection-secrets/README.es.md).

## Conceptos

Los datos personales identifican a las personas directamente, como nombres y emails, o indirectamente, combinando campos. Leyes como el RGPD y la LGPD de Brasil exigen una finalidad para recogerlos, minimización, protección, límites de conservación y supresión a petición. Para quien desarrolla, la regla más sencilla es que los datos personales reales no pertenecen a bases de desarrollo, pruebas o formación.

Minimizar significa guardar y exponer solo lo que una tarea necesita: un informe de totales de pedidos no necesita emails. Las vistas y los privilegios de columna exponen subconjuntos. El enmascaramiento oculta parte de un valor al mostrarlo, como la parte local de un email. La seudonimización sustituye los identificadores por otros artificiales que mantienen los datos útiles para pruebas; solo es reversible mediante una correspondencia aparte, que debe protegerse o no conservarse. La anonimización elimina cualquier vínculo con una persona y es más difícil de lo que parece, porque las combinaciones de campos pueden identificar a personas.

Los dominios reservados como example.com y example.test, y los nombres inventados como los de este dataset, son seguros para ejemplos. Después de transformar los datos, comprueba que no queda nada del original.

## Ejemplos

Enmascarar los emails para mostrarlos; las funciones de texto difieren entre motores:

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

Crear una copia seudonimizada de los clientes para desarrollo:

```sql
-- SQLite and PostgreSQL
DROP TABLE IF EXISTS dev_customers;
CREATE TEMP TABLE dev_customers AS SELECT customer_id, 'Customer ' || customer_id AS name, 'customer' || customer_id || '@example.test' AS email FROM customers;
SELECT customer_id, name, email FROM dev_customers ORDER BY customer_id;
```

Comprobar que no ha sobrevivido ningún email ni nombre original:

```sql
SELECT COUNT(*) AS leaked FROM dev_customers AS d JOIN customers AS c ON c.email = d.email OR c.name = d.name;
```

## Resultados esperados

Las dos consultas de enmascaramiento devuelven los cinco clientes con emails enmascarados que conservan solo la primera letra, tres asteriscos y el dominio. La copia de desarrollo tiene de Customer 1 a Customer 5, con emails de customer1@example.test a customer5@example.test. La comprobación de fugas devuelve 0.

## Errores comunes

Copiar datos de producción a desarrollo sin cambios. Enmascarar solo en pantalla mientras las exportaciones y los logs conservan los valores completos. Guardar la correspondencia de seudónimos a personas junto a los datos. Tratar los datos seudonimizados como anónimos.

## Seguridad

El dataset es ficticio y usa dominios de ejemplo reservados. La copia de desarrollo es una tabla temporal. Nunca uses datos personales reales en bases de práctica.

## Actividad guiada

Añade una copia seudonimizada de orders que conserve las fechas y los totales de los pedidos pero se vincule solo a dev_customers, y escribe una comprobación de que cada total de pedido original aparece en la copia exactamente una vez.

## Resumen

Recoge y expón el mínimo de datos personales, enmascáralos o seudonimízalos fuera de producción y comprueba que no se filtra nada del original.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Copia de seguridad y restauración](../backup-restore/README.es.md)
