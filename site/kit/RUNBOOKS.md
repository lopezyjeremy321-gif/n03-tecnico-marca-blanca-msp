# Runbooks · N3 marca blanca para MSPs

Procedimientos estándar. Cada uno termina con una nota en el ticket del PSA del MSP y las horas registradas.

## 1. Alta de un MSP socio
1. Llamada de 15 min: clientes, stack (PSA/RMM), primer proyecto, horario que necesita.
2. Firmar NDA mutuo y acuerdo de subcontratación (**los firma Jeremy, nunca un agente**).
3. El MSP crea: cuenta nominal con MFA en su PSA, acceso a su gestor de contraseñas (bóveda propia del técnico), plantilla de marca (logo SVG, color, contacto) → `clientes/<msp>/msp.json` (fuera de git).
4. Generar una muestra con su marca: `python -m marca_blanca.generar --msp clientes/<msp>/msp.json` y enviársela para validar.
5. Primer bloque o piloto (10 h). Fijar cómo se escalan los tickets y quién habla con el cliente final.

## 2. Alta de un cliente final (dentro de un MSP)
1. El MSP confirma por escrito que gestiona ese dominio o tenant y qué está autorizado (pasivo, solo lectura, cambios).
2. Inventario: dominios, proveedor DNS, tenant M365/Workspace, servicios que envían correo, contactos del MSP para cambios.
3. Crear la carpeta `clientes/<msp>/<cliente>/` (cifrada, fuera de git) con fecha de alta. Borrado a los 30 días de cerrar cada tarea.

## 3. Revisión de Microsoft 365 (solo lectura)
1. Cuenta nominal con rol de lector global (Global Reader) y lector de seguridad, con MFA. Nada de administrador global.
2. Revisar: MFA por usuario y acceso condicional; administradores globales (≤2, cuentas separadas); autenticación heredada; reglas de reenvío externo y transporte; registro de auditoría unificado; uso compartido externo y enlaces «cualquiera»; directivas antiphishing, Safe Links y Safe Attachments; copias de seguridad probadas.
3. Con PP4 (`pp04-evidencias-seguro-cibernetico`) se pueden exportar las evidencias en solo lectura (conectores con GET).
4. Entregable: `revision-m365` con la marca del MSP; prioridades numeradas. Los cambios los aprueba el MSP en otra orden de trabajo.

## 4. Migración DMARC a p=reject
1. Publicar `p=none` con `rua` hacia el buzón de informes del MSP (o el del técnico si el MSP lo autoriza).
2. 2–3 semanas de informes: inventario de remitentes (PP2 `pp02-dmarc-lab` / N1 `n01-dmarc-llave-en-mano`).
3. Arreglar SPF (≤10 consultas DNS) y DKIM por remitente. Avisar al MSP de cada cambio DNS **antes** de hacerlo; el cambio lo hace quien tenga el acceso según el acuerdo.
4. Etapas: `quarantine pct=25` → `quarantine` → `reject`, con ≥98 % de correo legítimo pasando en cada paso.
5. Entregable: `cierre-dmarc` con etapas, remitentes y mantenimiento.

## 5. Informe mensual del cliente
1. Superficie de ataque **pasiva** con PP11 (`pp11-vigia-externo`), solo con la autorización escrita del cliente final que el MSP guarda.
2. DMARC del mes, estado de MFA y reenvíos de M365, tickets y horas.
3. `informe-mensual` con la marca del MSP. El MSP lo envía a su cliente.

## 6. Manejo de credenciales
- Solo por el gestor de contraseñas del MSP; jamás por correo, chat, SMS o captura de pantalla.
- Cuentas nominales (nunca compartidas) con MFA; mínimo privilegio; acceso temporal cuando el sistema lo permita.
- Si alguien envía una contraseña por chat: no usarla, pedir que se rote y anotarlo en el ticket.
- Al terminar: pedir al MSP que retire los accesos y anotarlo.

## 7. Registro de horas
- Plantilla `REGISTRO-HORAS.csv`: fecha, MSP, ticket, cliente, trabajo, minutos (tramos de 15), facturable.
- Se envía con cada factura y se genera la `hoja-horas` con la marca del MSP si la pide para su cliente.

## 8. Incidente de seguridad durante un trabajo
1. Parar lo que se esté haciendo y avisar al MSP por su canal urgente en ≤1 h (en horario).
2. No borrar ni tocar evidencias; anotar hora, qué se vio y qué se hizo.
3. Seguir el plan de incidentes del MSP; el técnico no habla con el cliente final ni con terceros salvo indicación del MSP.
