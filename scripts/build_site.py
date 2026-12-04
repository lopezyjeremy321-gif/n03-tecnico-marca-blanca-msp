"""Genera site/: página para MSPs EN (/msp-partners/, también en /) y ES (/es/socios-msp/, también en /es/), con la franja de
cobertura horaria, la calculadora de paquetes, el kit de socio (/kit/), las muestras de marca blanca (/muestras/), el alta
(/alta/, /es/alta/) y resúmenes PDF. Uso: python scripts/build_site.py (antes: python -m marca_blanca.generar)"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from marca_blanca.precios import PRECIOS  # noqa: E402

SITE = ROOT / "site"
URL = "https://n03-tecnico-marca-blanca-msp.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n03-tecnico-marca-blanca-msp"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
UPWORK = "https://www.upwork.com/freelancers/~01bc45488b89bdf9de"
CONTRA = "https://contra.com/jeremy_lopez_fjmg9qks"
CASOS = {"P2": "https://pp02-dmarc-lab.vercel.app", "P4": "https://pp04-evidencias-seguro-cibernetico.vercel.app", "P11": "https://pp11-vigia-externo.vercel.app"}
E = html.escape

# Cobertura: lunes a viernes 08:00–18:00 en Santo Domingo (UTC-4 todo el año, RD no cambia de hora).
# En horario de invierno: Nueva York UTC-5 (07–17) y Madrid UTC+1 (13–23). En verano ambos adelantan 1 hora.
INICIO_UTC, FIN_UTC = 12, 22
ZONAS = [("Santo Domingo", -4), ("New York", -5), ("Madrid", 1)]

T = {
    "en": {"path": "/msp-partners/", "other": "/es/socios-msp/", "ol": "Español", "title": "White-label IT and security technician for MSPs",
           "desc": "A remote white-label technician for small MSPs in the US and Spain: DMARC migrations, Microsoft 365 reviews, monthly attack-surface reports, cyber-insurance evidence and after-hours N1/N2 tickets, under your brand.",
           "skip": "Skip to content", "tag": "Jeremy López · Jeiperd Solutions", "reg": "Your brand, your PSA, your clients",
           "h1": "White-label IT and security technician for MSPs",
           "hero": "I'm Jeremy, a technician in the Dominican Republic (UTC-4, the same hours as New York for most of the year). Small MSPs use me as their technical arm for the projects that never fit in the week: DMARC, Microsoft 365 reviews, monthly external reports and insurance evidence. Everything goes out with your logo, and your clients never hear from me.",
           "cta": "Estimate a package", "cta2": "Book 15 minutes",
           "franja_h": "Coverage, Monday to Friday", "franja_nota": "Winter time shown. The Dominican Republic does not change the clock; in summer New York and Madrid move one hour, so coverage becomes 08:00–18:00 in New York and 14:00–24:00 in Madrid.",
           "franja_txt": "Monday to Friday, 08:00 to 18:00 in Santo Domingo; that is 07:00 to 17:00 in New York and 13:00 to 23:00 in Madrid in winter.",
           "que_h": "What I do under your brand", "que": [
               ("DMARC to p=reject, per domain", "Sender inventory, SPF/DKIM fixes and a staged move from p=none to p=reject without losing mail. Case:", "P2"),
               ("Microsoft 365 review, per tenant", "Read-only: MFA gaps, admins, external forwarding, legacy auth, sharing. Report and fix plan in your format.", None),
               ("Monthly attack-surface report, per client", "Passive only (public certificates, DNS, mail and browser protections, CISA KEV), with a month-to-month diff. Case:", "P11"),
               ("Cyber-insurance evidence pack, per tenant", "Answers to the insurer's questionnaire backed by evidence, a restore test and an incident plan. Case:", "P4"),
               ("N1/N2 tickets during my hours", "In your PSA, with your templates and your escalation rules.", None)],
           "como_h": "How we work", "como": ["Mutual NDA and subcontractor agreement first. Your client relationship, your contract and your insurance stay with you.",
                                            "You give me a named account with MFA in your tools. Credentials only through your password manager, never by chat or email.",
                                            "I log every hour against a ticket. You get the timesheet with the invoice.",
                                            "Deliverables are written in English or Spanish, with your logo, colors and contact details. My name does not appear."],
           "stack_h": "Tools", "stack": "Daily: Microsoft 365 and Exchange Online, Linux and Windows servers, Docker, AWS, networking, DNS and mail security, Python automation. PSA/RMM (ConnectWise, Datto, NinjaOne, Kaseya, HaloPSA): I have not run them in production yet; I'll learn yours during the first block, on my own time.",
           "sla_h": "Realistic service levels for one person", "sla": [("First response, normal tickets", "within 4 working hours"), ("Urgent ticket during my hours", "within 1 hour"), ("Outside my hours", "only by prior agreement; no 24/7"), ("Vacations and absences", "announced 2 weeks ahead, with a backup plan agreed with you")],
           "calc_h": "Estimate a month", "calc_p": "Wholesale prices: you resell under your brand at your own price. The estimate tells you whether hourly, a 20-hour block or a retainer suits you.",
           "c_dmarc": "Domains to move to DMARC p=reject", "c_m365": "Microsoft 365 tenants to review", "c_sup": "Clients with a monthly surface report", "c_seg": "Insurance evidence packs", "c_horas": "Ticket hours per month",
           "c_btn": "Calculate", "c_unico": "One-time projects", "c_mes": "Per month", "c_rec": "Suggested format",
           "c_ad": "Hourly (US$40/h): low or irregular volume.", "c_bloque": "20-hour block (US$750, valid 90 days).", "c_ret": "Retainer from US$1,500/month (up to 45 h).",
           "price_h": "Wholesale prices", "pilot": "Pilot for your first project: a 10-hour block for US$400, with the NDA signed before any access. Prices are opening rates and may change.",
           "kit_h": "Partner kit", "kit_p": "Templates to read before we talk. They are drafts to review with your lawyer, not legal advice.",
           "kit": [("Mutual NDA (EN/ES)", "NDA-MUTUO.md"), ("White-label subcontractor agreement (EN/ES)", "ACUERDO-SUBCONTRATACION.md"), ("Service levels", "SLA.md"), ("Runbooks", "RUNBOOKS.md"), ("Timesheet template", "REGISTRO-HORAS.csv")],
           "muestras_h": "White-label samples", "muestras_p": "Generated with the brand of a fictitious MSP, “Caribe IT Partners (demo)”, and invented clients. This is how deliverables look with your logo and colors:",
           "no_h": "What I don't do", "no": ["Contact your clients without your permission", "Sign contracts directly with your clients during our agreement and 12 months after", "Active scans, port scans or tests without written authorization", "Promise compliance or sign off on any audit", "Share accounts or receive passwords by chat"],
           "faq_h": "Questions", "faq": [("Do you have your own E&O insurance?", "Not yet: I work under your MSP's insurance and contract, as a subcontractor. I'm checking options with international brokers and will tell you when that changes."),
                                         ("What if you're unavailable?", "One person means limits. That's why there's no 24/7 and absences are announced ahead. Urgent work outside my hours is only by agreement."),
                                         ("Can we try it first?", "Yes: the 10-hour pilot on a real project, with the NDA signed first."),
                                         ("Spanish-speaking clients?", "Yes. I'm a native Spanish speaker and write deliverables in Spanish and English; my spoken English is intermediate, so client calls in English are best kept with your team.")],
           "contact_h": "Contact", "onb": "Partner intake form", "foot": "Jeremy López · Jeiperd Solutions · Santo Domingo Este, Dominican Republic (UTC-4)", "resumen": "2-page summary (PDF)"},
    "es": {"path": "/es/socios-msp/", "other": "/msp-partners/", "ol": "English", "title": "Técnico de TI y seguridad de marca blanca para MSPs",
           "desc": "Técnico remoto de marca blanca para MSPs pequeños de EE. UU. y España: migraciones DMARC, revisiones de Microsoft 365, informes mensuales de superficie de ataque, evidencias para seguros cibernéticos y tickets N1/N2, con su marca.",
           "skip": "Saltar al contenido", "tag": "Jeremy López · Jeiperd Solutions", "reg": "Su marca, su PSA, sus clientes",
           "h1": "Técnico de TI y seguridad de marca blanca para MSPs",
           "hero": "Soy Jeremy, técnico en República Dominicana (UTC-4, la misma hora que Nueva York buena parte del año). Los MSPs pequeños me usan como brazo técnico para los proyectos que nunca caben en la semana: DMARC, revisiones de Microsoft 365, informes externos mensuales y evidencias para el seguro. Todo sale con su logo y sus clientes nunca saben de mí.",
           "cta": "Calcule un paquete", "cta2": "Agenda 15 minutos",
           "franja_h": "Cobertura, de lunes a viernes", "franja_nota": "Se muestra el horario de invierno. República Dominicana no cambia la hora; en verano Nueva York y Madrid adelantan una hora y la cobertura pasa a 08:00–18:00 en Nueva York y 14:00–24:00 en Madrid.",
           "franja_txt": "De lunes a viernes, de 08:00 a 18:00 en Santo Domingo; en invierno son de 07:00 a 17:00 en Nueva York y de 13:00 a 23:00 en Madrid.",
           "que_h": "Qué hago con su marca", "que": [
               ("DMARC a p=reject, por dominio", "Inventario de remitentes, arreglos de SPF/DKIM y paso por etapas de p=none a p=reject sin perder correo. Caso:", "P2"),
               ("Revisión de Microsoft 365, por tenant", "En solo lectura: MFA pendiente, administradores, reenvío externo, autenticación heredada, uso compartido. Informe y plan de arreglos en su formato.", None),
               ("Informe mensual de superficie de ataque, por cliente", "Solo pasivo (registros de Certificate Transparency, DNS, protecciones de correo y navegador, CISA KEV), con comparación mes a mes. Caso:", "P11"),
               ("Paquete de evidencias para el seguro cibernético, por tenant", "Respuestas al cuestionario de la aseguradora respaldadas con evidencias, prueba de restauración y plan de incidentes. Caso:", "P4"),
               ("Tickets N1/N2 en mi horario", "En su PSA, con sus plantillas y sus reglas de escalado.", None)],
           "como_h": "Cómo trabajamos", "como": ["Primero NDA mutuo y acuerdo de subcontratación. La relación con el cliente, el contrato y el seguro siguen siendo suyos.",
                                                "Me da una cuenta nominal con MFA en sus herramientas. Las credenciales, solo por su gestor de contraseñas; nunca por chat ni correo.",
                                                "Registro cada hora contra un ticket. Recibe la hoja de horas con la factura.",
                                                "Los entregables van en español o inglés, con su logo, colores y datos de contacto. Mi nombre no aparece."],
           "stack_h": "Herramientas", "stack": "A diario: Microsoft 365 y Exchange Online, servidores Linux y Windows, Docker, AWS, redes, DNS y seguridad del correo, automatización con Python. PSA/RMM (ConnectWise, Datto, NinjaOne, Kaseya, HaloPSA): todavía no los he usado en producción; aprendo el suyo durante el primer bloque, en mi tiempo.",
           "sla_h": "Niveles de servicio realistas para una persona", "sla": [("Primera respuesta, tickets normales", "en 4 horas laborables"), ("Ticket urgente en mi horario", "en 1 hora"), ("Fuera de mi horario", "solo con acuerdo previo; no hay 24/7"), ("Vacaciones y ausencias", "avisadas con 2 semanas, con un plan de respaldo acordado con usted")],
           "calc_h": "Calcule un mes", "calc_p": "Precios mayoristas: usted revende con su marca al precio que quiera. El cálculo le dice si le conviene por horas, un bloque de 20 horas o un retainer.",
           "c_dmarc": "Dominios a llevar a DMARC p=reject", "c_m365": "Tenants de Microsoft 365 a revisar", "c_sup": "Clientes con informe mensual de superficie", "c_seg": "Paquetes de evidencias para seguro", "c_horas": "Horas de tickets al mes",
           "c_btn": "Calcular", "c_unico": "Proyectos de una vez", "c_mes": "Al mes", "c_rec": "Formato sugerido",
           "c_ad": "Por horas (US$40/h): volumen bajo o irregular.", "c_bloque": "Bloque de 20 horas (US$750, válido 90 días).", "c_ret": "Retainer desde US$1.500 al mes (hasta 45 h).",
           "price_h": "Precios mayoristas", "pilot": "Piloto para su primer proyecto: bloque de 10 horas por US$400, con el NDA firmado antes de cualquier acceso. Son precios de apertura y pueden cambiar.",
           "kit_h": "Kit de socio", "kit_p": "Plantillas para leer antes de hablar. Son borradores para revisar con su abogado, no asesoría legal.",
           "kit": [("NDA mutuo (EN/ES)", "NDA-MUTUO.md"), ("Acuerdo de subcontratación de marca blanca (EN/ES)", "ACUERDO-SUBCONTRATACION.md"), ("Niveles de servicio", "SLA.md"), ("Runbooks", "RUNBOOKS.md"), ("Plantilla de registro de horas", "REGISTRO-HORAS.csv")],
           "muestras_h": "Muestras de marca blanca", "muestras_p": "Generadas con la marca de un MSP ficticio, «Caribe IT Partners (demo)», y clientes inventados. Así quedan los entregables con su logo y sus colores:",
           "no_h": "Lo que no hago", "no": ["Contactar a sus clientes sin su permiso", "Contratar directamente con sus clientes durante el acuerdo y 12 meses después", "Escaneos activos, de puertos o pruebas sin autorización escrita", "Prometer cumplimiento ni certificar nada", "Compartir cuentas o recibir contraseñas por chat"],
           "faq_h": "Preguntas", "faq": [("¿Tiene seguro E&O propio?", "Todavía no: trabajo bajo el seguro y el contrato de su MSP, como subcontratista. Estoy consultando opciones con corredores internacionales y le avisaré cuando cambie."),
                                         ("¿Y si usted no está disponible?", "Una persona tiene límites. Por eso no hay 24/7 y las ausencias se avisan con tiempo. Lo urgente fuera de mi horario, solo con acuerdo."),
                                         ("¿Podemos probar primero?", "Sí: el piloto de 10 horas en un proyecto real, con el NDA firmado antes."),
                                         ("¿Clientes que hablan inglés?", "Escribo entregables en español e inglés. Mi inglés hablado es intermedio, así que las llamadas con clientes en inglés conviene que las lleve su equipo.")],
           "contact_h": "Contacto", "onb": "Formulario de alta de socio", "foot": "Jeremy López · Jeiperd Solutions · Santo Domingo Este, República Dominicana (UTC-4)", "resumen": "Resumen de 2 páginas (PDF)"},
}
ALTA = {"en": [("msp", "MSP name"), ("sitio", "Website"), ("tecnicos", "Number of technicians"), ("clientes", "Number of managed clients"), ("psa", "PSA / RMM you use"), ("trabajo", "First project you'd hand me"), ("horario", "Hours you need covered")],
        "es": [("msp", "Nombre del MSP"), ("sitio", "Sitio web"), ("tecnicos", "Número de técnicos"), ("clientes", "Número de clientes gestionados"), ("psa", "PSA / RMM que usan"), ("trabajo", "Primer proyecto que me pasaría"), ("horario", "Horario que necesita cubrir")]}
MUESTRAS = [("informe-mensual", {"en": "Monthly client report", "es": "Informe mensual del cliente"}), ("cierre-dmarc", {"en": "DMARC migration close-out", "es": "Cierre de migración DMARC"}),
            ("revision-m365", {"en": "Microsoft 365 review", "es": "Revisión de Microsoft 365"}), ("hoja-horas", {"en": "Timesheet", "es": "Hoja de horas"})]


# Páginas propias de cada producto de marca blanca con enlace de Creem. Solo hechos del repo: RUNBOOKS.md, precios.py,
# CREEM-PRODUCTOS.md y las muestras de plantillas/salida/. El paquete de evidencias para seguro no tiene página: el repo
# solo lo describe en una línea (ver DECISIONES.md).
CREEM = json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8"))
creem_url = lambda trozo: next(l["url"] for l in CREEM if trozo in l["nombre"])
PRODUCTOS = {
    "dmarc": {
        "creem": "DMARC", "muestra": "cierre-dmarc", "caso": "P2",
        "en": {"path": "/white-label-dmarc/", "h1": "White-label DMARC to p=reject for MSPs",
               "intro": "A staged DMARC migration for one of your clients' domains, done by me and delivered under your brand: sender inventory, SPF and DKIM fixes, and a move from p=none to p=reject without losing legitimate mail. You resell it at your own price and your client never hears from me.",
               "precio": "US$250 per domain, one-time, up to 8 senders. Wholesale price: you set the price for your client.",
               "cta": "Order one domain for US$250",
               "inc_h": "What's included", "inc": [
                   "Publishing p=none with aggregate reports (rua) sent to your reporting mailbox, or to mine if you authorize it.",
                   "Two to three weeks of reports to list every service that sends mail as the domain.",
                   "SPF fixed to stay within 10 DNS lookups, and DKIM set up for each sender.",
                   "A staged policy: quarantine pct=25, then quarantine, then reject. Each step waits until at least 98% of legitimate mail passes DMARC.",
                   "A close-out report with your logo: stages with dates, authorized senders and maintenance notes."],
               "pasos_h": "How the migration runs", "pasos": [
                   "You confirm in writing that you manage the domain and what I am allowed to do.",
                   "I warn you before every DNS change. The change is made by whoever holds DNS access under our agreement.",
                   "Every hour is logged against a ticket in your PSA.",
                   "You send the close-out report to your client. My name does not appear on it."],
               "muestra_h": "Sample deliverable", "muestra_p": "DMARC close-out made for a fictitious MSP, “Caribe IT Partners (demo)”, and an invented client:",
               "muestra_n": "DMARC migration close-out (PDF)", "caso_p": "Public case with the method:",
               "no": ["Talking to your client unless you ask me to", "Active scans or tests without written authorization", "Promising compliance with any law or standard"]},
        "es": {"path": "/es/dmarc-marca-blanca/", "h1": "DMARC de marca blanca a p=reject para MSPs",
               "intro": "Migración DMARC por etapas para un dominio de sus clientes, hecha por mí y entregada con su marca: inventario de remitentes, arreglos de SPF y DKIM y paso de p=none a p=reject sin perder correo legítimo. Usted la revende al precio que quiera y su cliente nunca sabe de mí.",
               "precio": "US$250 por dominio, pago único, hasta 8 remitentes. Precio mayorista: usted pone el precio a su cliente.",
               "cta": "Contratar un dominio por US$250",
               "inc_h": "Qué incluye", "inc": [
                   "Publicar p=none con informes agregados (rua) hacia el buzón de informes de su MSP, o hacia el mío si usted lo autoriza.",
                   "De dos a tres semanas de informes para listar cada servicio que envía correo con el dominio.",
                   "SPF corregido para no pasar de 10 consultas DNS y DKIM configurado por remitente.",
                   "Política por etapas: quarantine pct=25, luego quarantine y luego reject. Cada paso espera a que al menos el 98 % del correo legítimo pase DMARC.",
                   "Informe de cierre con su logo: etapas con fechas, remitentes autorizados y notas de mantenimiento."],
               "pasos_h": "Cómo se hace la migración", "pasos": [
                   "Usted confirma por escrito que gestiona el dominio y qué puedo hacer.",
                   "Le aviso antes de cada cambio DNS. El cambio lo hace quien tenga el acceso al DNS según nuestro acuerdo.",
                   "Cada hora queda registrada contra un ticket en su PSA.",
                   "Usted envía el informe de cierre a su cliente. Mi nombre no aparece."],
               "muestra_h": "Muestra del entregable", "muestra_p": "Cierre DMARC hecho para un MSP ficticio, «Caribe IT Partners (demo)», y un cliente inventado:",
               "muestra_n": "Cierre de migración DMARC (PDF)", "caso_p": "Caso público con el método:",
               "no": ["Hablar con su cliente salvo que usted me lo pida", "Escaneos activos o pruebas sin autorización escrita", "Prometer cumplimiento de ninguna ley o norma"]}},
    "m365": {
        "creem": "Microsoft 365", "muestra": "revision-m365", "caso": None,
        "en": {"path": "/white-label-microsoft-365-review/", "h1": "White-label Microsoft 365 security review for MSPs",
               "intro": "A read-only security review of one Microsoft 365 tenant, delivered with your logo: MFA gaps, admin accounts, external forwarding, legacy authentication and sharing, with a prioritized fix plan. You resell it at your own price.",
               "precio": "US$200 per tenant, one-time, up to 50 users. Wholesale price: you set the price for your client.",
               "cta": "Order one tenant for US$200",
               "inc_h": "What I check", "inc": [
                   "MFA for each user and conditional access.",
                   "Global admins: 2 or fewer, on separate accounts.",
                   "Legacy authentication.",
                   "Forwarding rules to external domains and transport rules.",
                   "Unified audit log.",
                   "External sharing and “anyone” links.",
                   "Anti-phishing, Safe Links and Safe Attachments policies.",
                   "Whether mailbox and OneDrive backups have been tested."],
               "pasos_h": "How the review runs", "pasos": [
                   "You give me a named account with the Global Reader and Security Reader roles and MFA. Never a global admin.",
                   "Credentials only through your password manager, never by chat or email.",
                   "The report marks each control as met, pending or not met and ends with numbered priorities.",
                   "The review changes nothing in the tenant. Any fix is approved by you in a separate work order."],
               "muestra_h": "Sample deliverable", "muestra_p": "Microsoft 365 review made for a fictitious MSP, “Caribe IT Partners (demo)”, and an invented client:",
               "muestra_n": "Microsoft 365 review (PDF)", "caso_p": "",
               "no": ["Changes in the tenant during the review", "Talking to your client unless you ask me to", "Promising compliance with any law or standard"]},
        "es": {"path": "/es/revision-microsoft-365-marca-blanca/", "h1": "Revisión de seguridad de Microsoft 365 de marca blanca para MSPs",
               "intro": "Revisión de seguridad en solo lectura de un tenant de Microsoft 365, entregada con su logo: MFA pendiente, cuentas de administrador, reenvío externo, autenticación heredada y uso compartido, con un plan de arreglos por prioridad. Usted la revende al precio que quiera.",
               "precio": "US$200 por tenant, pago único, hasta 50 usuarios. Precio mayorista: usted pone el precio a su cliente.",
               "cta": "Contratar un tenant por US$200",
               "inc_h": "Qué reviso", "inc": [
                   "MFA de cada usuario y acceso condicional.",
                   "Administradores globales: 2 o menos, con cuentas separadas.",
                   "Autenticación heredada.",
                   "Reglas de reenvío a dominios externos y reglas de transporte.",
                   "Registro de auditoría unificado.",
                   "Uso compartido externo y enlaces «cualquiera».",
                   "Directivas antiphishing, Safe Links y Safe Attachments.",
                   "Si las copias de buzones y OneDrive se han probado."],
               "pasos_h": "Cómo se hace la revisión", "pasos": [
                   "Usted me da una cuenta nominal con los roles de lector global (Global Reader) y lector de seguridad, con MFA. Nunca administrador global.",
                   "Las credenciales, solo por su gestor de contraseñas; nunca por chat ni correo.",
                   "El informe marca cada control como cumplido, pendiente o no cumplido y termina con prioridades numeradas.",
                   "La revisión no cambia nada en el tenant. Cualquier arreglo lo aprueba usted en otra orden de trabajo."],
               "muestra_h": "Muestra del entregable", "muestra_p": "Revisión de Microsoft 365 hecha para un MSP ficticio, «Caribe IT Partners (demo)», y un cliente inventado:",
               "muestra_n": "Revisión de Microsoft 365 (PDF)", "caso_p": "",
               "no": ["Cambios en el tenant durante la revisión", "Hablar con su cliente salvo que usted me lo pida", "Prometer cumplimiento de ninguna ley o norma"]}},
    "sup": {
        "creem": "surface report", "muestra": "informe-mensual", "caso": "P11",
        "en": {"path": "/white-label-attack-surface-report/", "h1": "White-label monthly attack surface report for MSPs",
               "intro": "A passive external attack-surface report for each of your clients, every month, with a month-to-month comparison and your logo on it. Nothing is scanned actively: I only look at what is already public on the internet.",
               "precio": "US$40 per client per month. Wholesale price: you set the price for your client.",
               "cta": "Order one client for US$40 a month",
               "inc_h": "What the report covers", "inc": [
                   "Public certificates from Certificate Transparency logs, which reveal subdomains and expiry dates.",
                   "DNS records.",
                   "Mail protections (SPF, DKIM, DMARC) and browser protections such as HSTS.",
                   "A check against CISA's Known Exploited Vulnerabilities (KEV) catalog.",
                   "A month-to-month diff: new findings and resolved findings, each with severity and next step."],
               "pasos_h": "How it runs", "pasos": [
                   "Only with the end client's written authorization, which you keep.",
                   "Passive review only: no port scans and no active tests.",
                   "You receive the report with your logo every month and send it to your client.",
                   "My name does not appear on it."],
               "muestra_h": "Sample deliverable", "muestra_p": "Monthly client report made for a fictitious MSP, “Caribe IT Partners (demo)”, and an invented client. This sample also shows DMARC and Microsoft 365 data, which come from the other services:",
               "muestra_n": "Monthly client report (PDF)", "caso_p": "Public case with the method:",
               "no": ["Port scans or active tests", "Reviewing domains without the end client's written authorization", "Promising that a client is secure or compliant"]},
        "es": {"path": "/es/informe-superficie-ataque-marca-blanca/", "h1": "Informe mensual de superficie de ataque de marca blanca para MSPs",
               "intro": "Informe externo y pasivo de superficie de ataque para cada uno de sus clientes, cada mes, con comparación mes a mes y su logo. No se escanea nada de forma activa: solo miro lo que ya es público en internet.",
               "precio": "US$40 por cliente al mes. Precio mayorista: usted pone el precio a su cliente.",
               "cta": "Contratar un cliente por US$40 al mes",
               "inc_h": "Qué cubre el informe", "inc": [
                   "Los registros públicos de Certificate Transparency, que muestran subdominios y fechas de caducidad de los TLS.",
                   "Registros DNS.",
                   "Protecciones del correo (SPF, DKIM, DMARC) y del navegador, como HSTS.",
                   "Cruce con el catálogo de vulnerabilidades explotadas conocidas de CISA (KEV).",
                   "Comparación mes a mes: hallazgos nuevos y resueltos, cada uno con gravedad y siguiente paso."],
               "pasos_h": "Cómo funciona", "pasos": [
                   "Solo con la autorización escrita del cliente final, que guarda usted.",
                   "Solo revisión pasiva: sin escaneo de puertos ni pruebas activas.",
                   "Recibe cada mes el informe con su logo y se lo envía a su cliente.",
                   "Mi nombre no aparece."],
               "muestra_h": "Muestra del entregable", "muestra_p": "Informe mensual hecho para un MSP ficticio, «Caribe IT Partners (demo)», y un cliente inventado. Esta muestra también trae datos de DMARC y Microsoft 365, que salen de los otros servicios:",
               "muestra_n": "Informe mensual del cliente (PDF)", "caso_p": "Caso público con el método:",
               "no": ["Escaneos de puertos o pruebas activas", "Revisar dominios sin la autorización escrita del cliente final", "Prometer que un cliente está seguro o cumple una norma"]}},
}
PT = {"en": {"volver": "White-label technician for MSPs", "precio_h": "Price and how to order", "como_h": "How we work together", "cal": "book 15 minutes first",
             "o": "or", "no_h": "Not included", "otros": "Other white-label services", "horario": "I work Monday to Friday, 08:00 to 18:00 in Santo Domingo (UTC-4). No 24/7.",
             "piloto": "First project with me? There is a 10-hour pilot for US$400, and you can estimate a whole month on the main page:"},
      "es": {"volver": "Técnico de marca blanca para MSPs", "precio_h": "Precio y cómo contratar", "como_h": "Cómo trabajamos", "cal": "agende 15 minutos antes",
             "o": "o", "no_h": "Lo que no incluye", "otros": "Otros servicios de marca blanca", "horario": "Trabajo de lunes a viernes, de 08:00 a 18:00 en Santo Domingo (UTC-4). Sin 24/7.",
             "piloto": "¿Primer proyecto conmigo? Hay un piloto de 10 horas por US$400, y en la página principal puede calcular un mes completo:"}}


def producto(lang: str, clave: str) -> str:
    pr, t, pt = PRODUCTOS[clave], T[lang], PT[lang]
    d = pr[lang]
    otro = "es" if lang == "en" else "en"
    alt = (pr["en"]["path"], pr["es"]["path"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": d["h1"], "description": d["intro"], "areaServed": ["US", "ES"],
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    caso = (f'<p>{E(d["caso_p"])} <a href="{CASOS[pr["caso"]]}{"/es/" if lang == "es" else "/"}">{pr["caso"]}</a></p>' if pr["caso"] else "")
    otros = "".join(f'<li><a href="{PRODUCTOS[k][lang]["path"]}">{E(PRODUCTOS[k][lang]["h1"])}</a></li>' for k in PRODUCTOS if k != clave)
    return head(lang, d["h1"], d["intro"], d["path"], alt) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{t["path"]}">{pt["volver"]}</a><a href="{pr[otro]["path"]}" hreflang="{otro}" lang="{otro}">{t["ol"]}</a></div>
<div class="hero solo"><div><h1>{E(d["h1"])}</h1><p>{E(d["intro"])}</p><p class="precio-linea">{E(d["precio"])}</p>
<p class="acciones"><a class="cta" href="{creem_url(pr["creem"])}" rel="noopener">{E(d["cta"])}</a> <span>{pt["o"]} <a href="{CAL}">{pt["cal"]}</a></span></p></div></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-inc"><h2 id="h-inc">{E(d["inc_h"])}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in d["inc"])}</ul></section>
<section aria-labelledby="h-pasos"><h2 id="h-pasos">{E(d["pasos_h"])}</h2><ol>{"".join(f"<li>{E(x)}</li>" for x in d["pasos"])}</ol></section>
<section aria-labelledby="h-mu"><h2 id="h-mu">{E(d["muestra_h"])}</h2><p class="lead">{E(d["muestra_p"])}</p>
<p><a href="/muestras/{pr["muestra"]}-{lang}.pdf">{E(d["muestra_n"])}</a></p>{caso}</section>
<section id="comprar" aria-labelledby="h-precio"><h2 id="h-precio">{pt["precio_h"]}</h2><p>{E(d["precio"])}</p>
<ol>{"".join(f"<li>{E(x)}</li>" for x in t["como"])}</ol><p>{pt["horario"]}</p><p>{pt["piloto"]} <a href="{t["path"]}#calculadora">{E(t["calc_h"])}</a></p>
<h3>{pt["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in d["no"])}</ul></section>
<section id="contacto" aria-labelledby="h-otros"><h2 id="h-otros">{pt["otros"]}</h2><ul>{otros}<li><a href="{t["path"]}">{pt["volver"]}</a></li></ul>
<p><a href="mailto:{MAIL}">{MAIL}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def head(lang, title, desc, path, alt=("/msp-partners/", "/es/socios-msp/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{URL}/og.png"><meta name="theme-color" content="#0c1420"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def franja(t) -> str:
    filas = ""
    for nombre, off in ZONAS:
        ini, fin = (INICIO_UTC + off) % 24, (FIN_UTC + off) % 24
        celdas = "".join(f'<span class="h{" on" if (h - off) % 24 in range(INICIO_UTC, FIN_UTC) else ""}"></span>' for h in range(24))
        filas += f'<div class="fila"><span class="zona">{E(nombre)}</span><span class="celdas">{celdas}</span><span class="rango">{ini:02d}–{fin:02d}</span></div>'
    return f'''<div class="franja"><p class="franja-h">{E(t["franja_h"])}</p><div aria-hidden="true">{filas}<div class="fila eje"><span class="zona"></span><span class="celdas"><span>0</span><span>6</span><span>12</span><span>18</span><span>24</span></span><span class="rango"></span></div></div>
<p class="sr">{E(t["franja_txt"])}</p><p class="franja-nota">{E(t["franja_nota"])}</p></div>'''


def precios(lang) -> str:
    return "".join(f'<div class="precio"><b>{E(p["precio"][lang])}</b><p>{E(p["nombre"][lang])}</p></div>' for p in PRECIOS)


def page(lang: str) -> str:
    t = T[lang]
    es = lang == "es"
    h1 = E(t["h1"])
    claves = ("dmarc", "m365", "sup", None, None)
    titulo_que = lambda a, k: f'<a href="{PRODUCTOS[k][lang]["path"]}">{E(a)}</a>' if k else E(a)
    que = "".join(f'<li><h3>{titulo_que(a, k)}</h3><p>{E(b)}{f" <a href={chr(34)}{CASOS[c]}{"/es/" if es else "/"}{chr(34)}>{c}</a>" if c else ""}</p></li>' for (a, b, c), k in zip(t["que"], claves))
    sla = "".join(f"<tr><th scope=\"row\">{E(a)}</th><td>{E(b)}</td></tr>" for a, b in t["sla"])
    campos = [("dmarc", t["c_dmarc"], 3), ("m365", t["c_m365"], 2), ("sup", t["c_sup"], 10), ("seg", t["c_seg"], 1), ("horas", t["c_horas"], 8)]
    calc = "".join(f'<label for="c-{n}">{E(et)}</label><input id="c-{n}" name="{n}" type="number" min="0" max="500" step="1" value="{v}" inputmode="numeric">' for n, et, v in campos)
    kit = "".join(f'<li><a href="/kit/{f}">{E(n)}</a></li>' for n, f in t["kit"])
    mu = "".join(f'<li><a href="/muestras/{s}-{lang}.pdf">{E(n[lang])}</a> (PDF)</li>' for s, n in MUESTRAS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": ["US", "ES"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><div><h1>{h1}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="#calculadora">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div>{franja(t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-que"><h2 id="h-que">{t["que_h"]}</h2><ul class="servicios">{que}</ul></section>
<section aria-labelledby="h-como"><h2 id="h-como">{t["como_h"]}</h2><ol>{"".join(f"<li>{E(x)}</li>" for x in t["como"])}</ol><h3>{t["stack_h"]}</h3><p class="lead">{E(t["stack"])}</p></section>
<section aria-labelledby="h-sla"><h2 id="h-sla">{t["sla_h"]}</h2><table class="sla">{sla}</table></section>
<section id="calculadora" aria-labelledby="h-calc"><h2 id="h-calc">{t["calc_h"]}</h2><p class="lead">{E(t["calc_p"])}</p>
<form id="calc" class="calc" data-ad="{E(t["c_ad"])}" data-bloque="{E(t["c_bloque"])}" data-ret="{E(t["c_ret"])}" data-lang="{lang}">{calc}<button class="cta sec" type="submit">{t["c_btn"]}</button></form>
<div id="calc-out" class="calc-out" aria-live="polite"><p><span>{t["c_unico"]}</span> <b id="o-unico">—</b></p><p><span>{t["c_mes"]}</span> <b id="o-mes">—</b></p><p><span>{t["c_rec"]}</span> <b id="o-rec">—</b></p></div></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="precios">{precios(lang)}</div><p>{E(t["pilot"])}</p></section>
<section aria-labelledby="h-mu"><h2 id="h-mu">{t["muestras_h"]}</h2><p class="lead">{E(t["muestras_p"])}</p>
<figure><img src="/muestras/informe-mensual-{lang}.png" alt="" width="1240" height="1754" loading="lazy" class="muestra"><figcaption>{E(MUESTRAS[0][1][lang])} · Caribe IT Partners (demo)</figcaption></figure><ul>{mu}</ul></section>
<section aria-labelledby="h-kit"><h2 id="h-kit">{t["kit_h"]}</h2><p class="lead">{E(t["kit_p"])}</p><ul>{kit}</ul><h3>{t["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-contact"><h2 id="h-contact">{t["contact_h"]}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a> · <a href="{"/es/alta/" if es else "/alta/"}">{t["onb"]}</a> · <a href="/resumen-{lang}.pdf">{t["resumen"]}</a></p>
<p><a href="{UPWORK}">Upwork</a> · <a href="{CONTRA}">Contra</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/calculadora.js"></script></body></html>"""


