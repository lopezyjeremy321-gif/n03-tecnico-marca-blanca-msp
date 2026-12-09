# Prospección de MSPs (BORRADORES: nada se envía sin la aprobación de Jeremy)

## A quién
- MSPs pequeños, **5–30 técnicos**, en la costa Este de EE. UU. (mismo horario que RD la mayor parte del año) y en España.
- Señales públicas útiles (solo lo que ve cualquier visitante de su web): ofrecen «security», «compliance» o «email security» pero no DMARC ni informes externos; publican vacantes de técnico N1/N2; tienen clientes de salud, legal o inmobiliario (los que más piden evidencias para el seguro).
- **Nunca** escanear dominios de prospectos ni de sus clientes para «enseñarles fallos». La muestra que se envía es la de «Caribe IT Partners (demo)» o, si el MSP lo pide, un informe pasivo de **sus propios** dominios con su autorización escrita.
- Meta del prompt: 3 MSPs socios. Ningún MSP debe pasar del 50 % de los ingresos.

## EE. UU. · correo (CAN-SPAM: asunto honesto, dirección postal, baja con «no»)
**Asunto:** White-label DMARC and M365 reviews for {{msp}}'s clients
> Hi {{nombre}}, I'm a technician in the Dominican Republic (same hours as New York most of the year). Small MSPs use me as a white-label technical arm for the projects that never fit in the week: DMARC to p=reject, Microsoft 365 reviews, monthly external attack-surface reports and cyber-insurance evidence — delivered with your logo, logged against your tickets.
> Sample deliverables with a fictitious MSP's brand: {{url}}/msp-partners/ · Wholesale prices on the page, and a 10-hour pilot for US$400.
> If it's not a fit, reply "no" and I won't write again. — Jeremy López · Jeiperd Solutions · Calle María Teresa Mirabal, Santo Domingo Este 11802, República Dominicana · Santo Domingo, DR

## EE. UU. · LinkedIn (nota de conexión, ≤300 caracteres)
> Hi {{nombre}} — I work as a white-label technician for small MSPs (DMARC, M365 reviews, external reports, insurance evidence), US Eastern hours. Happy to connect; samples at {{url}}/msp-partners/

## España · correo (interés legítimo, LSSI: identificación clara y baja sencilla)
**Asunto:** Técnico de marca blanca para los proyectos que no caben en la semana de {{msp}}
> Hola, {{nombre}}: soy técnico en República Dominicana y trabajo para MSPs pequeños como su brazo técnico con su marca: migraciones DMARC a p=reject, revisiones de Microsoft 365, informes mensuales de superficie externa y evidencias para el seguro cibernético. Cubro de 13:00 a 23:00 hora de Madrid en invierno, así que sus tardes y noches tienen técnico.
> Muestras con la marca de un MSP ficticio y precios: {{url}}/es/socios-msp/ · Piloto de 10 horas por US$400.
> Si no le interesa, responda «no» y no vuelvo a escribirle. — Jeremy López · Jeiperd Solutions · Calle María Teresa Mirabal, Santo Domingo Este 11802, República Dominicana

## Comunidades de MSPs
- Leer y **cumplir las reglas** de cada comunidad (muchas prohíben la autopromoción fuera de hilos concretos). Primero aportar respuestas técnicas útiles (DMARC, M365) durante 2–3 semanas sin enlazar nada.
- Solo en hilos de «hiring / subcontractors / white-label» permitidos:
> Solo technician in the Dominican Republic (UTC-4) doing white-label work for MSPs: DMARC to reject, M365 read-only reviews, external surface reports, insurance evidence. Wholesale prices and samples: {{url}}/msp-partners/

## Seguimiento
- Un solo recordatorio a los 7 días si no hubo respuesta; después, nada.
- Registrar todo en `CRM.csv` (fecha, canal, estado, próximo paso).

KPI (regla de corte a 60 días): 5 conversaciones con MSPs y 1 bloque de horas pagado; si no, revisar oferta o archivar.
