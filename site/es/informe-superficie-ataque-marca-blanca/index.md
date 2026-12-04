---
title: "Informe de superficie de ataque marca blanca para MSP"
description: "Informe mensual y pasivo de superficie de ataque para cada cliente, con su logo y comparación mes a mes. US$40 por cliente al mes. Agende 15 minutos."
url: "https://n03-tecnico-marca-blanca-msp.vercel.app/es/informe-superficie-ataque-marca-blanca/"
lang: "es"
updated: "2026-12-04"
---

## Qué cubre el informe

- Los registros públicos de Certificate Transparency, que muestran subdominios y fechas de caducidad de los TLS.
- Registros DNS.
- Protecciones del correo (SPF, DKIM, DMARC) y del navegador, como HSTS.
- Cruce con el catálogo de vulnerabilidades explotadas conocidas de CISA (KEV).
- Comparación mes a mes: hallazgos nuevos y resueltos, cada uno con gravedad y siguiente paso.

## Cómo funciona

- Solo con la autorización escrita del cliente final, que guarda usted.
- Solo revisión pasiva: sin escaneo de puertos ni pruebas activas.
- Recibe cada mes el informe con su logo y se lo envía a su cliente.
- Mi nombre no aparece.

## Muestra del entregable

Informe mensual hecho para un MSP ficticio, «Caribe IT Partners (demo)», y un cliente inventado. Esta muestra también trae datos de DMARC y Microsoft 365, que salen de los otros servicios:

