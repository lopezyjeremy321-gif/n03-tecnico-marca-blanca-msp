# N3 · Técnico de marca blanca para MSPs (EE. UU. y España)

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Técnico de marca blanca e informes de seguridad pasiva para MSP, desde $40/hora](https://jeiperd-servicios.vercel.app/es/msp-marca-blanca/) · [English](https://jeiperd-servicios.vercel.app/msp-white-label/)

Negocio listo para vender: Jeremy trabaja como brazo técnico de MSPs pequeños, **con la marca del MSP**. Migraciones DMARC, revisiones de Microsoft 365, informes mensuales de superficie de ataque, evidencias para el seguro cibernético y tickets N1/N2, de lunes a viernes de 08:00 a 18:00 (UTC-4).

Página: https://n03-tecnico-marca-blanca-msp.vercel.app/es/socios-msp/ · English: https://n03-tecnico-marca-blanca-msp.vercel.app/msp-partners/

> **Las muestras son una demo**: «Caribe IT Partners (demo)» y sus clientes son ficticios, con dominios `.test` y datos inventados.

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Calculadora](docs/capturas/calculadora.png)
![Móvil](docs/capturas/movil-oscuro.png)

## Qué incluye
- **Generador de entregables de marca blanca** (`marca_blanca/`): informe mensual del cliente, cierre de migración DMARC, revisión de Microsoft 365 y hoja de horas, en español e inglés, HTML y PDF, con el logo, el color y el contacto del MSP. Si el color de marca es claro, lo oscurece hasta 4,5:1 para que se lea.
- **Página de venta** con la franja de cobertura horaria (Santo Domingo, Nueva York, Madrid), servicios, niveles de servicio realistas para una persona, calculadora de paquetes, precios mayoristas, muestras y kit.
- **Kit de socio** (`negocio/`): NDA mutuo y acuerdo de subcontratación EN/ES (plantillas para revisar con abogado), SLA, runbooks (alta, M365, DMARC, informe mensual, credenciales, horas, incidentes), registro de horas, textos para Upwork/Contra/directorios, prospección (borradores), CRM y productos de Creem.

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Entregables generados (4 tipos × 2 idiomas) | 8 HTML + 8 PDF |
| Entregables con el nombre del técnico | 0 de 8 (marca blanca limpia) |
| Entregables con el aviso «no es una certificación ni una garantía» | 8 de 8 |
| Calculadora usada en el navegador (30 informes + 20 h) | US$2.000/mes → sugiere retainer |
| Calculadora JS = Python en 7 casos | sí |
| Franja de cobertura | 10 h por zona en las 3 zonas |
| Accesibilidad (axe, 4 páginas, claro y oscuro) | 0 violaciones |
| Móvil 390 px sin scroll horizontal | sí |
| Errores de JavaScript | 0 |
| Pruebas | 11/11 OK |

## Cómo correrlo
```
pip install -r requirements.txt
python -m marca_blanca.generar                    # muestras con la marca demo
python -m marca_blanca.generar --msp clientes/<msp>/msp.json --datos clientes/<msp>/<cliente>.json --salida clientes/<msp>/salida
python scripts/build_site.py
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

## Qué NO hace
Contactar a los clientes del MSP sin permiso, escaneos activos sin autorización escrita, prometer cumplimiento, recibir contraseñas por chat ni cobertura 24/7.

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
