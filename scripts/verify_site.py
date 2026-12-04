"""Verificación de N3: axe (WCAG 2.2 AA + buenas prácticas) en EN, ES y el alta, claro y oscuro; móvil sin scroll horizontal;
la calculadora usada de verdad en el navegador (se cambian los campos y se lee el resultado); la franja de cobertura; las
muestras de marca blanca publicadas. Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/msp-partners/", "/es/socios-msp/", "/es/alta/", "/alta/", "/white-label-dmarc/", "/es/dmarc-marca-blanca/", "/white-label-microsoft-365-review/", "/es/revision-microsoft-365-marca-blanca/", "/white-label-attack-surface-report/", "/es/informe-superficie-ataque-marca-blanca/")


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", 5120), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:5120"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + "/es/socios-msp/")
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            ctx.close()
        # calculadora, de verdad: valores escritos por teclado y resultado leído del DOM
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        errores = []
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        calc = {}
        for lang, path in (("en", "/msp-partners/"), ("es", "/es/socios-msp/")):
            pg.goto(base + path)
            inicial = {k: pg.text_content(f"#o-{k}") for k in ("unico", "mes", "rec")}
            for campo, valor in (("dmarc", "0"), ("m365", "0"), ("sup", "30"), ("seg", "0"), ("horas", "20")):
                pg.fill(f"#c-{campo}", valor)
            pg.click("#calc button")
            final = {k: pg.text_content(f"#o-{k}") for k in ("unico", "mes", "rec")}
            calc[lang] = {"inicial": inicial, "con_30_informes_y_20_horas": final}
        pg.goto(base + "/es/socios-msp/")
        pg.locator("#calculadora").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "calculadora.png"))
        franja = pg.evaluate("[...document.querySelectorAll('.franja .fila:not(.eje)')].map(f => ({zona: f.querySelector('.zona').textContent, horas_cubiertas: f.querySelectorAll('.h.on').length, rango: f.querySelector('.rango').textContent}))")
        muestras = {}
        for f in sorted((ROOT / "site" / "muestras").glob("*.pdf")):
            r = pg.request.get(f"{base}/muestras/{f.name}")
            muestras[f.name] = r.status == 200 and r.body()[:4] == b"%PDF"
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + "/es/socios-msp/")
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out["calculadora"] = calc
    out["errores_js"] = errores
    out["franja"] = franja
    out["muestras_pdf"] = muestras
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    ok = re.search(r"Ran (\d+) tests", pruebas.stderr)
    saltadas = pruebas.stderr.count("skipped")
    salida = sorted((ROOT / "plantillas" / "salida").glob("*.html"))
    textos = [f.read_text(encoding="utf-8").lower() for f in salida]
    res = {
        "fecha": "2026-12-02",
        "entregables_marca_blanca": {"tipos": 4, "idiomas": 2, "html": len(salida), "pdf": len(list((ROOT / "plantillas" / "salida").glob("*.pdf"))),
                                     "con_nombre_del_tecnico": sum(("jeremy" in t or "jeiperd" in t) for t in textos),
                                     "con_aviso_de_no_certificacion": sum(("no es una certificación" in t or "not a certification" in t) for t in textos)},
        "calculadora_es": calc["es"]["con_30_informes_y_20_horas"],
        "franja_horas_cubiertas_por_zona": {f["zona"]: f["horas_cubiertas"] for f in franja},
        "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]),
        "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
        "errores_js": len(errores),
        "pruebas": {"ejecutadas": int(ok.group(1)) if ok else 0, "ok": pruebas.returncode == 0, "saltadas": saltadas},
    }
    res["criterios"] = {
        "8_entregables_sin_rastro_del_tecnico": res["entregables_marca_blanca"]["html"] == 8 and res["entregables_marca_blanca"]["con_nombre_del_tecnico"] == 0,
        "aviso_en_todos": res["entregables_marca_blanca"]["con_aviso_de_no_certificacion"] == 8,
        "calculadora_funciona": calc["es"]["con_30_informes_y_20_horas"]["mes"].replace(" ", " ") in ("US$2.000", "US$2000") and "Retainer" in calc["es"]["con_30_informes_y_20_horas"]["rec"],
        "franja_10_horas_por_zona": all(f["horas_cubiertas"] == 10 for f in franja),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
