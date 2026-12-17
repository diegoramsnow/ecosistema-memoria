# Encargo E18 para Codex · LIQUIDAR 1.1.0: pendientes de SIA y de SECOP, revisión y marcado del Prototipo

Autor: Claude · 2026-12-17. Paso confirmado por Diego el 2026-12-17 (hilo "Ajustar LIQUIDAR con la carpeta FINAL",
Evidencias/29). Diego autorizó que el programa escriba en el Prototipo, solo lo que él apruebe, con respaldo antes.
Núcleo 0.2.0 programado y probado por Claude (31 pruebas).

## Instrucciones para Diego
1. Descarga `entrada_liquidar_1.1.0.zip` (adjunto en el chat) y descomprímelo en
   `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Si pregunta, reemplaza la carpeta `liquidar`.
2. Cierra el Centro y Excel.
3. En Codex pega el bloque que empieza con «ENCARGO E18» y envíalo.
4. Cuando termine, escribe aquí «E18 listo».

```text
ENCARGO E18 · LIQUIDAR 1.1.0: PENDIENTES DE SIA Y DE SECOP, REVISIÓN Y MARCADO DEL PROTOTIPO

Contexto: lee entrada_claude\liquidar\README.md y liquidar\nucleo.py (versión 0.2.0). Lee AGENTS.md de MIMI-OS.
Reglas que confirmó Diego (no las cambies):
- ESTADO PLATAFORMA = TERMINADO cuando cargó el egreso final en SIA; pasa a LIQUIDADO cuando cierra en SECOP (eso lo
  pone Diego a mano, el programa NUNCA escribe LIQUIDADO).
- FECHA APROBACION LIQUIDACION (hoja Contratos) = fecha del acta, se escribe cuando Diego ya liquidó en SIA.
- Pendientes de liquidar en SIA = PLATAFORMA TERMINADO, sin esa fecha y con acta en la carpeta del contrato.
- Pendientes de cerrar en SECOP = PLATAFORMA TERMINADO con esa fecha.
- Lo liberado del informe de SIA ya no se usa para nada (mezcla liberaciones de presupuesto).
Informe en C:\Users\ASUS\Documents\Codex\ecosistema-informes\E18\INFORME_E18.md con capturas.

1. RESPALDO: commit limpio en MIMI-OS; copia del exe de LIQUIDAR y de los catalogo_apps.json en
   Documents\Codex\_cuarentena\E18\.
2. NÚCLEO: reemplaza en apps\liquidar los archivos liquidar\nucleo.py, liquidar\__init__.py y pruebas\test_liquidar.py
   por los de entrada_claude\liquidar (lector.py no cambia). Ajusta servicio, excel, ventana y sus pruebas a la nueva
   regla de pendientes y quita toda mención de «liberado» en notas, visor y Excel. Todas las pruebas deben pasar.
3. VENTANA «LIQUIDAR 1.1.0»:
   a) BUSCAR Y LEER ACTAS: lee también ESTADO JURIDICO, FECHA APROBACION LIQUIDACION y la fila (núcleo) y revisa las
      carpetas con revisar_carpetas. Resumen: «N pendientes de liquidar en SIA · N listas · N para confirmar ·
      N pendientes de cerrar en SECOP · N diferencias». El visor solo recorre los pendientes de liquidar.
   b) EXPORTAR PARA SIA: igual que hoy. Guarda en el estado (JSON) qué contratos y fechas salieron en la última
      exportación.
   c) Botón nuevo «YA LIQUIDÉ EN SIA»: toma la última exportación (cambios_ya_liquidado), muestra la lista
      («Se pondrá la fecha de liquidación a N contratos en el Prototipo: 229-2026 2026/10/14, …. ¿Ya los liquidaste
      en SIA?») y, si Diego acepta, escribe con el paso 4.
   d) Botón nuevo «REVISAR PROTOTIPO»: exportar_revision a salidas\liquidar\REVISION_<AAAA-MM-DD_HHMM>.xlsx y lo abre.
      Usa como «FECHA DEL ACTA» la confirmada en el visor o la leída.
   e) Botón nuevo «MARCAR LO APROBADO»: propone el REVISION más reciente (con «Elegir…»), leer_revision y
      validar_cambios, muestra «N cambios: …» y los avisos, y si Diego acepta escribe con el paso 4.
   Después de escribir, vuelve a leer y actualiza las listas solo.
