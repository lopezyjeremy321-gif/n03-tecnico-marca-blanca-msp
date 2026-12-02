"""Entregables de marca blanca: informe mensual del cliente, cierre de migración DMARC, revisión de Microsoft 365 y hoja de horas,
en EN y ES, con el logo, el color y el contacto del MSP. El nombre del técnico NO aparece (lo comprueban los tests).

Uso:  python -m marca_blanca.generar [--msp plantillas/msp-demo.json] [--datos plantillas/datos-demo.json] [--salida plantillas/salida]
Salida: <entregable>-<idioma>.html y .pdf; y la primera página del informe mensual en PNG (para la página de venta).
Los datos de clientes reales NO van en git (carpeta clientes/, en .gitignore) y se borran a los 30 días (RUNBOOKS.md)."""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
E = html.escape
AVISO = {"en": "This report documents findings at a point in time. It is not a certification or a guarantee of security or compliance.",
         "es": "Este informe documenta hallazgos en una fecha concreta. No es una certificación ni una garantía de seguridad o de cumplimiento."}


# ---------- color de marca con contraste suficiente ----------
def _lum(h: str) -> float:
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def color_seguro(color: str, fondo: str = "#ffffff", minimo: float = 4.5) -> str:
    """Oscurece el color del MSP hasta que el texto blanco sobre él (y él sobre blanco) llegue a 4.5:1. Muchos colores de marca
    son claros (turquesas, amarillos) y saldrían ilegibles en títulos y cabeceras de tabla."""
    h = color.lstrip("#").lower()
    if len(h) == 3:
        h = "".join(x * 2 for x in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    while contraste(f"#{r:02x}{g:02x}{b:02x}", fondo) < minimo:
        r, g, b = int(r * 0.94), int(g * 0.94), int(b * 0.94)
    return f"#{r:02x}{g:02x}{b:02x}"


def logo(msp: dict, color: str) -> str:
    if msp.get("logo_svg"):
        return Path(msp["logo_svg"]).read_text(encoding="utf-8")
    s = E(msp.get("siglas") or msp["nombre"][:2].upper())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="56" height="56" viewBox="0 0 56 56" role="img" aria-label="{E(msp["nombre"])}">'
            f'<rect width="56" height="56" rx="12" fill="{color}"/><text x="28" y="35" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" '
            f'font-size="{18 if len(s) > 3 else 20}" font-weight="700" fill="#fff">{s}</text></svg>')


