// Calculadora de paquetes para MSPs. Misma lógica que marca_blanca/precios.py (tests/test_marca_blanca.py comprueba que coinciden).
// No envía nada: calcula en el navegador.
"use strict";
const N3 = {
  HORA: 40, BLOQUE: 750, RETAINER_DESDE: 1500,
  UNICO: { dmarc: 250, m365: 200, seg: 350 },
  MENSUAL: { sup: 40 },
  estimar(v) {
    const n = (k) => Math.max(0, Math.min(500, Math.floor(Number(v[k]) || 0)));
    const unico = n("dmarc") * this.UNICO.dmarc + n("m365") * this.UNICO.m365 + n("seg") * this.UNICO.seg;
    const mes = n("sup") * this.MENSUAL.sup + n("horas") * this.HORA;
    const carga = mes + unico / 3;
    const formato = carga >= this.RETAINER_DESDE ? "ret" : carga >= this.BLOQUE * 0.8 ? "bloque" : "ad";
    return { unico, mes, carga_mensual: Math.round(carga * 100) / 100, formato };
  },
};
if (typeof module !== "undefined") module.exports = N3;

if (typeof document !== "undefined") {
  const f = document.getElementById("calc");
  if (f) {
    const es = f.dataset.lang === "es";
    const fmt = (x) => "US$" + x.toLocaleString(es ? "es-ES" : "en-US", { useGrouping: "always" });
    const pintar = () => {
      const r = N3.estimar(Object.fromEntries(new FormData(f)));
      document.getElementById("o-unico").textContent = fmt(r.unico);
      document.getElementById("o-mes").textContent = fmt(r.mes);
      document.getElementById("o-rec").textContent = f.dataset[r.formato];
    };
    f.addEventListener("submit", (ev) => { ev.preventDefault(); pintar(); });
    f.addEventListener("input", pintar);
    pintar();
  }
}
