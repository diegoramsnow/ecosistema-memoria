# Encargo E19 para Codex · LIQUIDAR 1.2.0: columna ETAPA DE CIERRE y carpeta del acta para SIA

Autor: Claude · 2026-12-18. Aprobado por Diego (tarjeta «Sí, columna ETAPA DE CIERRE» y «listo» a la versión simple,
2026-12-18). Núcleo 0.3.0 programado y probado por Claude (38 pruebas). Evidencias/29.

## Instrucciones para Diego
1. Descarga `entrada_liquidar_1.2.0.zip` (adjunto) y descomprímelo en
   `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Si pregunta, reemplaza la carpeta `liquidar`.
2. Cierra el Centro y Excel (también el Prototipo).
3. En Codex pega el bloque que empieza con «ENCARGO E19» y envíalo.
4. Cuando termine, escribe aquí «E19 listo» (o pega su resumen).

```text
ENCARGO E19 · LIQUIDAR 1.2.0: COLUMNA ETAPA DE CIERRE Y CARPETA DEL ACTA PARA SIA

Contexto: lee entrada_claude\liquidar\README.md y liquidar\nucleo.py (núcleo 0.3.0). Lee AGENTS.md de MIMI-OS y tu
informe E18 (ecosistema-informes\E18). Reglas que confirmó Diego (no las cambies):
- Columna nueva «ETAPA DE CIERRE» AL FINAL de la hoja Contratos (después de «Direccion»), con lista desplegable de
  3 valores en este orden: TERMINADO EN SIAO · LIQUIDADO EN SIAO · CERRADO EN SECOP. Diego la puede cambiar a mano.
- El programa la marca solo con autorización de Diego (ya resuelto en el núcleo: validar_cambios). La etapa solo
  avanza un paso; ESTADO PLATAFORMA la sigue sola (TERMINADO o LIQUIDADO). Ahora sí se escribe LIQUIDADO, pero solo
  como consecuencia de CERRADO EN SECOP aprobado por Diego.
- PARA SIA: por cada contrato, tres datos seguidos para PEGADOR: fecha, valor ×100 y carpeta del acta sin el archivo.
Informe en C:\Users\ASUS\Documents\Codex\ecosistema-informes\E19\INFORME_E19.md con capturas.

1. RESPALDO: commit limpio en MIMI-OS; exe de LIQUIDAR y catálogos en Documents\Codex\_cuarentena\E19\.
2. NÚCLEO: reemplaza liquidar\nucleo.py, liquidar\__init__.py y pruebas\test_liquidar.py por los de
   entrada_claude\liquidar (lector.py no cambia). Ajusta servicio, excel, ventana y sus pruebas. Todas deben pasar.
3. EXCEL PARA SIA (src\excel.py, _preparar): la columna G pasa a 3 filas por contrato: Fecha, Valor y Carpeta (columna
   D del núcleo). I2 = «Copia G2:G{3n+1} y pulsa CARGAR.»; I3 = «Ctrl+Alt+V en la fecha, en el valor y en la ventana
   de subir soporte (pega la ruta y Enter).» La hoja CONTROL muestra la columna CARPETA.
4. REVISIÓN Y VENTANA:
   - El Excel de revisión trae ahora la columna amarilla «YA CERRADO EN SECOP» en PENDIENTES SECOP y, mientras la
     columna nueva no esté al día, una hoja «PONER AL DIA» (todo lo del núcleo). MARCAR LO APROBADO lee las 4 hojas.
     En PONER AL DIA agrega en la ventana de confirmación la línea «N contratos para poner al día la etapa».
   - Resumen de la ventana: «N pendientes de liquidar en SIA · N listas · N para confirmar · N pendientes de cerrar en
     SECOP · N diferencias». Sube a «LIQUIDAR 1.2.0 · Pendientes de SIA y SECOP» y la tarjeta a 1.2.0.
