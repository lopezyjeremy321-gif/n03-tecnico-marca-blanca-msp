---
title: "DMARC de marca blanca para MSP | Jeiperd"
description: "Migración DMARC por etapas a p=reject con su marca: inventario de remitentes, SPF y DKIM, informe de cierre. US$250 por dominio. Agende 15 minutos."
url: "https://n03-tecnico-marca-blanca-msp.vercel.app/es/dmarc-marca-blanca/"
lang: "es"
updated: "2026-12-04"
---

## Qué incluye

- Publicar p=none con informes agregados (rua) hacia el buzón de informes de su MSP, o hacia el mío si usted lo autoriza.
- De dos a tres semanas de informes para listar cada servicio que envía correo con el dominio.
- SPF corregido para no pasar de 10 consultas DNS y DKIM configurado por remitente.
- Política por etapas: quarantine pct=25, luego quarantine y luego reject. Cada paso espera a que al menos el 98 % del correo legítimo pase DMARC.
- Informe de cierre con su logo: etapas con fechas, remitentes autorizados y notas de mantenimiento.

## Cómo se hace la migración

- Usted confirma por escrito que gestiona el dominio y qué puedo hacer.
- Le aviso antes de cada cambio DNS. El cambio lo hace quien tenga el acceso al DNS según nuestro acuerdo.
- Cada hora queda registrada contra un ticket en su PSA.
- Usted envía el informe de cierre a su cliente. Mi nombre no aparece.

## Muestra del entregable

Cierre DMARC hecho para un MSP ficticio, «Caribe IT Partners (demo)», y un cliente inventado:

