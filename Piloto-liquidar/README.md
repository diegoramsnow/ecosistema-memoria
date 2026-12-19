# LIQUIDAR · núcleo 0.4.0 (E19c: centavos y cuadro ESTADO FINANCIERO)

Propone, para cada contrato con acta de liquidación en su carpeta y aún no LIQUIDADO en el Prototipo, la **fecha del
acta** (aaaa/mm/dd) y el **valor ejecutado** (total − saldo por ejecutar) para cargarlos en SIA Observa.
Diseño: `Evidencias/25`. Medición: `Evidencias/26`. Sin IA, sin internet; no modifica ningún archivo de entrada.

## Novedades 0.4.0 (E19c, 2026-12-19)
- **Centavos exactos**: todos los importes son `Decimal` con 2 decimales (`a_pesos`). Se acepta `1.234.567,89`,
  `1234567,89`, `1234567` y lo que deja el OCR (`50.654.376.67`, `9,343,615.82`): si el último separador va seguido
  de 1-2 cifras, son centavos. El informe de SIA ya no se redondea. `formato_sia_valor` da los centavos exactos
  (59.997.992,49 → `5999799249`). `miles()` muestra `,dd` solo cuando hay centavos.
- **Cuadro ESTADO FINANCIERO**: el lector lee VALOR EJECUTADO, VALOR DE LA PRESENTE ACTA y VALOR DEL CONTRATO.
  Regla de las actas (comprobada en 53 actas reales): ejecutado + valor de esta acta + saldo = total.
  - Saldo leído y el cuadro no suma → nota «no suma… revisa» (queda CONFIRMAR).
  - Saldo en blanco (formato de mutuo acuerdo; el OCR no ve el renglón) y ejecutado + esta acta = total → saldo 0
    con nota «Saldo en blanco…». Ej. 270-2026: 15.000.000 + 2.500.000 = 17.500.000 → saldo 0, ejecutado 17.500.000.
  - Suman menos que el total → no inventa saldo: propone 0 como antes y avisa «Ojo: … revisa el cuadro».
- Importes del OCR: un dígito suelto pegado detrás («$15.000.000 4») ya no se suma al número.

## Piezas
- `lector.py`: recibe el **texto** del acta (OCR hecho por Tesseract en Windows) y lee formato (mutuo acuerdo o
  terminación anticipada), fecha (vota entre las 3-4 frases donde va; acepta texto y sellos legibles), saldo y total.
- `nucleo.py`: `buscar_actas(raiz)`, `leer_prototipo(copia)`, `leer_informe_sia(informe extendido)`, `pendientes`,
  `proponer` (LISTO o CONFIRMAR con notas), `confirmar` (lo que Diego acepta o escribe en el visor), `exportar`
  (hojas PARA SIA y CONTROL). Nuevo en 0.2.0: `revisar_carpetas`, `pendientes_secop`, `diferencias`,
  `exportar_revision` / `leer_revision` (Excel de revisión con SÍ), `cambios_ya_liquidado` y `validar_cambios`.
  El núcleo no escribe en el Prototipo: entrega la lista de cambios validada; la ventana la escribe (E18).

## Reglas 0.3.0 (E19, Diego 2026-12-18)
- Columna nueva **ETAPA DE CIERRE** al final de la hoja Contratos, orden estricto: TERMINADO EN SIAO (egreso final
  cargado) → LIQUIDADO EN SIAO → CERRADO EN SECOP. Diego la puede cambiar a mano; lo que diga manda. Si está vacía,
  se usa la derivada de las columnas de antes (PLATAFORMA TERMINADO sin/con fecha, LIQUIDADO).
- Listas: pendientes SIA = etapa TERMINADO EN SIAO con acta; pendientes SECOP = etapa LIQUIDADO EN SIAO.
- El programa marca solo con autorización: hoja PONER AL DIA (primera vez), DIFERENCIAS (TERMINADO EN SIAO si hay
  egreso final), YA LIQUIDÉ EN SIA / SÍ en PENDIENTES SIA (LIQUIDADO EN SIAO + fecha), SÍ en PENDIENTES SECOP
  (CERRADO EN SECOP). La etapa solo avanza un paso; ESTADO PLATAFORMA la sigue sola (TERMINADO o LIQUIDADO).
- PARA SIA: fecha, valor ×100 y carpeta del acta (sin archivo) por contrato.

## Reglas (0.2.0, confirmadas por Diego el 2026-12-17, Evidencias/29)
- Prototipo, hoja Contratos: ESTADO JURIDICO pasa a TERMINADO cuando hay informe final y acta; ESTADO PLATAFORMA
  pasa a TERMINADO al cargar el egreso final en SIA y a LIQUIDADO al cerrar en SECOP (eso lo pone Diego a mano).
- FECHA APROBACION LIQUIDACION = fecha del acta, se escribe al liquidar en SIA (botón YA LIQUIDÉ EN SIA).
- Pendientes de liquidar en SIA = PLATAFORMA TERMINADO, sin fecha de liquidación y con acta en la carpeta.
- Pendientes de cerrar en SECOP = PLATAFORMA TERMINADO con fecha de liquidación.
- Diferencias: informe final + acta y JURIDICO ≠ TERMINADO; egreso final y PLATAFORMA aún RENDIDO; avisos sin acta
  o sin egreso final. Diego aprueba con SÍ en el Excel de revisión; `validar_cambios` nunca pone LIQUIDADO ni pisa
  una fecha distinta.
- Valor total = VALOR INICIAL + ADICIONES del informe SIA (si no está, VALOR ACTUAL del Prototipo).
- Saldo = SOLO el que lee el acta (si no lo lee y es mutuo acuerdo: 0 para confirmar). Lo LIBERADO del informe de
  SIA ya no se usa: mezcla liberaciones de presupuesto (RP menor que CDP) y antes de liquidar vale 0.
- Fecha descartada si es futura o muy anterior a la terminación. LISTO solo con fecha leída 2+ veces y saldo seguro.
- SIA: fecha `aaaa/mm/dd`; valor ×100 (2.000.000 → `200000000`).

## Pruebas
`python -m pytest pruebas` (38, solo datos inventados).
