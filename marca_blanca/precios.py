"""Precios mayoristas de N3 (el MSP revende con su marca). Fuente única: la usan la página, la calculadora (web/calculadora.js
lleva una copia que tests/test_marca_blanca.py compara con esta) y los documentos. Son precios de apertura [inferencia]: no hay
datos públicos de tarifas de marca blanca offshore (ver DECISIONES.md)."""

HORA = 40            # US$/h suelta
BLOQUE_HORAS, BLOQUE = 20, 750
RETAINER_DESDE, RETAINER_HORAS = 1500, 45
PILOTO_HORAS, PILOTO = 10, 400
UNICO = {"dmarc": 250, "m365": 200, "seg": 350}      # por dominio / tenant / paquete
MENSUAL = {"sup": 40}                                # por cliente y mes

PRECIOS = [
    {"id": "hora", "precio": {"en": "US$40/h", "es": "US$40/h"}, "nombre": {"en": "Hourly, tickets and small jobs", "es": "Por horas, tickets y trabajos pequeños"}},
    {"id": "bloque", "precio": {"en": "US$750", "es": "US$750"}, "nombre": {"en": "20-hour block, valid 90 days", "es": "Bloque de 20 horas, válido 90 días"}},
    {"id": "retainer", "precio": {"en": "from US$1,500/mo", "es": "desde US$1.500/mes"}, "nombre": {"en": "Retainer, up to 45 hours a month", "es": "Retainer, hasta 45 horas al mes"}},
    {"id": "dmarc", "precio": {"en": "US$250", "es": "US$250"}, "nombre": {"en": "DMARC to p=reject, per domain (up to 8 senders)", "es": "DMARC a p=reject, por dominio (hasta 8 remitentes)"}},
    {"id": "m365", "precio": {"en": "US$200", "es": "US$200"}, "nombre": {"en": "Microsoft 365 review, per tenant (up to 50 users)", "es": "Revisión de Microsoft 365, por tenant (hasta 50 usuarios)"}},
    {"id": "sup", "precio": {"en": "US$40/mo", "es": "US$40/mes"}, "nombre": {"en": "Monthly attack-surface report, per client", "es": "Informe mensual de superficie de ataque, por cliente"}},
    {"id": "seg", "precio": {"en": "US$350", "es": "US$350"}, "nombre": {"en": "Cyber-insurance evidence pack, per tenant", "es": "Paquete de evidencias para seguro, por tenant"}},
]


def estimar(dmarc=0, m365=0, sup=0, seg=0, horas=0) -> dict:
    """Misma lógica que web/calculadora.js. Devuelve totales y el formato sugerido según el gasto mensual recurrente."""
    unico = dmarc * UNICO["dmarc"] + m365 * UNICO["m365"] + seg * UNICO["seg"]
    mes = sup * MENSUAL["sup"] + horas * HORA
    # proyectos de una vez repartidos en 3 meses, para ver la carga mensual real
    carga = mes + unico / 3
    formato = "ret" if carga >= RETAINER_DESDE else "bloque" if carga >= BLOQUE * 0.8 else "ad"
    return {"unico": unico, "mes": mes, "carga_mensual": round(carga, 2), "formato": formato}
