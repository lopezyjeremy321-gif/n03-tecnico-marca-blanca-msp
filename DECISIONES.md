# DECISIONES · N3

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | El producto técnico de N3 es un **generador de entregables de marca blanca** (no otra herramienta de escaneo). | El escaneo ya existe (PP2, PP4, PP11). Lo que un MSP compra a un subcontratista es trabajo que sale con su marca; el generador lo demuestra y lo hace repetible. |
| 2026-12-02 | El color del MSP se oscurece automáticamente hasta 4,5:1 contra blanco (`color_seguro`). | Muchos colores de marca (turquesas, amarillos) quedan ilegibles en títulos y cabeceras de tabla. Probado con 6 colores. |
| 2026-12-02 | Precios mayoristas: US$40/h, bloque 20 h US$750, retainer desde US$1.500/mes (45 h), DMARC US$250/dominio, M365 US$200/tenant, superficie US$40/cliente/mes, evidencias US$350/tenant, piloto 10 h US$400. **[inferencia]** | No hay datos públicos de tarifas de marca blanca offshore (lo dice el prompt N3). Dentro del rango del prompt ($30–45/h; bloque 20 h ~$750; retainer $1.500–3.000). Los productizados son ~60 % del precio minorista de N1/PP4 para que el MSP tenga margen. **Jeremy debe aprobarlos.** |
| 2026-12-02 | El piloto de 10 h (US$400) no estaba en el prompt; lo propongo yo. | Baja la barrera del primer MSP (KPI: 1 bloque pagado en 60 días). Marcado como pendiente de aprobación en PENDIENTES. |
| 2026-12-02 | PSA/RMM se presentan como «aún no usados en producción; aprendo el suyo en mi tiempo». | El prompt manda marcar «familiarizado» solo si es cierto, y no consta que Jeremy los haya usado. |
| 2026-12-02 | Sin seguro E&O propio: se dice abiertamente y el acuerdo deja el seguro en el MSP. | No está confirmado si Jeremy puede contratarlo desde RD ni su precio (prompt N3). |
| 2026-12-02 | Inglés hablado «intermedio» dicho en la página; las llamadas en inglés con clientes finales quedan en el equipo del MSP. | Es el dato real del perfil; prometer otra cosa crearía problemas en la primera llamada. |
| 2026-12-02 | Franja de cobertura calculada en el sitio (lunes a viernes 08–18 UTC-4) para Santo Domingo, Nueva York y Madrid, en horario de invierno, con nota de verano. | Es el argumento de venta principal (huso horario) y la firma visual de la página. RD no cambia la hora; EE. UU. y España sí. |
| 2026-12-02 | MSP de muestra «Caribe IT Partners (demo)» con dominios `.test`. | El mismo MSP ficticio de PP11, para que las muestras encajen entre proyectos. Nunca un MSP real. |
| 2026-12-02 | Fuentes: Sora 700, Instrument Sans 400/700, IBM Plex Mono 400 (OFL-1.1), de Fontsource 5.x vía jsDelivr, servidas desde el propio sitio. | Combinación no usada en otros proyectos; permiso de descargas abiertas de Jeremy (2026-12-02). ~64 KB en total. |
| 2026-12-02 | Tampoco se usa el término de certificación para TLS («la conexión TLS caduca»). | Regla de Jeremy: ninguna palabra de certificar ni de garantizar en forma de promesa. `PROHIBIDAS` en `tests/test_marca_blanca.py` las busca en todo el repo. |
| 2026-12-02 | NDA y acuerdo son **plantillas** marcadas para revisar con abogado; los firma solo Jeremy. | No damos asesoría legal; firmar está prohibido sin aprobación. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| MSP pilot · 10 hours | US$400 | https://www.creem.io/payment/prod_2UxbsQ2geXYrNCOvogKz9L |
| MSP block · 20 hours | US$750 | https://www.creem.io/payment/prod_2ni9DZojkuZZHsWdIxXcbN |
| MSP retainer · up to 45 hours | US$1,500/mes | https://www.creem.io/payment/prod_7Vc3Y66cL06Q6GSjzmZIXx |
| White-label DMARC to p=reject · per domain | US$250 | https://www.creem.io/payment/prod_1pgQxoj3Wa3nmJ18cekBmM |
| White-label Microsoft 365 review · per tenant | US$200 | https://www.creem.io/payment/prod_7IPtsFN9wIujXvjDerLFoP |
| White-label insurance evidence pack · per tenant | US$350 | https://www.creem.io/payment/prod_66oJDSPtcJbZ3RKEbYpdkm |
| White-label surface report · per client | US$40/mes | https://www.creem.io/payment/prod_5bhMcCYW1t4lBnjvP38xzt |


## 2026-12-04 · Páginas por producto

- Páginas propias para DMARC, revisión de Microsoft 365 e informe de superficie (EN/ES), generadas en `scripts/build_site.py`. El paquete de evidencias para seguro **no** tiene página: el repo solo lo describe en una línea y una página exigiría inventar alcance (brief de aprendizajes de reels, punto C).
