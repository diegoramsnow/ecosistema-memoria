# 30 · Revisión de expedientes, firmas y fecha del informe final · alcance para confirmar

Inicio: 2026-12-18 · Claude, hilo "Revisar expedientes, firmas y fechas" (hilo 4 del D-11; punto 6 de D1).
Estado: **borrador para que Diego lo confirme**. Nada se programa antes.

## Qué incluye (aprobado como etapa por Diego: 2026-12-15 firmas aparte; 2026-12-18 fecha del informe final)
1. Firmas: mirar si el espacio de cada firma tiene trazo de tinta o está vacío (no autentica). Pedido de Diego del
   15-dic: "con el sistema de los sellos" (LIQUIDAR). Diferencia: LIQUIDAR lee texto; aquí se mide tinta en una zona.
2. Documentos completos por expediente: decir "no localizado" (nunca "no existe"), con reglas de NOMBRES (Ev/09 G1).
3. Fecha del informe final: constatarla y avisar si no coincide con la terminación (terminación anticipada) y si el
   acta de liquidación no lo refleja (saldo por ejecutar > 0, formato "terminación anticipada" v04, Ev/26).

## Cómo lo hace hoy (según Ev/04, Ev/10 y hilo NOMBRES; [POR CONFIRMAR])
- Contratos nuevos: descarga de SECOP nombrando con PEGADOR, divide la etapa precontractual, abre cada PDF y revisa
  firmas, fecha del acta de inicio y valores de CDP/RP; después comprime (siempre después de firmas).
- Informes: tras renombrar, abre cada informe y revisa firmas y peso. Finales (informe + acta) en final\<cuenta>.
  Si ve terminación anticipada, corrige la fecha en el Prototipo. Antes de liquidar revisa primero esas actas.

## Relacionado en otros frentes
- E19 LIQUIDAR (su hilo): ETAPA DE CIERRE; pregunta abierta "etapa 1 requiere informe final o solo acta".
- LIQUIDAR ya lee saldo, formato y fecha del acta; DIFERENCIAS ya cruza informe final + acta con ESTADO JURIDICO.
- NOMBRES ARCHIVAR ya avisa documento faltante en la tanda de contratos; COMPRIMIR va después de firmas.
- Prototipo: hoja Novedades (8 terminaciones anticipadas), FECHA TERMINACION ACTUAL.
- G1 de ChatGPT (Ev/09): prueba con 100-200 documentos clasificados a mano; peor error = dar por firmada una zona vacía.
- Mediciones pendientes: tanda de contratos nuevos (NOMBRES), CRUCE, primera tanda LIQUIDAR 1.1.0.

## Preguntas a Diego (2026-12-18)
1. Firmas: qué documentos y qué firmas en cada uno. 2. Cuándo (en la tanda o también expedientes del año).
3. Qué hace si falta una. 4. Qué fecha del informe final mira y contra qué la compara. 5. Qué hace si no coincide.
6. Lista de documentos obligatorios por tipo (directa / CP) y en qué momento revisarla.

## Respuestas de Diego (2026-12-18 01:56 UTC) [DICHO POR DIEGO]
- Revisa firmas en TODOS los documentos menos CDP y RP, de contratistas y supervisores. Algunos formatos viejos no
  traen firma del contratista. Para cada tanda nueva; después, por carpetas elegidas.
- Si falta una firma: informa para que se firme y le pasen el documento firmado (el programa solo avisa).
- Informe final: mira el HASTA del período de pago en la tabla de la primera hoja (a la derecha). Si no coincide es
  terminación anticipada; casi siempre ya lo notó al descargar, pero lo verifica ("autoauditoría").
- Etapa precontractual distinta en CP (invitación, oferta, evaluación, comité evaluador, adjudicación y selección).

## Lectura de muestra (solo leer, 392-2026 y CP-TC-016)
- Todos son escaneos (Genius Scan / HP Scan), sin texto: hace falta OCR (Tesseract, como LIQUIDAR).
- Informe final GAF-FR-01 v05, hoja 1: trae en la misma tabla FECHA DE TERMINACION, NUEVA FECHA DE TERMINACION y
  PERIODO DE PAGO DESDE/HASTA. 392: HASTA 10-12-2026 = terminación 10-12-2026 (coincide).
