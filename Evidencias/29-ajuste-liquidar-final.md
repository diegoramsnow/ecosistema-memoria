
## Respuestas de Diego y decisiones (2026-12-17, 17:35 a 18:36 UTC) [DICHO POR DIEGO]
- FINAL guarda solo la tanda del momento: carga los egresos finales en SIA, liquida enseguida y luego vacía la carpeta.
- W (ESTADO JURIDICO) = TERMINADO cuando hay informe final y acta (lo nota al descargar informes; a veces se le pasa).
- X (ESTADO PLATAFORMA) = TERMINADO al cargar el egreso final; = LIQUIDADO al cerrar en SECOP (lo sigue poniendo él).
- Lo liberado del informe SIA incluye liberaciones de presupuesto (RP < CDP); la de terminación anticipada sale del acta.
- Aprobó la forma A: fecha del acta en FECHA APROBACION LIQUIDACION al liquidar en SIA (botón YA LIQUIDÉ EN SIA).
- Aprobó el paso completo, el Excel de revisión (3 hojas) y MARCAR LO APROBADO con SÍ. Los 49 actuales los revisa él
  con la casilla YA ESTÁ LIQUIDADO EN SIA.
- Datos Abiertos SECOP (Descargas\SECOP_II_-_Contratos_Electrónicos_AAAAMMDD.xlsx): su «Estado Contrato» no coincide
  con el cierre (de 337 LIQUIDADO solo 119 «terminado»). Idea para después, no entra en E18. Duplicados: CRUCE ya avisa.

## Núcleo 0.2.0 y E18
Núcleo en Piloto-liquidar (31 pruebas). Encargo `Encargos-Codex/E18`, zip `piloto-liquidar/entrada_liquidar_1.1.0.zip`.
**Siguiente acción (Diego):** pegar E18 en Codex y avisar «E18 listo». **Luego (Claude):** revisar informe y manual.

## Revisión del informe E18 (2026-12-18) · ACEPTADO
Fuente: Codex\ecosistema-informes\E18\INFORME_E18.md (11 capturas). MIMI-OS main aaadd2d, 233 pruebas.
- Real: 49 pendientes SIA · 0 listas · 49 para confirmar (14 fechas leídas, 35 sellos por completar) · 0 SECOP ·
  25 diferencias = 22 ESTADO JURIDICO + 2 ESTADO PLATAFORMA (392, 468) + 1 aviso (366 sin EFINAL). Coincide.
- Escritura probada en copia: solo 4 celdas; HOY() recalculado (normal); 630 vínculos y 28 componentes VBA iguales;
  bloqueo con libro abierto correcto.
- Comprobado por Claude: SHA-256 del Prototipo real hoy = 4d8f19af…5f9a (igual al del informe). cambios_prototipo.csv
  real conserva 4 filas de prueba (rutas PRUEBA en _tmp): inofensivo, avisado en el manual.
Manual actualizado: Instructivos/MANUAL_LIQUIDAR_actas.md (1.1.0).
**Pendiente (Diego):** primera tanda real (marcar los 49 ya liquidados y medir tiempo).

## E19 (2026-12-18) · ETAPA DE CIERRE y carpeta para SIA [DICHO POR DIEGO, aprobado]
Diego pidió estados claros en orden estricto. Versión simple aprobada («listo», 13:55 UTC): columna nueva al final de
Contratos con TERMINADO EN SIAO → LIQUIDADO EN SIAO → CERRADO EN SECOP; la puede cambiar a mano; el programa la marca
con su autorización y mantiene ESTADO PLATAFORMA. PARA SIA con fecha, valor ×100 y carpeta del acta. Núcleo 0.3.0
(38 pruebas), encargo E19, zip entrada_liquidar_1.2.0.zip.

## Revisión E19 + E19b (2026-12-18 19:10 UTC) · ACEPTADO
Fuente: Codex\ecosistema-informes\E19\INFORME_E19.md (≈50 capturas). LIQUIDAR 1.2.0 publicado, MIMI-OS main d827b3a, 260 pruebas.
- Real: 49 SIA · 0 listas · 49 confirmar · 2 SECOP (392, 468) · 33 diferencias (22 ESTADO JURIDICO + 11 avisos sin EFINAL) · 388 PONER AL DIA (337 CERRADO, 49 TERMINADO, 2 LIQUIDADO).
- Pruebas a–f en copia nueva del Prototipo actual (14 hojas, 32 componentes VBA): AL creada con lista de 3 opciones al reabrir; Consulta, SIA_BASICO y ANTICIPADAS intactas (valores, fórmulas, enlaces, estilos); salto bloqueado; cambio manual leído; formulario de edición abre.
- Comprobado por Claude: SHA-256 del Prototipo real = 94e6ffca…2861 (igual al inicio), tbContratos A2:AK530 sin ETAPA; cambios_prototipo.csv real con solo las 2 filas reales (392, 468); git limpio salvo finales de línea.
- Observación sin efecto: falta Centro Documental Pixel.lnk dentro de la carpeta de entrega (ya faltaba); el anclado de la barra funciona.
Manuales actualizados a 1.2.0: Instructivos/MANUAL_LIQUIDAR_actas.md y MANUAL_EGRESOS_FINALES_liquidar.md.
**Siguiente (Diego):** primera puesta al día (PONER AL DIA, 388 SÍ) y luego tanda real con tiempo medido.