5. ESCRITURA (la misma función del E18, con todas sus protecciones: libro cerrado, respaldo con SHA-256, COM sin
   macros, UpdateLinksOnSave apagado, relectura y restauración si algo no cuadra, CSV):
   - Admite la columna ETAPA DE CIERRE. Si el Prototipo aún no la tiene, la crea en esa misma escritura: título
     «ETAPA DE CIERRE» en la fila de títulos, justo después de la última columna con título, con el mismo formato
     de los títulos vecinos y validación de lista con los 3 valores (sin bloquear otros textos: aviso, no error).
     Si la hoja Contratos es una tabla de Excel (ListObject), agrégala como columna de la tabla.
   - ANTES de programar esto, revisa el VBA del Prototipo (solo leer, sobre copia) y anota en el informe toda macro o
     formulario que dependa del número de columnas o de la última columna de Contratos (UsedRange, End(xlToRight),
     Resize, rangos fijos, «Crear contratos», formulario de edición). Si algo se rompería, DETENTE y explícalo en el
     informe sin crear la columna.
   - Después de escribir, comprueba en la relectura que la columna nueva existe, que su validación tiene los 3 valores
     y que el resto de la hoja no se movió.
6. PRUEBA REAL (obligatoria), desde el anclado del Centro:
   - Con el Prototipo REAL solo lectura: BUSCAR Y LEER ACTAS y REVISAR PROTOTIPO. Anota los números y cuántas filas
     trae PONER AL DIA (esperado: unos 337 CERRADO EN SECOP + unos 49 TERMINADO EN SIAO, más lo que Diego haya
     cambiado desde el 17-dic). Explica diferencias.
   - TODA escritura sobre una COPIA en Documents\Codex\_tmp_claude_no_usar\E19\«Prototipo PRUEBA.xlsm»:
     a) MARCAR LO APROBADO con 3 SÍ en PONER AL DIA: debe crear la columna, escribir las 3 etapas y ajustar PLATAFORMA
        solo si no cuadra.
     b) Exportar 2 contratos y comprobar G: fecha, valor, carpeta, fecha, valor, carpeta; pega una de las rutas en el
        cuadro «Abrir» de Windows y comprueba que abre la carpeta con el acta. YA LIQUIDÉ EN SIA con esos 2: etapa
        LIQUIDADO EN SIAO y fecha.
     c) SÍ en YA CERRADO EN SECOP para 1 de ellos: etapa CERRADO EN SECOP y PLATAFORMA LIQUIDADO.
     d) Un salto prohibido (aprobar CERRADO EN SECOP a uno que va en TERMINADO EN SIAO): debe avisar y no escribir.
     e) Cambiar a mano la etapa de un contrato en la copia y comprobar que LIQUIDAR la respeta.
     f) Abrir la copia con macros desactivadas: el editor VBA intacto; probar en la copia el formulario de edición de
        Contratos (sin guardar) para ver que sigue abriendo bien con la columna nueva.
   - SHA-256 del Prototipo real, actas e informe antes y después: iguales. Al final, casilla Prototipo con la ruta
     real y estado de prueba limpio (conserva la caché de textos). El CSV real no debe quedar con filas de prueba.
7. Commit en MIMI-OS main «E19: LIQUIDAR 1.2.0», sin cachés, textos de actas, copias del Prototipo ni resultados.
   Actualiza README del módulo, 02_CURRENT_STATE.md, 11_WORKING_MEMORY.md y 10_SESSION_LOG.md.

Prohibido: modificar el Prototipo real, el informe de SIA o las actas; borrar archivos de Diego; cambiar otras
tarjetas; subir datos a internet o a git.

Al final del chat, en 7 líneas: LIQUIDAR 1.2.0 visible (sí/no); revisión del VBA (riesgos encontrados o ninguno);
números del resumen real y filas de PONER AL DIA; columna creada en la copia con su lista (sí/no); PARA SIA con 3
datos y ruta que abre la carpeta (sí/no); salto prohibido bloqueado (sí/no); SHA real igual, pruebas y commit.
```
