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
