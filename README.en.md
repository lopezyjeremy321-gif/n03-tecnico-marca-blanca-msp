# N3 · White-label IT and security technician for MSPs (US and Spain)

A ready-to-sell business: Jeremy works as the technical arm of small MSPs, **under the MSP's brand**. DMARC migrations, Microsoft 365 reviews, monthly attack-surface reports, cyber-insurance evidence and N1/N2 tickets, Monday to Friday 08:00–18:00 (UTC-4).

Page: https://n03-tecnico-marca-blanca-msp.vercel.app/msp-partners/ · Español: https://n03-tecnico-marca-blanca-msp.vercel.app/es/socios-msp/

> **Samples are a demo**: "Caribe IT Partners (demo)" and its clients are fictitious, with `.test` domains and invented data.

## What's inside
- **White-label deliverable generator** (`marca_blanca/`): monthly client report, DMARC migration close-out, Microsoft 365 review and timesheet, in English and Spanish, HTML and PDF, with the MSP's logo, color and contact. Light brand colors are darkened to 4.5:1 so they stay readable.
- **Sales page** with the coverage band (Santo Domingo, New York, Madrid), services, realistic one-person service levels, a package calculator, wholesale prices, samples and the partner kit.
- **Partner kit** (`negocio/`): mutual NDA and subcontractor agreement EN/ES (templates to review with a lawyer), SLA, runbooks, timesheet, platform copy, outreach drafts, CRM and Creem products.

## Measured results (`verificacion/resultados.json`)
| Check | Result |
|---|---|
| Deliverables generated (4 types × 2 languages) | 8 HTML + 8 PDF |
| Deliverables mentioning the technician | 0 of 8 |
| Deliverables with the "not a certification or a guarantee" notice | 8 of 8 |
| Calculator used in the browser (30 reports + 20 h) | US$2,000/month → suggests retainer |
| JS calculator = Python in 7 cases | yes |
| Coverage band | 10 h per zone in all 3 zones |
| Accessibility (axe, 4 pages, light and dark) | 0 violations |
| Mobile 390 px, no horizontal scroll | yes |
| Tests | 11/11 OK |

## Run it
```
pip install -r requirements.txt
python -m marca_blanca.generar
python scripts/build_site.py
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Author: Jeremy López · Jeiperd Solutions · MIT License