[Cierre de migración DMARC (PDF)](https://n03-tecnico-marca-blanca-msp.vercel.app/muestras/cierre-dmarc-es.pdf)

Caso público con el método: [P2](https://pp02-dmarc-lab.vercel.app/es/)

## Precio y cómo contratar

US$250 por dominio, pago único, hasta 8 remitentes. Precio mayorista: usted pone el precio a su cliente.

- Primero NDA mutuo y acuerdo de subcontratación. La relación con el cliente, el contrato y el seguro siguen siendo suyos.
- Me da una cuenta nominal con MFA en sus herramientas. Las credenciales, solo por su gestor de contraseñas; nunca por chat ni correo.
- Registro cada hora contra un ticket. Recibe la hoja de horas con la factura.
- Los entregables van en español o inglés, con su logo, colores y datos de contacto. Mi nombre no aparece.

Trabajo de lunes a viernes, de 08:00 a 18:00 en Santo Domingo (UTC-4). Sin 24/7.

¿Primer proyecto conmigo? Hay un piloto de 10 horas por US$400, y en la página principal puede calcular un mes completo: [Calcule un mes](https://n03-tecnico-marca-blanca-msp.vercel.app/es/socios-msp/#calculadora)

### Lo que no incluye

- Hablar con su cliente salvo que usted me lo pida
- Escaneos activos o pruebas sin autorización escrita
- Prometer cumplimiento de ninguna ley o norma

## Otros servicios de marca blanca

- [Revisión de seguridad de Microsoft 365 de marca blanca para MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/es/revision-microsoft-365-marca-blanca/)
- [Informe mensual de superficie de ataque de marca blanca para MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/es/informe-superficie-ataque-marca-blanca/)
- [Técnico de marca blanca para MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/es/socios-msp/)

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com)

## Preguntas frecuentes

### ¿Qué recibo exactamente al contratar un proyecto DMARC de marca blanca para un dominio de un cliente?

Un inventario de remitentes hecho con los informes agregados, arreglos de SPF y DKIM por remitente, el paso por etapas de p=none a p=reject y un informe de cierre con el logo de su MSP. Cuesta US$250 por dominio, hasta 8 remitentes.

### ¿El precio de US$250 del DMARC de marca blanca es por dominio o por cliente?

Por dominio. Un cliente con varios dominios que envían correo necesita un proyecto por cada dominio.

### ¿Mi MSP puede revender la migración DMARC a sus clientes al precio que quiera?

Sí. US$250 es precio mayorista: usted cobra a su cliente lo que decida, con su marca, y su cliente nunca ve mi precio ni mi nombre.

### ¿Cómo pago un proyecto DMARC de marca blanca y quién emite la factura?

Se paga con el enlace de Creem de la página. Creem es el comercio registrado, así que se ocupa de los impuestos y de la factura de la compra.

### ¿Hay que firmar algo antes de que trabaje en el DMARC de un dominio de un cliente?

Sí. Primero el NDA mutuo y el acuerdo de subcontratación de marca blanca, y su MSP confirma por escrito que gestiona el dominio y qué puedo hacer.

### ¿Qué cuenta como remitente en el límite de 'hasta 8 remitentes' del precio DMARC?

Cada servicio que envía correo con el dominio en la dirección del remitente: el proveedor de buzones, una herramienta de boletines, un CRM o sistema de facturación, un formulario web, etc.

### ¿Qué servicios de envío suelen aparecer al hacer el inventario del dominio de una empresa pequeña?

Suele salir el proveedor de buzones más algunas plataformas que el cliente había olvidado. El cierre de demostración lista Microsoft 365, Mailchimp, un CRM de facturación y un formulario web, de un cliente ficticio.

### ¿Por qué empezar un proyecto DMARC en p=none en vez de ir directo a p=reject?

p=none no cambia la entrega; solo pide a los receptores que envíen informes. Así veo todos los servicios que envían con el dominio antes de que una política pueda bloquear correo.

### ¿Qué es la etiqueta rua de un registro DMARC y a qué buzón deben llegar los informes?

rua indica a dónde enviar los informes agregados diarios. En este proyecto van al buzón de informes de su MSP, o al mío solo si usted lo autoriza.

### ¿Hace falta otro registro DNS si los informes DMARC van a un dominio distinto del cliente?

En general sí. Si la dirección rua está en otro dominio, ese dominio receptor debe publicar un registro TXT que lo autorice; si no, muchos receptores no envían allí los informes.

### ¿Qué significa pct=25 en una política DMARC de quarantine?

Pide a los receptores aplicar quarantine a más o menos una cuarta parte de los mensajes que fallan DMARC. Es un primer paso suave antes de quarantine completo y luego reject.

### ¿Cómo decide cuándo un dominio está listo para la siguiente etapa de DMARC?

Los informes tienen que mostrar que al menos el 98 % del correo legítimo pasa DMARC. Mientras no llegue, el dominio se queda en su etapa y sigo arreglando remitentes.

### ¿Qué es la alineación en DMARC y por qué SPF puede pasar mientras DMARC falla?

DMARC exige que SPF o DKIM pasen para el mismo dominio que aparece en el remitente. Una plataforma puede pasar SPF con su propio dominio de rebote y fallar DMARC porque ese dominio no es el del cliente.

### ¿Por qué DKIM es más fiable que SPF cuando un correo se reenvía?

Al reenviar, el mensaje sale de otro servidor y SPF suele fallar. La firma DKIM viaja con el mensaje y normalmente sobrevive si el contenido no cambia.

### ¿Qué le pasa a SPF cuando un dominio tiene demasiados include?

SPF permite como máximo 10 consultas DNS. Si se pasa, los receptores dan un error permanente y SPF deja de ayudar a DMARC, por eso el proyecto deja el registro dentro de 10 consultas.

### ¿Cómo reduce las consultas de SPF sin quitar un remitente legítimo?

Lo habitual es quitar los include de servicios que ya no envían y apoyarse en DKIM alineado en las plataformas que lo permiten. La decisión depende de lo que muestre el inventario.

### ¿Quién publica los registros DNS durante un proyecto DMARC de marca blanca?

Quien tenga el acceso al DNS según nuestro acuerdo: su equipo o yo. En los dos casos le aviso de cada cambio antes de hacerlo.

### ¿Y si el DNS del cliente lo gestiona alguien fuera de mi MSP?

El registro lo tiene que publicar quien tenga ese acceso. Yo preparo cada cambio y le aviso antes; su MSP decide cómo coordinarse con ese tercero.

### ¿Qué pasa si aparece un servicio de envío nuevo a mitad de la migración?

Entra en el inventario y se le configura SPF o DKIM antes de que el dominio avance. La etapa espera hasta que el correo legítimo vuelva a pasar.

### ¿Qué trae el informe de cierre DMARC que entrega a mi MSP?

Las etapas con sus fechas, cada remitente autorizado y cómo se autentica (SPF, DKIM o ambos) y notas de mantenimiento, todo con su logo, sus colores y sus datos de contacto.

### ¿Puedo ver una muestra del informe de cierre DMARC antes de contratar?

Sí. La página enlaza un PDF hecho para un MSP ficticio, Caribe IT Partners (demo), y un cliente inventado, en inglés y en español.

### ¿Mi cliente verá su nombre en algún entregable de DMARC?

No. Los informes llevan el logo, los colores y el contacto de su MSP, y mi nombre no aparece.

### ¿El cierre de DMARC puede ir en inglés para un cliente de Estados Unidos?

Sí. Los entregables se escriben en español o en inglés, según lo que necesite su cliente.

### ¿Qué información tiene que darme mi MSP para empezar un proyecto DMARC?

El dominio, quién aloja su DNS, el tenant de Microsoft 365 o Workspace si lo hay, los servicios que sabe que envían correo y su contacto para aprobar cambios.

### ¿Va a contactar al personal de mi cliente para saber qué herramientas envían correo?

No sin su permiso. Las preguntas sobre remitentes desconocidos van a su equipo y usted decide si se las hace al cliente.

### ¿Cómo queda registrado en nuestro PSA el trabajo de un proyecto DMARC a precio fijo?

Cada sesión de trabajo se anota contra un ticket en su PSA, así ve lo hecho aunque el precio por dominio sea fijo.

### ¿Cuánto tiempo se queda un dominio en p=none recogiendo informes DMARC?

De dos a tres semanas de informes antes del primer paso de aplicación, para que aparezcan los remitentes mensuales u ocasionales.

### ¿Qué mantenimiento necesita un dominio después de llegar a DMARC p=reject?

Todo servicio nuevo que envíe correo con el dominio debe configurarse con SPF o DKIM antes de empezar a enviar, y conviene seguir revisando los informes DMARC. El cierre lo deja por escrito.

### ¿DMARC p=reject detiene todos los correos de phishing que usan el nombre de mi cliente?

No. Protege el dominio exacto. Los dominios parecidos y los correos que solo falsean el nombre visible no se bloquean con el DMARC del cliente.

### ¿La política DMARC del dominio principal cubre también sus subdominios?

Por defecto, los subdominios sin registro DMARC propio siguen la política principal, y la etiqueta sp puede fijarles otra. El inventario muestra si algún subdominio envía correo.

### ¿Los dominios aparcados del cliente que nunca envían correo deberían tener DMARC?

Es práctica habitual: un dominio que nunca envía puede publicar p=reject con un SPF que no autoriza a nadie, para que no se use en suplantaciones.

### ¿Qué diferencia hay entre los informes DMARC agregados y los forenses?

Los agregados (rua) son resúmenes diarios de quién envió con el dominio y si pasó. Los forenses (ruf) son copias por mensaje que muchos proveedores no envían. El proyecto trabaja con los agregados.

### ¿Un proyecto DMARC de marca blanca necesita acceso al tenant de Microsoft 365 del cliente?

Solo si Microsoft 365 envía correo del dominio y hay que activar DKIM allí. El acceso es una cuenta nominal con MFA, compartida por su gestor de contraseñas.

### ¿BIMI forma parte del proyecto DMARC de marca blanca?

No, no está en el alcance. BIMI muestra el logo de la marca en algunos buzones y antes necesita el dominio con una política DMARC que se aplique, así que este proyecto es un paso previo.

### ¿Cómo es por dentro un registro DMARC?

Es un registro TXT en _dmarc.sudominio que empieza con v=DMARC1 y fija la política (p=none, quarantine o reject), a dónde van los informes (rua) y etiquetas opcionales como pct y sp.

### ¿Cómo puede mi MSP explicarle a un cliente por qué su dominio necesita p=reject?

Sin una política que se aplique, cualquiera puede enviar correo mostrando el dominio del cliente como remitente. p=reject pide a los servidores que reciben que rechacen los mensajes que fallan la comprobación.

### ¿Cuál es el primer paso de un proyecto DMARC después de firmar el NDA?

Publicar p=none con la dirección rua apuntando al buzón de informes de su MSP, para que empiecen a llegar los informes mientras armo el inventario con su equipo.

### ¿Cambiar el DMARC afecta al correo que recibe mi cliente?

No. El DMARC del cliente indica a otros servidores qué hacer con el correo que dice venir de él. El correo entrante lo maneja el filtrado del propio cliente.

### ¿Y si una plataforma legítima no puede firmar DKIM con el dominio del cliente?

Entonces tiene que pasar SPF alineado. Si no puede ninguno de los dos, lo marco en el inventario antes de aplicar la política para que su MSP decida qué hacer con ese remitente.

### ¿Qué hace si los informes DMARC muestran que alguien suplanta el dominio en ese momento?

Paro y aviso a su MSP por su canal urgente en menos de una hora dentro de mi horario, no toco las evidencias y sigo su plan de incidentes.

### ¿Cómo guarda los datos DMARC de mi cliente y cuándo se borran?

En una carpeta del cliente cifrada y fuera de cualquier repositorio, y se borran 30 días después de cerrar la tarea.

### ¿Puede enviar el cierre de DMARC directamente a mi cliente?

No. El informe va a su MSP y usted se lo envía a su cliente. No hablo con sus clientes salvo que usted me lo pida.

### ¿Una migración DMARC puede ser el primer proyecto del piloto de 10 horas?

Sí. El piloto (US$400) está pensado para un primer proyecto real, y una migración DMARC es uno de los servicios que puede cubrir. El NDA se firma antes de cualquier acceso.

### ¿En qué zona horaria trabaja para coordinar los cambios DNS?

Santo Domingo, UTC-4 todo el año, de lunes a viernes de 08:00 a 18:00. Los cambios se planifican dentro de ese horario con su equipo.

### ¿Qué diferencia hay entre tener DMARC en p=none y no tener registro DMARC?

Con p=none recibe informes de quién envía con el dominio. Sin registro no hay política ni informes, así que no ve suplantaciones ni remitentes mal configurados.

### ¿Se tocan los registros MX durante una migración DMARC?

No. DMARC, SPF y DKIM van en registros TXT o CNAME. Los MX, que dirigen el correo entrante, no forman parte del proyecto.

### ¿El proyecto DMARC de marca blanca incluye escaneos activos de la red del cliente?

No. El trabajo usa registros DNS e informes DMARC. Nunca se hacen escaneos ni pruebas activas sin autorización escrita.

### ¿Llegar a p=reject significa que el correo de mi cliente cumple una ley?

No. p=reject es un control técnico del dominio. No prometo el cumplimiento de ninguna ley o norma, y esto no es asesoría legal.

### ¿Dónde puedo ver un caso público del método DMARC que usa?

La página enlaza P2, un laboratorio DMARC público que muestra el método de inventario de remitentes y políticas por etapas.

### ¿Puedo contratar DMARC junto con una revisión de Microsoft 365 para el mismo cliente?

Sí. Son productos separados: US$250 por dominio el DMARC y US$200 por tenant la revisión de Microsoft 365, cada uno con su página y su pago.