[Informe mensual del cliente (PDF)](https://n03-tecnico-marca-blanca-msp.vercel.app/muestras/informe-mensual-es.pdf)

Caso público con el método: [P11](https://pp11-vigia-externo.vercel.app/es/)

## Precio y cómo contratar

US$40 por cliente al mes. Precio mayorista: usted pone el precio a su cliente.

- Primero NDA mutuo y acuerdo de subcontratación. La relación con el cliente, el contrato y el seguro siguen siendo suyos.
- Me da una cuenta nominal con MFA en sus herramientas. Las credenciales, solo por su gestor de contraseñas; nunca por chat ni correo.
- Registro cada hora contra un ticket. Recibe la hoja de horas con la factura.
- Los entregables van en español o inglés, con su logo, colores y datos de contacto. Mi nombre no aparece.

Trabajo de lunes a viernes, de 08:00 a 18:00 en Santo Domingo (UTC-4). Sin 24/7.

¿Primer proyecto conmigo? Hay un piloto de 10 horas por US$400, y en la página principal puede calcular un mes completo: [Calcule un mes](https://n03-tecnico-marca-blanca-msp.vercel.app/es/socios-msp/#calculadora)

### Lo que no incluye

- Escaneos de puertos o pruebas activas
- Revisar dominios sin la autorización escrita del cliente final
- Prometer que un cliente está seguro o cumple una norma

## Otros servicios de marca blanca

- [DMARC de marca blanca a p=reject para MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/es/dmarc-marca-blanca/)
- [Revisión de seguridad de Microsoft 365 de marca blanca para MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/es/revision-microsoft-365-marca-blanca/)
- [Técnico de marca blanca para MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/es/socios-msp/)

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com)

## Preguntas frecuentes

### ¿Qué es un informe de superficie de ataque de marca blanca para un cliente de un MSP?

Un informe mensual de lo que un cliente expone en internet, como subdominios, TLS, DNS y protecciones del correo, entregado con el logo de su MSP para que lo envíe como propio.

### ¿El informe de superficie de US$40 se cobra por cliente o por dominio?

Por cliente y por mes. Es una suscripción mensual que se paga con Creem.

### ¿Puedo revender el informe mensual de superficie a un precio mayor con mi marca?

Sí. US$40 es precio mayorista; usted decide cuánto cobra a su cliente y el informe lleva su logo.

### ¿Qué significa 'pasivo' en un informe pasivo de superficie de ataque?

Que solo leo información que ya es pública, como los registros de Certificate Transparency, el DNS y las cabeceras que envía una web. No se envía nada a los sistemas del cliente para sondearlos.

### ¿Por qué los registros de Certificate Transparency revelan los subdominios de un cliente?

Cada TLS público queda anotado en registros abiertos y cada uno lista los nombres que cubre. Ahí suelen aparecer subdominios olvidados, como un sitio de pruebas.

### ¿El informe de superficie avisa antes de que caduque el TLS de la web de un cliente?

Las fechas de caducidad salen de los registros públicos de TLS, así que una caducidad próxima aparece como hallazgo. En el informe de demostración, un TLS que caduca en 9 días figura con gravedad alta.

### ¿Cómo funciona la comparación mes a mes del informe de superficie?

Los hallazgos de cada mes se comparan con los del mes anterior. El informe muestra cuáles son nuevos y cuáles se resolvieron, así su cliente ve el avance.

### ¿Qué protecciones del navegador revisa el informe de superficie en la web de un cliente?

Las cabeceras de seguridad que envía el sitio, como HSTS, que indica a los navegadores usar solo HTTPS. El informe de demostración marca un subdominio nuevo sin HSTS.

### ¿El informe de superficie revisa SPF, DKIM y DMARC cada mes?

Sí, las protecciones del correo forman parte de la revisión pasiva y se leen del DNS público. Llevar un dominio a DMARC p=reject es otro producto.

### ¿Por qué el informe compara los hallazgos con el catálogo KEV de CISA?

KEV lista vulnerabilidades que se sabe que se están explotando, así que una coincidencia es una buena razón para actuar primero. Ayuda a su cliente a priorizar en vez de leer una lista larga.

### ¿Qué es un registro DNS colgante y por qué lo marca el informe?

Un registro DNS que sigue apuntando a un servicio que ya no existe. Alguien podría reclamar ese servicio y publicar contenido en el subdominio del cliente. El informe de demostración muestra uno eliminado.

### ¿Quién tiene que autorizar el informe mensual de superficie de un cliente?

El cliente final, por escrito. Su MSP guarda esa autorización y no se revisa ningún dominio sin ella.

### ¿Por qué pedir autorización escrita si la revisión es solo pasiva?

Porque el informe trata de una empresa concreta y de sus sistemas. La autorización escrita deja claro que la revisión la pidió el dueño.

### ¿Puedo ver una muestra del informe mensual de marca blanca?

Sí. La página enlaza un PDF hecho para un MSP ficticio, Caribe IT Partners (demo), y un cliente inventado. También trae datos de DMARC y Microsoft 365 de los otros servicios.

### ¿Por qué la muestra del informe mensual trae datos de DMARC y Microsoft 365?

La muestra es de un cliente que también tiene trabajo de DMARC y Microsoft 365. Esas secciones salen de los otros servicios; el producto de US$40 es el informe pasivo de superficie.

### ¿Cómo se presenta cada hallazgo en el informe de superficie?

Con su gravedad, el hallazgo en palabras sencillas y el siguiente paso. Los resueltos se muestran ese mes para que el cliente vea lo que se cerró.

### ¿Quién envía el informe mensual de superficie a mi cliente?

Su MSP. Yo se lo entrego con su logo y usted se lo envía a su cliente. No contacto a sus clientes salvo que usted me lo pida.

### ¿El informe mensual de superficie se puede entregar en inglés?

Sí. Los informes se escriben en español o en inglés, según su cliente.

### ¿Mi cliente verá su nombre o su empresa en el informe de superficie?

No. Sale solo con el nombre, el logo y el contacto de su MSP.

### ¿Un informe pasivo de superficie es lo mismo que un escaneo de vulnerabilidades?

No. Un escáner de vulnerabilidades envía tráfico a los sistemas del cliente para probarlos. Este informe solo lee información pública, así que encuentra menos pero no necesita acceso ni toca nada.

### ¿Qué no puede ver un informe pasivo que sí vería una evaluación interna?

Todo lo que no es público: servidores internos, parches detrás del firewall, cuentas de usuario y configuración de equipos. El informe explica su método para que nadie lo confunda con una evaluación completa.

### ¿Necesita algún acceso a los sistemas de mi cliente para el informe de superficie?

No. Usa solo información pública, así que no hace falta cuenta, VPN ni agente. Lo que sí hace falta es la autorización escrita del cliente.

### ¿Con qué herramienta se hace el informe de superficie de marca blanca?

Con el método de P11, un proyecto público de vigilancia externa pasiva enlazado en la página. La salida se rehace con el logo de su MSP.

### ¿Qué hace mi MSP cuando el informe trae un hallazgo de gravedad alta?

Lo arregla su equipo o su cliente, o me lo pasa como horas. El informe da el siguiente paso y la comparación del mes siguiente muestra si se resolvió.

### ¿Que aparezca un subdominio nuevo en el informe puede ser un problema?

Puede serlo: un sitio de pruebas puede estar público por error y sin protecciones. El informe lo marca para que usted confirme con su cliente si debe ser público.

### ¿Cómo cancelo el informe mensual de superficie de un cliente?

Por Creem, que gestiona la suscripción. Los términos del sitio dicen que los planes mensuales se cancelan con 30 días de aviso y que no se devuelven los meses ya empezados.

### ¿Puedo añadir el informe de superficie solo para algunos clientes de mi MSP?

Sí. Es por cliente, así que suscribe solo a los clientes que quiera.

### ¿Cómo ayuda el informe de superficie a un MSP a justificar su cuota mensual?

Da a su cliente un registro escrito y regular de lo que está expuesto y de lo que se arregló, con su marca. Cómo lo use en sus precios lo decide su MSP.

### ¿El informe de superficie incluye escaneos de puertos de las IP de mi cliente?

Ni escaneos de puertos ni pruebas activas. Nunca se hacen sin autorización escrita y no forman parte de este producto.

### ¿Qué pasa si el informe de superficie revela un incidente en curso?

Aviso a su MSP por su canal urgente en menos de una hora dentro de mi horario, no toco las evidencias y sigo su plan de incidentes.

### ¿Un informe de superficie limpio significa que mi cliente está a salvo de ataques?

No. Documenta lo que era visible en público en un momento dado. No es una promesa de seguridad ni de cumplimiento.

### ¿El informe de superficie puede ir a la aseguradora cibernética de mi cliente?

Su MSP puede compartirlo si le sirve. Responder el cuestionario de la aseguradora con evidencias es otro producto, el paquete de evidencias para seguro.

### ¿Qué información necesita para preparar el informe de superficie de un cliente nuevo?

Los dominios del cliente, la autorización escrita que guarda su MSP y su logo, sus colores y su contacto para el informe.

### ¿Qué datos de marca necesita para poner el logo de mi MSP en el informe?

Un logo en SVG, su color de marca y sus datos de contacto. Si su color es demasiado claro para texto, se oscurece para que el informe se lea bien.

### ¿Cómo guarda el historial mensual de cada cliente?

En una carpeta del cliente cifrada y fuera de cualquier repositorio. Los datos se borran 30 días después de cerrar la tarea.

### ¿Por qué debería importarle a una empresa pequeña su superficie de ataque externa?

Los atacantes empiezan por lo público: subdominios olvidados, TLS caducados, correo mal configurado. Ver esa lista cada mes ayuda a una empresa pequeña a cerrar puertas fáciles.

### ¿Qué diferencia hay entre un informe de superficie de ataque y un proyecto DMARC?

El informe de superficie vigila cada mes lo que es público. El proyecto DMARC es una migración única de un dominio a p=reject. Son productos distintos con precios distintos.

### ¿Sirve el informe de superficie de marca blanca para clientes sin sitio web?

Sigue revisando el DNS y las protecciones del correo de su dominio, que importan a toda empresa que envía correo. Con menos servicios públicos, el informe es más corto.

### ¿Mi cliente tiene que instalar algo para el informe de superficie?

No. No hay agente ni programa que instalar, porque el informe solo lee información pública de los dominios del cliente.

### ¿Mi MSP tiene que revisar el informe de superficie antes de que lo vea el cliente?

Sí, le llega a usted primero. Usted decide qué envía y cuándo, porque la relación con el cliente sigue siendo de su MSP.

### ¿Qué debemos firmar antes de que empiece los informes mensuales de nuestros clientes?

El NDA mutuo y el acuerdo de subcontratación de marca blanca, y su MSP guarda la autorización escrita de cada cliente final.

### ¿Puedo combinar el informe de superficie con horas para arreglar lo que encuentra?

Sí. Los arreglos pueden ir por horas, en un bloque de 20 horas o en un retainer; la calculadora de la página principal muestra cuál le conviene según su volumen.

### ¿Qué significa que la web de un cliente no tenga la cabecera HSTS?

Sin HSTS, el navegador puede intentar primero HTTP sin cifrar, lo que deja margen a ataques de degradación en redes poco seguras. Añadirla indica al navegador que use solo HTTPS en ese sitio.

### ¿US$40 al mes alcanzan para una evaluación de seguridad completa de un cliente?

No, y no pretende serlo. Es una vista mensual y pasiva de lo público. El trabajo más profundo, como una revisión de Microsoft 365, es otro producto.

### ¿El informe de superficie puede cubrir varios dominios del mismo cliente?

Se cobra por cliente. Si un cliente tiene muchos dominios, dígalo antes de suscribirlo para que el alcance quede claro.

### ¿Puedo probar el informe de superficie con un cliente antes de añadir más?

Sí. Como es por cliente y mensual, puede empezar con uno y añadir otros después.

### ¿El informe de superficie guarda capturas o copias de la web de mi cliente?

El informe no incluye copias del sitio. Anota hallazgos de fuentes públicas como los registros de Certificate Transparency, el DNS y las cabeceras HTTP.

### ¿Cómo cuenta las horas dedicadas a los informes mensuales de superficie?

El informe tiene un precio fijo por cliente y mes. Como todo el trabajo para su MSP, cada sesión se anota igualmente contra un ticket en su PSA.

### ¿Por qué un MSP subcontrataría los informes externos mensuales en vez de hacerlos él mismo?

Porque son un trabajo recurrente y detallado que pocas veces cabe en una semana llena. Subcontratarlos a precio fijo por cliente los mantiene al día mientras su equipo atiende tickets.

### ¿Puedo dar de baja el informe de superficie de un cliente que deja mi MSP?

Sí. Cancele la suscripción de ese cliente en Creem; según los términos del sitio, los planes mensuales terminan con 30 días de aviso. Los datos del cliente se borran 30 días después de cerrar la tarea.
