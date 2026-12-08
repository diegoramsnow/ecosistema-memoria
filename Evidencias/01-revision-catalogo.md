# Revisión crítica del catálogo de ChatGPT · primera pasada · 2026-12-08 (Claude)

Alcance: lectura completa del catálogo y comprobaciones puntuales. No es la investigación del
frente C; esa se hará cuando el inventario y el primer flujo digan qué categorías importan.

## 1. Problemas de enfoque
1. **Sesgo hacia servidores.** Paperless-ngx, Mayan, Docspell, Teedy, Nextcloud, OpenSearch,
   Home Assistant, Appsmith, Budibase, n8n, Windmill, Gotenberg y ONLYOFFICE suelen requerir un
   servicio permanente (a menudo Docker). Choca con: un solo usuario, Windows, "no imponer Docker,
   NAS ni servidor" (§4.8). Se evalúan solo si el diagnóstico lo justifica. [PROPUESTA]
2. **Faltan las soluciones nativas que Diego ya tiene pagadas o incluidas**: índice de búsqueda de
   Windows, controles de contenido y combinación de correspondencia de Word, Power Query y tablas de
   Excel, Power Automate para escritorio. El prompt pide considerarlas (§5.C). [PROPUESTA, por verificar ediciones y licencias]
3. **Falta la línea jurídica de fuentes oficiales** (no software): normativa de contratación de ESE,
   datos personales y archivo. Ver §4. [PROPUESTA]
4. **Mezcla de niveles**: SQLite, Pandas o pytest (piezas de construcción) junto a productos
   completos. Conviene separar "producto para Diego" de "pieza para Codex". [PROPUESTA]

## 2. Señales de licencia o costo que obligan a cuidado (por confirmar en el frente C)
| Candidato | Señal | Fuente / estado |
|---|---|---|
| n8n | Sustainable Use License: código disponible, no licencia libre aprobada por OSI | [docs n8n](https://docs.n8n.io/n8n-community-license/sustainable-use-license) · VERIFICADO que existe esa licencia |
| Stirling-PDF | Tiene ofertas pagas y cambios de licencia por usuarios | [docs Paid Offerings](https://docs.stirlingpdf.com/Paid-Offerings/), [foro Cloudron](https://forum.cloudron.io/topic/14224/stirlingpdf-license-user-limit-changes) · PENDIENTE detalle |
| Marker | Código GPL y pesos de modelo con condiciones comerciales propias | [PyPI](https://pypi.org/project/marker-pdf/) · PENDIENTE detalle |
| PyMuPDF, Ultralytics | AGPL (obligaciones al redistribuir) o licencia comercial | Conocimiento previo · PENDIENTE |
| Docxtemplater | Módulos pagos (lo dice el propio catálogo) | PENDIENTE |
| Everything | Gratuito, no libre (lo dice el catálogo) | PENDIENTE |
| Docspell, Teedy, File Browser | Dudas de mantenimiento | PENDIENTE |

## 3. Riesgos técnicos del encargo que el catálogo no cubre
- **Excel con macros:** para leer macros sin ejecutarlas hace falta un lector de archivos OLE
  (p. ej. oletools/olevba) o abrir el editor VBA con macros deshabilitadas. Instalar está prohibido en
  etapa 1, así que E02 empezará con lo que se puede leer sin instalar nada (un .xlsx/.xlsm es un zip
  con XML) y dejará las macros como paso aparte que Diego autorice. [PROPUESTA]
- **Fidelidad DOCX:** las librerías que reescriben el documento pueden alterar membretes, campos o
  numeraciones. Candidatos a comparar después: Open XML SDK, docxtpl, automatización de Word
  instalado, controles de contenido nativos. [HIPÓTESIS]
- **Firmas:** detectar un espacio de firma vacío (visión) es otro problema que validar una firma
  digital (pyHanko). El catálogo ya lo distingue; se mantiene. [VERIFICADO en catálogo]

## 4. Fuentes jurídicas a añadir (verificar texto y vigencia antes de usarlas)
- Ley 100 de 1993, art. 195 num. 6 (régimen de contratación de las ESE).
- Resolución 5185 de 2013 del Ministerio de Salud (lineamientos para estatutos de contratación de ESE).
- Ley 1150 de 2007, art. 13 (principios para entidades con régimen especial).
- Estatuto y manual de contratación de **cada** ESE con la que trabaja Diego.
- Ley 1581 de 2012 y Decreto 1074 de 2015 (datos personales); Ley 594 de 2000 (archivo);
  Ley 527 de 1999 (mensajes de datos y firmas).
Todas: [CONOCIMIENTO PREVIO, PENDIENTE DE VERIFICAR VIGENCIA Y TEXTO].