- Firmas del informe: última hoja supervisor + contratista; hoja de pagos con Vo.Bo. de seguridad social.
- Acta GJC-FR-01 v05: fecha de terminación, considerando 3 con el último período ejecutado, saldo pendiente; firmas
  supervisor, contratista y gerente en la última hoja.
- Expediente directa: 01 CDP, Estudios previos, RP · 02 Acta de inicio, Contrato, Designación · 03 egresos, informes,
  Final y ActaLiq. CP: además Invitación, Oferta, Evaluación, Comité evaluador, Adjudicación y selección.

## Respuestas de Diego sobre la fecha (2026-12-18 13:16 UTC) [DICHO POR DIEGO]
- Compara el HASTA del informe final con la fecha de SIA Observa (nueva fecha de terminación si la hay; si no, la de
  terminación). El Prototipo "se supone que es la correcta"; contrasta con SIA por si se digitó mal.
- Si es terminación anticipada, corrige la fecha en el formulario de la hoja Contratos para que se reduzcan los
  informes (Informes_Periodos). Puede que ya la haya corregido o no: eso quiere identificar.
- Prefiere que el programa marque según los procesos y él autorice al final.

## Medición (solo lectura, copias de Prototipo 2026.xlsm e Informe_Contratos_Extendido.xlsx, 2026-12-18)
- Informe SIA extendido: una sola FECHATERMINACION (no trae "nueva fecha"). 524 contratos en ambos.
- 83 con fecha distinta Prototipo vs SIA: 44 Prototipo antes (8 con novedad TERMINACION ANTICIPADA), 35 Prototipo
  después (probables prórrogas), 12 con el mismo día y otro mes (posible digitación, p. ej. 248-252: 11-07 vs 11-04).
- 19 de ellos siguen EN EJECUCIÓN (p. ej. 426-430: Prototipo 15-12, SIA 30-11).
- Novedades tiene solo 9 terminaciones anticipadas: corregir la fecha en el formulario no siempre deja novedad.
- Lectura de Claude [HIPÓTESIS]: el Excel de SIA conserva la fecha original; comparar contra él da muchos avisos que
  no son error. Falta saber dónde ve Diego la "nueva fecha" de SIA.

## Informe Básico de SIA (2026-12-18 16:17 UTC, enviado por Diego)
- Única columna que no trae el extendido: FECHATERMINACIONAMPLIADA (403 de 528 con dato). ESTADOCONTRATO = "Rendido"
  en los 528: no sirve para saber si está liquidado. El extendido aporta el supervisor (útil para firmas).
- Fecha SIA = ampliada, o terminación si no hay. Contra el Prototipo: 483 coinciden, 16 SIA menor (posible terminación
  anticipada sin corregir: 182, 345, CP-TC-033 en ejecución), 25 Prototipo menor. Excel entregado:
  project-files/revision-expedientes/COMPARAR_FECHAS_TERMINACION_2026-12-18.xlsx.
- 22 contratos EN EJECUCIÓN (jurídico) con PLATAFORMA TERMINADO: lo ordena ETAPA DE CIERRE (E19), no esta etapa.
- D: Diego eligió dos encargos (tarjeta 16:20): E20 = fechas (COMPARAR FECHAS + HASTA del informe final) y expediente
  completo; E21 = firmas, tras medir con 100-200 documentos reales.
- Lectura del HASTA (Tesseract eng, 200 ppp, hoja 1): 12 informes finales (400-423), 9 legibles (terminación, nueva
  fecha y HASTA), 3 para confirmar.
- Propuesta enviada (por confirmar): en el Prototipo, hojas SIA_BASICO (pegar el informe) y COMPARAR_FECHAS (listado en
  col. A + fórmulas), sin macros ni escritura de datos; Codex sobre copia con respaldo, después del E19.