4. ESCRITURA EN EL PROTOTIPO (una sola función, la usan c y e):
   - Solo con la lista validada del núcleo y solo las columnas ESTADO JURIDICO, ESTADO PLATAFORMA (valor TERMINADO)
     y FECHA APROBACION LIQUIDACION (fecha real de Excel, con el formato que ya tenga la columna).
   - Si el libro está abierto en Excel, no escribe: «Cierra el Prototipo en Excel y vuelve a pulsar». (Ojo: hay un
     «~$Prototipo 2026.xlsm» viejo del 2 de enero que NO significa que esté abierto; no lo borres.)
   - Antes: copia en «Prototipo clinica\Respaldo\Prototipo 2026_antes_LIQUIDAR_<AAAA-MM-DD_HHMM>.xlsm» y comprueba
     su SHA-256.
   - Escribe con Excel por COM (pywin32), invisible, sin ejecutar macros (AutomationSecurity = 3), EnableEvents y
     DisplayAlerts apagados y DefaultWebOptions.UpdateLinksOnSave = False mientras guarda (en E10 Excel acortó rutas
     de vínculos al guardar; aquí no debe pasar). Busca cada contrato por ID CONTRATO y la columna por su título;
     antes de escribir comprueba que la celda sigue diciendo lo que leyó el núcleo. No uses openpyxl para guardar
     el .xlsm. Restaura las opciones de Excel al terminar.
   - Después: vuelve a leer una copia y comprueba que cambiaron solo esas celdas (compara todos los valores y los
     vínculos de la hoja Contratos y el número de filas de las demás hojas). Si algo no cuadra, restaura el respaldo
     solo y avisa.
   - Registra cada cambio en salidas\liquidar\cambios_prototipo.csv (fecha y hora, contrato, columna, antes,
     después, origen, respaldo).
5. CENTRO: sube la tarjeta a 1.1.0 (lema: «Pendientes de liquidar en SIA y de cerrar en SECOP»). Compila el exe y
   publícalo.
6. PRUEBA REAL (obligatoria), desde el anclado del Centro:
   - Con el Prototipo REAL solo lectura: BUSCAR Y LEER ACTAS y REVISAR PROTOTIPO. Anota los números del resumen.
     Lo esperado con los datos del 17-dic: unos 49 pendientes de liquidar en SIA, 0 de SECOP y, en diferencias,
     22 contratos para ESTADO JURIDICO, 392-2026 y 468-2026 para ESTADO PLATAFORMA, y avisos como el 366-2026.
     Explica cualquier diferencia con esos números.
   - TODA prueba de escritura sobre una COPIA: copia el Prototipo a Documents\Codex\_tmp_claude_no_usar\E18\
     «Prototipo PRUEBA.xlsm», elígela en la casilla Prototipo y prueba: YA LIQUIDÉ EN SIA con 2 contratos,
     MARCAR LO APROBADO con 2 SÍ de DIFERENCIAS y 1 SÍ sin fecha (debe avisar), y el caso «libro abierto»
     (abre la copia en Excel y comprueba que se niega). Comprueba con la copia que solo cambiaron esas celdas,
     que las macros siguen (abre la copia y mira el editor VBA sin ejecutar nada) y que los vínculos no cambiaron.
   - SHA-256 del Prototipo real, las actas y el informe de SIA antes y después: deben ser iguales.
   - Al terminar, deja la casilla Prototipo con la ruta real y borra el estado de prueba (no la caché de textos).
7. Commit en MIMI-OS main «E18: LIQUIDAR 1.1.0», sin cachés, textos de actas, copias del Prototipo ni resultados.
   Actualiza README del módulo, 02_CURRENT_STATE.md, 11_WORKING_MEMORY.md y 10_SESSION_LOG.md.

Prohibido: modificar el Prototipo real, el informe de SIA o las actas durante la prueba; escribir LIQUIDADO;
borrar archivos de Diego; cambiar otras tarjetas; subir datos a internet o a git.

Al final del chat, en 6 líneas: LIQUIDAR 1.1.0 visible (sí/no); números del resumen con el Prototipo real; escritura
probada en la copia (sí/no, y que solo cambiaron esas celdas); «libro abierto» bloqueado (sí/no); SHA del Prototipo
real igual (sí/no); pruebas (número y resultado) y commit.
```
