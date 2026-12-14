# Evidencia 26 · Lector de actas de liquidación: medición con 44 actas reales

Fecha: 2026-12-14 · Claude. Lectura en el PC de Diego (máquina de Cowork, Tesseract inglés, 220 ppp); los textos
no salen del equipo ni se guardan en el repo. Muestra: 1 de cada 9 carpetas de Contratos 2026 (44 con acta).

## Confirmado por Diego (2026-12-14 00:28 UTC)
En SIA pega la **fecha del acta** (expedición, no terminación), formato año/mes/día, y el **valor ejecutado**
(total − pendiente si hubo terminación anticipada). El acta de SIA es la misma de la carpeta. Últimamente la fecha va
con **sello** y se repite en varias partes del acta.

## Resultados
- Dos formatos: GJC-FR-01 v05 «mutuo acuerdo» (36) y «terminación anticipada» v04 (8).
- Fecha leída en 32 de 44 (73 %); en 19 la leyó 2 o más veces. Las 12 sin fecha son casi todas de sello (las más
  recientes): ahí Diego la escribe viendo el recorte.
- Terminaciones anticipadas: saldo leído en 7 de 8; en 6 coincide exacto con LIBERACIONES del informe SIA, que sirve
  de respaldo y de control.
- Mutuo acuerdo: saldo 0 leído en 15; en el resto no se lee pero ninguna tiene liberación en SIA → se propone 0.
- Informe SIA: VALOR VIGENTE ya descuenta liberaciones; el total para liquidar es INICIAL + ADICIONES
  (ej. 470-2026: 4 M + 2 M de adición = 6 M; por eso SECOP mostraba 6 M en el CRUCE).
- Con las reglas actuales ≈ 19 de 44 quedan LISTO sin tocar; el resto se confirma en el visor (sobre todo la fecha).
- Hoja Egresos del Prototipo: VALOR_EGRESO en 0 en todas las filas (no sirve para calcular lo ejecutado).

## Conclusión
El lector sirve como ayuda con confirmación visual, no como fuente única. Estimado: 100 actas en ≈ 30-40 min
(antes ≈ 5 h). Se medirá en la tanda real de diciembre.