## E21 · Hojas SIA_BASICO y ANTICIPADAS en el Prototipo (hecho 2026-12-18, Claude por Remote Control, a pedido de Diego)
- Diseño aprobado por Diego («procede», 16:24; «lo del prototipo hazlo tú, no Codex»). Solo fórmulas, sin macros nuevas.
- Respaldo: Prototipo clinica\Respaldo\Prototipo 2026_antes_ANTICIPADAS_2026-12-18_1127.xlsm (idéntico).
- Prueba en copia: 483 COINCIDE · 16 POSIBLE ANTICIPADA · 25 REVISAR SIA · 4 NO ESTÁ EN SIA (igual a lo esperado). Módulos VBA iguales.
- Ajustes: reconoce códigos de SIA con espacios («CP TC 017-2026»); «SIN FECHA» si falta una fecha.
- Real: SIA_BASICO con el informe del 18-dic pegado; ANTICIPADAS vacía desde A5. Uso: pegar Básico en SIA_BASICO!A1, contratos desde A5,
  leer RESULTADO; borrar lo pegado al terminar. Informe: Codex\ecosistema-informes\E21\INFORME_E21_anticipadas.md.
- Medición expediente completo (listado de 528 carpetas, solo lectura): 458 completas. Faltas: comité evaluador (25, CP), acta de
  inicio (21; en 425-437 quedó en 01 y no en 02), informe final (15), evaluación (13), EFINAL (11), acta de liquidación (9).
- Numeración: E20 ya fue la hoja Consulta. E22 = encargo Codex (HASTA del informe final + expediente completo); E23 = firmas.

## E21b · ANTICIPADAS Y ADICIONES (hecho 2026-12-18 ~17:05 UTC, Claude por Remote Control; aprobado por Diego 16:53 y 16:58)
- Diego: no usa VALOR ACTUAL ni anota adiciones en el Prototipo; solo edita la fecha de terminación. Adiciones = solo información.
- Hoja renombrada «ANTICIPADAS Y ADICIONES»; instrucciones y leyenda arriba; contratos se pegan en **A14** (recuadro «PEGA AQUÍ»).
- Resultados fecha: COINCIDE / ANTICIPADA YA CORREGIDA (ampliada < original) / PRÓRROGA YA CORREGIDA / POSIBLE ANTICIPADA / REVISAR SIA.
  Columnas de valor: inicial, adiciones y total SIA, inicial Prototipo, AVISO VALOR (CON ADICIÓN / VALOR INICIAL DISTINTO).
- Prueba en copia: 413 · 41 · 29 · 16 · 25 · 4 NO ESTÁ EN SIA; 48 CON ADICIÓN; 11 VALOR INICIAL DISTINTO. VBA 32/32 igual.
- Respaldo: Respaldo\Prototipo 2026_antes_E21b_2026-12-18_1200.xlsm. Los 51 contratos que Diego había pegado quedaron listados en
  Codex\ecosistema-informes\E21\INFORME_E21b_ya_corregidas.md (hoja vaciada).
## E21c · Enlaces en ANTICIPADAS Y ADICIONES (hecho 2026-12-18 ~17:40 UTC, Claude por Remote Control, pedido de Diego 17:29)
- Bloque ENLACES al final: ABRIR SECOP (tbContratos[LINK  SECOP]) y ABRIR CARPETA DE EJECUCIÓN (LINK CARPETA & "\03_Ejecucion_y_Cuentas").
- 485 de 528 links de SECOP pasan de 255 caracteres (límite de HYPERLINK): se usa solo la parte que identifica el contrato; el dato
  del Prototipo no cambia. Las 528 carpetas tienen 03. Conteos de E21b iguales; VBA 32/32.
- Respaldo: Respaldo\Prototipo 2026_antes_E21c_2026-12-18_1237.xlsm. Filas 2-10 (pasos y leyenda) estaban ocultas antes del cambio.

## E21d · Columnas de texto para copiar (hecho 2026-12-18 ~17:50 UTC, pedido de Diego 17:41-17:42)
- Bloque ENLACES: O ABRIR SECOP · P LINK SECOP (TEXTO, completo) · Q ABRIR CARPETA DE EJECUCIÓN · R RUTA CARPETA 03 (TEXTO).
  A-N sin mover. Copiar P o R y pegar como valores en otro programa. 528/528 textos idénticos; conteos iguales; VBA 32/32.
- Respaldo: Respaldo\Prototipo 2026_antes_E21d_2026-12-18_1244.xlsm.
