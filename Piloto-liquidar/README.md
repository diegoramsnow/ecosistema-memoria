# LIQUIDAR · núcleo 0.1.0

Propone, para cada contrato con acta de liquidación en su carpeta y aún no LIQUIDADO en el Prototipo, la **fecha del
acta** (aaaa/mm/dd) y el **valor ejecutado** (total − saldo por ejecutar) para cargarlos en SIA Observa.
Diseño: `Evidencias/25`. Medición: `Evidencias/26`. Sin IA, sin internet; no modifica ningún archivo de entrada.

## Piezas
- `lector.py`: recibe el **texto** del acta (OCR hecho por Tesseract en Windows) y lee formato (mutuo acuerdo o
  terminación anticipada), fecha (vota entre las 3-4 frases donde va; acepta texto y sellos legibles), saldo y total.
- `nucleo.py`: `buscar_actas(raiz)`, `leer_prototipo(copia)`, `leer_informe_sia(informe extendido)`, `pendientes`,
  `proponer` (LISTO o CONFIRMAR con notas), `confirmar` (lo que Diego acepta o escribe en el visor), `exportar`
  (hojas PARA SIA y CONTROL).

## Reglas
- Valor total = VALOR INICIAL + ADICIONES del informe SIA (si no está, VALOR ACTUAL del Prototipo).
- Saldo = el que lee el acta; si no lo lee: lo LIBERADO en SIA; si no hay liberación y es mutuo acuerdo: 0.
  Si el acta y la liberación de SIA no coinciden, se marca.
- Fecha descartada si es futura o muy anterior a la terminación. LISTO solo con fecha leída 2+ veces y saldo seguro.
- SIA: fecha `aaaa/mm/dd`; valor ×100 (2.000.000 → `200000000`).

## Pruebas
`python -m pytest pruebas` (24, solo datos inventados).
