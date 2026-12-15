# 30 · Primera tanda real de informes con NOMBRES 2.4.0 y ajuste E16

2026-12-15 · Claude, solo lectura en Informes ultimos (19 PDF: informes\<cuenta>\ e informes\final\7\).

- Regla probada con los 19 archivos reales: 18 bien (InfomeAct, INFORMEACT, «314- InformeAct - 07», «-010», «CP TC 031-2026»,
  «CP-TC-009»). Falla: informes\final\7\392-InformeAct-final.pdf → «392-InformeAct-07.pdf», porque RENOMBRAR toma solo la
  carpeta inmediata. ARCHIVAR toma la primera carpeta bajo la elegida: bien si se elige «informes», mal si se elige
  «Informes ultimos» (todo quedaría REVISAR).
- Diego [DICHO]: dentro de final pone el número de cuenta final, solo para su orden y autoauditoría en SIA; no incide en el
  nombre. Quiere conservar esa estructura y pausó la tanda hasta tener el arreglo.
- Los 18 contratos tienen su carpeta en Contratos 2026 (índice real).
- Núcleo: grupo_informe_desde_ruta(ruta, raiz): si alguna carpeta bajo la raíz es FINAL o ACTAS, manda; si no, la inmediata.
  112 pruebas. Encargo E16 (NOMBRES 2.4.1) con prueba sobre copia de esta misma tanda.
- Lección: el muestreo de E15 usó lo ya archivado (sin la estructura final\<cuenta>). Ver la carpeta de trabajo real
  antes de programar, no solo el destino.

## E16 revisado OK (2026-12-15 20:30 UTC)
NOMBRES 2.4.1 desde el Centro anclado; sobre copia de la tanda real: 19 propuestas correctas (392-InformeAct-Final y
392-ActaLiq-Final incluidas), 12 renombres (7 ya estaban bien), vista previa de archivar 19 listos / 0 revisar eligiendo
«Informes ultimos» o «informes», mismos destinos; originales intactos (SHA-256; Informes ultimos real con sus 19 PDF).
404 pruebas, MIMI-OS main 788a13c, etiqueta nombres-v2.4.1. Diego retoma la tanda.
- Para una próxima versión (no urgente): COMPRIMIR no recorre subcarpetas (compresion_pdf.py usa iterdir); con la
  estructura de informes por cuenta, Diego debe elegir cada carpeta. Manual de informes lo advierte.
- 2026-12-15 22:56 UTC · Tanda real de informes hecha con NOMBRES 2.4.1: Diego tardó «la mitad de lo normal». Tiene observaciones (pendiente que las envíe).

## Observaciones de Diego tras la tanda real (2026-12-15 22:56) y E17
Confirmado por Diego («sí», 22:58): (2) COMPRIMIR con subcarpetas; (3) PARA SIA ordenada por carpeta de cuenta 1, 2… 11,
FINAL y dentro por contrato, cuenta numérica, resumen de enlaces por carpeta; (4) un solo enlace SIA por contrato en cada
carpeta (acta + informe final, o Parte1 + Parte2). Verificado en el código: excel_archivo.filas_sia ordena por contrato y
cuenta texto; crear_enlaces_sia hace un vínculo por documento. Encargo E17 (NOMBRES 2.4.2). (1) Revisión de firmas con
detección de trazo: etapa siguiente aparte (hilo 4 del plan), no va en este ajuste.