def alta(lang: str) -> str:
    es = lang == "es"
    campos = "".join(f'<label>{E(et)}<input name="{n}" type="text" data-etiqueta="{E(et)}"></label>' for n, et in ALTA[lang])
    tit = "Alta de socio MSP" if es else "MSP partner intake"
    return head(lang, tit, tit, "/es/alta/" if es else "/alta/") + f"""</head><body><main class="wrap"><h1>{tit}</h1>
<p class="lead">{"No se envía nada a ningún servidor: el botón abre un correo con sus respuestas para que lo revise y lo envíe. No incluya contraseñas ni datos de sus clientes." if es else "Nothing is sent to any server: the button opens an email with your answers for you to review and send. Don't include passwords or client data."}</p>
<form id="form-alta" class="form-alta">{campos}<button class="cta" type="submit">{"Preparar el correo" if es else "Prepare the email"}</button></form>
<p><a href="{"/es/socios-msp/" if es else "/msp-partners/"}">{"Volver" if es else "Back"}</a></p></main><script src="/alta.js"></script></body></html>"""


def resumen(lang: str) -> str:
    t = T[lang]
    filas = "".join(f'<tr><td><b>{E(p["precio"][lang])}</b></td><td>{E(p["nombre"][lang])}</td></tr>' for p in PRECIOS)
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>@page{{size:A4;margin:14mm}}body{{font:10.5pt/1.5 Segoe UI,Arial,sans-serif;color:#14171c}}
h1{{font:700 20pt Segoe UI,sans-serif;margin:0 0 6px}}h2{{font-size:12pt;margin:12px 0 4px;border-bottom:2px solid #14171c}}table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #cfd5dc;padding:4px 6px;text-align:left}}</style></head><body>
<p>{t["reg"]}</p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p><p><b>{E(t["franja_h"])}:</b> {E(t["franja_txt"])}</p>
<h2>{t["que_h"]}</h2><ul>{"".join(f"<li><b>{E(a)}</b>: {E(b.removesuffix(' Caso:').removesuffix(' Case:'))}</li>" for a, b, _ in t["que"])}</ul>
<h2>{t["como_h"]}</h2><ol>{"".join(f"<li>{E(x)}</li>" for x in t["como"])}</ol><h2>{t["sla_h"]}</h2><table>{"".join(f"<tr><th>{E(a)}</th><td>{E(b)}</td></tr>" for a, b in t["sla"])}</table>
<h2>{t["price_h"]}</h2><table>{filas}</table><p>{E(t["pilot"])}</p><h2>{t["no_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul>
<p><b>Jeremy López · Jeiperd Solutions</b> · {MAIL} · {CAL} · {URL}</p></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/alta", "alta", "es/socios-msp", "msp-partners", "kit", "muestras"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts", dirs_exist_ok=True)
    for f in ("site.css", "calculadora.js", "alta.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f in ("NDA-MUTUO.md", "ACUERDO-SUBCONTRATACION.md", "SLA.md", "RUNBOOKS.md", "REGISTRO-HORAS.csv"):
        shutil.copy(ROOT / "negocio" / f, SITE / "kit" / f)
    muestras = ROOT / "plantillas" / "salida"
    for f in muestras.glob("*"):
        if f.suffix in (".pdf", ".png"):
            shutil.copy(f, SITE / "muestras" / f.name)
    for lang, rutas in (("en", ("", "msp-partners")), ("es", ("es", "es/socios-msp"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    for clave, pr in PRODUCTOS.items():
        for lang in ("en", "es"):
            destino = SITE / pr[lang]["path"].strip("/") / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(producto(lang, clave), encoding="utf-8")
    (SITE / "alta" / "index.html").write_text(alta("en"), encoding="utf-8")
    (SITE / "es" / "alta" / "index.html").write_text(alta("es"), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for l in ("en", "es"):
            pg.set_content(resumen(l))
            pg.pdf(path=str(SITE / f"resumen-{l}.pdf"), format="A4", print_background=True)
        b.close()
    shutil.copy(muestras / "informe-mensual-en.png", SITE / "og.png")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /alta/\nDisallow: /es/alta/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/msp-partners/", "/es/socios-msp/", *(pr[l]["path"] for pr in PRODUCTOS.values() for l in ("en", "es")))) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
