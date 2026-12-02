# AGENTS.md · N3 Técnico de marca blanca para MSPs (EE. UU. y España)

Negocio listo para vender sobre las pruebas técnicas PP2 (DMARC), PP4 (evidencias para seguros) y PP11 (superficie de ataque, modo MSP).

| Qué | Dónde / comando |
|---|---|
| Entregables de marca blanca (informe mensual, cierre DMARC, revisión M365, hoja de horas; EN/ES; HTML y PDF) | `python -m marca_blanca.generar --msp <msp.json> --datos <datos.json>` |
| Precios (fuente única) y estimador | `marca_blanca/precios.py` (copia en `web/calculadora.js`; los tests comprueban que coinciden) |
| Página /msp-partners/ y /es/socios-msp/, kit y muestras | `python scripts/build_site.py` → `site/` (Vercel `n03-tecnico-marca-blanca-msp`, Root Directory `site`) |
| Verificación (axe claro/oscuro, móvil, calculadora real, franja, PDFs) | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Kit y negocio | `negocio/` (NDA, acuerdo de subcontratación, SLA, runbooks, registro de horas, textos, prospección, CRM, Creem) |

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar mensajes, publicar en plataformas o comunidades, firmar NDA o acuerdos, aceptar accesos, crear productos de pago.
- Marca blanca de verdad: los entregables no llevan el nombre del técnico (test `test_sin_rastro_del_tecnico`).
- Solo pasivo o solo lectura salvo autorización escrita del cliente final. Nunca escanear prospectos ni a sus clientes.
- Credenciales solo por el gestor de contraseñas del MSP; cuentas nominales con MFA.
- Datos de clientes reales en `clientes/` (fuera de git), borrados a los 30 días de cerrar la tarea.
- No prometer cumplimiento ni certificar. No decir que se domina un PSA/RMM que no se ha usado.
