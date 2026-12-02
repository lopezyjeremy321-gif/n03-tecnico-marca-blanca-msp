"""Pruebas de N3: contraste de los tokens, marca blanca limpia, calculadora JS = Python, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from marca_blanca.generar import ENTREGABLES, color_seguro, contraste, generar
from marca_blanca.precios import estimar

ROOT = Path(__file__).resolve().parent.parent
MSP = json.loads((ROOT / "plantillas" / "msp-demo.json").read_text(encoding="utf-8"))
DATOS = json.loads((ROOT / "plantillas" / "datos-demo.json").read_text(encoding="utf-8"))

# Pares texto/fondo de web/site.css (claro y oscuro). Mínimo 4.5:1 (WCAG 1.4.3).
PARES = {"texto": ("#14171c", "#f5f4ef"), "apagado": ("#454c56", "#ffffff"), "apagado en papel": ("#454c56", "#f5f4ef"), "enlace": ("#0b6458", "#f5f4ef"),
         "enlace en tarjeta": ("#0b6458", "#ffffff"), "peligro": ("#a3201a", "#ffffff"), "héroe": ("#e8edf2", "#0c1420"), "héroe apagado": ("#b7c3cf", "#0c1420"),
         "franja apagado": ("#b7c3cf", "#131d2b"), "franja ámbar": ("#f4b740", "#131d2b"), "registro ámbar": ("#f4b740", "#0c1420"), "botón": ("#0c1420", "#f4b740"),
         "oscuro texto": ("#eef1f4", "#0c1420"), "oscuro texto tarjeta": ("#eef1f4", "#131d2b"), "oscuro apagado": ("#c0c9d2", "#131d2b"),
         "oscuro enlace": ("#73d6c6", "#0c1420"), "oscuro enlace tarjeta": ("#73d6c6", "#131d2b"), "oscuro peligro": ("#ff9e96", "#131d2b"), "oscuro héroe": ("#e8edf2", "#070c14")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed compliance)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(contraste(a, b), 2) for k, (a, b) in PARES.items() if contraste(a, b) < 4.5}
        self.assertFalse(malos, malos)

    def test_color_de_marca_claro_se_oscurece(self):
        for c in ("#2bb39a", "#ffd400", "#8fd3ff", "#ffffff", "#0f6b52", "#f60"):
            s = color_seguro(c)
            self.assertGreaterEqual(contraste(s, "#ffffff"), 4.5, (c, s))
        self.assertEqual(color_seguro("#0f6b52"), "#0f6b52")   # un color ya oscuro no se toca


class MarcaBlanca(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.hechos = generar(MSP, DATOS, cls.tmp, pdf=False)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_todos_los_entregables(self):
        self.assertEqual(len(self.hechos), len(ENTREGABLES) * 2)

    def test_sin_rastro_del_tecnico(self):
        for p in self.hechos:
            t = p.read_text(encoding="utf-8").lower()
            for marca in ("jeremy", "jeiperd", "lópez", "upwork", "contra.com", "vercel.app"):
                self.assertNotIn(marca, t, f"{p.name} contiene {marca}")

    def test_marca_del_msp_y_aviso(self):
        for p in self.hechos:
            t = p.read_text(encoding="utf-8")
            self.assertIn(MSP["nombre"], t)
            self.assertIn(MSP["contacto"], t)
            self.assertTrue("No es una certificación ni una garantía" in t or "It is not a certification or a guarantee" in t, p.name)
            self.assertNotRegex(re.sub(r"<style>.*?</style>", "", t, flags=re.S), r"\{\{|\}\}|\bNone\b|\bnan\b")

    def test_muestra_marcada_como_demo(self):
        for p in self.hechos:
            self.assertRegex(p.read_text(encoding="utf-8"), r"MUESTRA|SAMPLE")

    def test_cliente_real_sin_marca_demo(self):
        real = dict(DATOS, demo=False)
        d = Path(tempfile.mkdtemp())
        try:
            for p in generar(MSP, real, d, pdf=False):
                self.assertNotRegex(p.read_text(encoding="utf-8"), r"MUESTRA ·|SAMPLE ·")
        finally:
            shutil.rmtree(d, ignore_errors=True)


class Calculadora(unittest.TestCase):
    CASOS = [{}, {"dmarc": 3, "m365": 2, "sup": 10, "seg": 1, "horas": 8}, {"horas": 40}, {"dmarc": 10, "m365": 10}, {"sup": 30, "horas": 20}, {"horas": 14}, {"sup": 3}]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        js = f"const N3=require({json.dumps(str(ROOT / 'web' / 'calculadora.js'))});console.log(JSON.stringify({json.dumps(self.CASOS)}.map(c=>N3.estimar(c))))"
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [estimar(**c) for c in self.CASOS])

    def test_formatos(self):
        self.assertEqual(estimar()["formato"], "ad")
        self.assertEqual(estimar(horas=15)["formato"], "bloque")       # 600 >= 750*0.8
        self.assertEqual(estimar(horas=40)["formato"], "ret")          # 1600 >= 1500
        self.assertEqual(estimar(dmarc=3, m365=2, sup=10, seg=1, horas=8)["unico"], 3 * 250 + 2 * 200 + 350)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "marca_blanca", "plantillas"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".json", ".html", ".css") and "salida" not in p.parts:
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() if p.name != "test_marca_blanca.py" for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