# ---------- plantilla común ----------
def documento(lang: str, msp: dict, datos: dict, titulo: str, cuerpo: str) -> str:
    c = color_seguro(msp["color"])
    es = lang == "es"
    demo = (f'<p class="demo">{"MUESTRA · MSP y cliente ficticios, datos inventados" if es else "SAMPLE · fictitious MSP and client, invented data"}</p>'
            if datos.get("demo") else "")
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{E(titulo)} · {E(datos["cliente"])}</title><style>
@page{{size:A4;margin:16mm 15mm}}@media screen{{body{{padding:40px 44px}}}}*{{box-sizing:border-box}}body{{margin:0;font:10.5pt/1.5 "Segoe UI",Arial,sans-serif;color:#1a1d21}}
.cab{{display:flex;align-items:center;gap:14px;border-bottom:4px solid {c};padding-bottom:10px;margin-bottom:14px}}.cab svg{{flex:none}}
.cab .msp{{font-weight:700;font-size:13pt}}.cab .meta{{margin-left:auto;text-align:right;color:#4a5059;font-size:9.5pt}}
h1{{font-size:19pt;margin:0 0 4px;color:{c}}}h2{{font-size:12.5pt;margin:16px 0 6px;color:{c}}}
table{{border-collapse:collapse;width:100%;margin:6px 0}}th{{background:{c};color:#fff;text-align:left}}th,td{{padding:5px 7px;border:1px solid #d5dae0;vertical-align:top}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}.kpi{{border:1px solid #d5dae0;border-top:4px solid {c};border-radius:6px;padding:8px}}.kpi b{{display:block;font-size:16pt}}
.sev{{font-weight:700}}.alta,.no{{color:#a3201a}}.media,.pendiente{{color:#8a5a00}}.resuelto,.ok{{color:#1d6b3f}}
.demo{{background:#fff4d6;border:1px solid #e0b84a;padding:4px 8px;border-radius:4px;font-size:9pt;margin:0 0 10px}}
.pie{{margin-top:18px;padding-top:8px;border-top:1px solid #d5dae0;color:#4a5059;font-size:8.5pt}}</style></head><body>
<header class="cab">{logo(msp, c)}<div><div class="msp">{E(msp["nombre"])}</div><div>{E(msp.get("web", ""))}</div></div>
<div class="meta">{E(datos["cliente"])}<br>{E(datos["dominio"])}<br>{"Periodo" if es else "Period"}: {E(datos["periodo"])} · {E(datos["fecha"])}</div></header>
{demo}<h1>{E(titulo)}</h1>{cuerpo}
<p class="pie">{"Preparado por" if es else "Prepared by"} {E(msp["nombre"])} · {E(msp["contacto"])}{" · " + E(msp["telefono"]) if msp.get("telefono") else ""}<br>{AVISO[lang]}</p></body></html>"""


def _estado(v: str, lang: str) -> str:
    txt = {"ok": ("Cumple", "Met"), "pendiente": ("Pendiente", "Pending"), "no": ("No cumple", "Not met")}[v]
    return f'<span class="{v}">{txt[0] if lang == "es" else txt[1]}</span>'


def informe_mensual(lang, msp, d):
    es, m = lang == "es", d["informe_mensual"]
    sev = {"alta": ("Alta", "High"), "media": ("Media", "Medium"), "resuelto": ("Resuelto", "Resolved")}
    k = [(m["correo"]["dmarc_actual"], "Política DMARC" if es else "DMARC policy"), (f'{m["correo"]["aprobados_pct"]} %' if es else f'{m["correo"]["aprobados_pct"]}%', "Correo que pasa DMARC" if es else "Mail passing DMARC"),
         (f'{m["superficie"]["nuevos"]} / {m["superficie"]["resueltos"]}', "Hallazgos nuevos / resueltos" if es else "New / resolved findings"), (f'{m["tickets"]["cerrados"]} · {m["tickets"]["horas"]} h', "Tickets · horas" if es else "Tickets · hours")]
    kp = "".join(f'<div class="kpi"><b>{E(a)}</b>{E(b)}</div>' for a, b in k)
    filas = "".join(f'<tr><td class="sev {h["sev"]}">{sev[h["sev"]][0 if es else 1]}</td><td>{E(h[lang])}</td><td>{E(h["paso_" + lang])}</td></tr>' for h in m["hallazgos"])
    c = m["correo"]
    resumen = (f'El dominio está en <b>{E(c["dmarc_actual"])}</b> y pasará a <b>{E(c["siguiente"])}</b> el {E(c["fecha_siguiente"])} si no aparecen remitentes legítimos sin autenticar. '
               f'Este mes apareció {c["remitentes_nuevos"]} remitente nuevo, ya revisado. Microsoft 365: {m["m365"]["usuarios"]} usuarios, {m["m365"]["sin_mfa"]} sin MFA y {m["m365"]["reenvio_externo"]} reglas de reenvío externo.'
               if es else
               f'The domain is at <b>{E(c["dmarc_actual"])}</b> and will move to <b>{E(c["siguiente"])}</b> on {E(c["fecha_siguiente"])} unless legitimate unauthenticated senders appear. '
               f'One new sender appeared this month and has been reviewed. Microsoft 365: {m["m365"]["usuarios"]} users, {m["m365"]["sin_mfa"]} without MFA and {m["m365"]["reenvio_externo"]} external forwarding rules.')
    cuerpo = (f'<div class="kpis">{kp}</div><h2>{"Resumen" if es else "Summary"}</h2><p>{resumen}</p>'
              f'<h2>{"Hallazgos y siguientes pasos" if es else "Findings and next steps"}</h2><table><tr><th>{"Gravedad" if es else "Severity"}</th><th>{"Hallazgo" if es else "Finding"}</th><th>{"Siguiente paso" if es else "Next step"}</th></tr>{filas}</table>'
              f'<h2>{"Método" if es else "Method"}</h2><p>{"Revisión pasiva desde internet (Certificate Transparency, DNS, cabeceras), informes DMARC agregados y revisión de Microsoft 365 en solo lectura con autorización del cliente." if es else "Passive review from the internet (public certificates, DNS, headers), aggregate DMARC reports and a read-only Microsoft 365 review authorized by the client."}</p>')
    return documento(lang, msp, d, "Informe mensual de seguridad" if es else "Monthly security report", cuerpo)


def cierre_dmarc(lang, msp, d):
    es, m = lang == "es", d["dmarc"]
    et = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["etapas"])
    rem = "".join(f"<tr><td>{E(r[0] if es else r[1])}</td><td>{E(r[2] if es else r[3])}</td></tr>" for r in m["remitentes"])
    dias, pct = m["dias_medidos"], m["aprobados_pct"]
    intro = (f"Migración del dominio a DMARC p=reject por etapas, sin pérdida de correo legítimo. En los últimos {dias} días pasó DMARC el {pct} % del correo enviado en nombre del dominio."
             if es else f"Staged migration of the domain to DMARC p=reject, without losing legitimate mail. Over the last {dias} days, {pct}% of mail sent as the domain passed DMARC.")
    cuerpo = (f'<p>{intro}</p>'
              f'<h2>{"Etapas" if es else "Stages"}</h2><table><tr><th>{"Política" if es else "Policy"}</th><th>{"Fecha" if es else "Date"}</th></tr>{et}</table>'
              f'<h2>{"Remitentes autorizados" if es else "Authorized senders"}</h2><table><tr><th>{"Servicio" if es else "Service"}</th><th>{"Autenticación" if es else "Authentication"}</th></tr>{rem}</table>'
              f'<h2>{"Mantenimiento" if es else "Maintenance"}</h2><p>{"Cualquier servicio nuevo que envíe correo con el dominio debe darse de alta antes (SPF o DKIM). Los informes DMARC se siguen revisando cada mes." if es else "Any new service that sends mail as the domain must be set up first (SPF or DKIM). DMARC reports keep being reviewed every month."}</p>')
    return documento(lang, msp, d, "Cierre de migración DMARC" if es else "DMARC migration close-out", cuerpo)


def revision_m365(lang, msp, d):
    es = lang == "es"
    filas = "".join(f"<tr><td>{E(a if es else b)}</td><td>{_estado(v, lang)}</td></tr>" for a, b, v in d["m365"])
    n = {v: sum(1 for *_, x in d["m365"] if x == v) for v in ("ok", "pendiente", "no")}
    res = (f'{n["ok"]} controles cumplen, {n["pendiente"]} pendientes y {n["no"]} no cumplen.' if es else f'{n["ok"]} controls met, {n["pendiente"]} pending and {n["no"]} not met.')
    cuerpo = (f'<p>{"Revisión en solo lectura con una cuenta nominal y MFA facilitada por" if es else "Read-only review with a named account with MFA provided by"} {E(msp["nombre"])}. {res}</p>'
              f'<table><tr><th>{"Control" if es else "Control"}</th><th>{"Estado" if es else "Status"}</th></tr>{filas}</table>'
              f'<h2>{"Prioridades" if es else "Priorities"}</h2><ol><li>{"Registrar MFA en la cuenta pendiente." if es else "Enroll MFA on the pending account."}</li><li>{"Limitar los enlaces «cualquiera» a 30 días o desactivarlos." if es else "Limit “anyone” links to 30 days or turn them off."}</li><li>{"Probar la restauración de un buzón y una carpeta de OneDrive." if es else "Test restoring one mailbox and one OneDrive folder."}</li></ol>')
    return documento(lang, msp, d, "Revisión de Microsoft 365" if es else "Microsoft 365 review", cuerpo)


def hoja_horas(lang, msp, d):
    es = lang == "es"
    filas = "".join(f"<tr><td>{E(f)}</td><td>{E(t)}</td><td>{E(a if es else b)}</td><td>{h:g}</td></tr>" for f, t, a, b, h in d["horas"])
    total = sum(r[4] for r in d["horas"])
    cuerpo = (f'<table><tr><th>{"Fecha" if es else "Date"}</th><th>Ticket</th><th>{"Trabajo" if es else "Work"}</th><th>{"Horas" if es else "Hours"}</th></tr>{filas}'
              f'<tr><td colspan="3"><b>Total</b></td><td><b>{total:g}</b></td></tr></table>'
              f'<p>{"Cada entrada corresponde a un ticket del PSA del MSP. Redondeo a 15 minutos." if es else "Each entry matches a ticket in the MSP PSA. Rounded to 15 minutes."}</p>')
    return documento(lang, msp, d, "Hoja de horas" if es else "Timesheet", cuerpo)


ENTREGABLES = {"informe-mensual": informe_mensual, "cierre-dmarc": cierre_dmarc, "revision-m365": revision_m365, "hoja-horas": hoja_horas}


def generar(msp: dict, datos: dict, salida: Path, pdf: bool = True) -> list[Path]:
    salida.mkdir(parents=True, exist_ok=True)
    hechos = []
    for nombre, fn in ENTREGABLES.items():
        for lang in ("en", "es"):
            p = salida / f"{nombre}-{lang}.html"
            p.write_text(fn(lang, msp, datos), encoding="utf-8")
            hechos.append(p)
    if pdf:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            pg = b.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=1.5625)
            for p in hechos:
                pg.goto(p.resolve().as_uri())
                pg.pdf(path=str(p.with_suffix(".pdf")), format="A4", print_background=True)
                if p.stem.startswith("informe-mensual"):
                    pg.screenshot(path=str(p.with_suffix(".png")), clip={"x": 0, "y": 0, "width": 794, "height": 1123})
            b.close()
    return hechos


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--msp", default=str(ROOT / "plantillas" / "msp-demo.json"))
    ap.add_argument("--datos", default=str(ROOT / "plantillas" / "datos-demo.json"))
    ap.add_argument("--salida", default=str(ROOT / "plantillas" / "salida"))
    ap.add_argument("--sin-pdf", action="store_true")
    a = ap.parse_args()
    msp = json.loads(Path(a.msp).read_text(encoding="utf-8"))
    datos = json.loads(Path(a.datos).read_text(encoding="utf-8"))
    hechos = generar(msp, datos, Path(a.salida), pdf=not a.sin_pdf)
    print(f"{len(hechos)} entregables en {a.salida} · color de marca {msp['color']} → {color_seguro(msp['color'])}")


if __name__ == "__main__":
    main()
