# Encargo E11 para Codex · Respaldo de expedientes en el disco de 1 TB y limpieza del respaldo temporal en Drive

Autor: Claude · 2026-12-13 · Pedido por Diego (2026-12-13 17:59 UTC: «pasar lo del drive a la tera… y que quede limpio
el drive de eso»). Aprobado al pegarlo en Codex. Base: D-14, Evidencias/17 y 18.

## Instrucciones para Diego
1. Deja conectado el disco de 1 TB. No hace falta cerrar nada, pero no muevas archivos de tus carpetas mientras Codex copia.
2. En Codex, pega todo el bloque que empieza con «ENCARGO E11» y envíalo. Puede tardar entre 20 y 60 minutos.
3. Cuando termine, escribe «E11 listo».
4. Al final, para liberar de verdad el espacio de Drive, tendrás que vaciar la papelera de Drive. Codex te dirá cómo.

```text
ENCARGO E11 · RESPALDO DE EXPEDIENTES EN EL DISCO DE 1 TB Y LIMPIEZA DEL TEMPORAL EN DRIVE

Contexto: Diego conectó un disco externo de 1 TB. Ayer (E10) se copió C:\Users\ASUS\Documents\Contratos 2026 a
H:\Mi unidad\Respaldo-temporal-expedientes\ (Google Drive) como respaldo TEMPORAL. Ahora el respaldo va al disco
externo y el temporal de Drive se elimina para liberar espacio. Claude revisará tu informe.

REGLAS
1. La fuente de la copia son las carpetas ORIGINALES en C:, no la copia de Drive.
2. En C: solo lectura. No muevas, renombres ni borres nada en C:.
3. En el disco externo solo escribes dentro de la carpeta  <DISCO>:\Respaldo-Diego\ . No formatees ni cambies nada más.
4. La ÚNICA eliminación permitida es la carpeta exacta  H:\Mi unidad\Respaldo-temporal-expedientes\  y solo en el
   paso 5, cuando la verificación del paso 4 haya salido perfecta. No borres nada más en H: (en especial
   Respaldos-Codex y Prototipo clinica se quedan).
5. Sin copias de contenido de documentos en el informe: nombres de expedientes como [DATO].
6. Si algo no cuadra, detente antes de borrar y anótalo.

PASOS
1. IDENTIFICAR EL DISCO: lista las unidades. El disco de Diego es externo/USB de ≈1 TB (931 GiB aprox.). Anota letra,
   etiqueta, sistema de archivos y espacio libre. Si hay más de una unidad que encaje, o ninguna, DETENTE y pregunta
   a Diego cuál es. Si el sistema de archivos es FAT32, detente y avisa (no admite archivos de más de 4 GB).
2. COPIAR con robocopy, sin /MIR ni /PURGE, con /E /COPY:DAT /DCOPY:T /R:1 /W:1 /XJ /NP y log:
   a) C:\Users\ASUS\Documents\Contratos 2026        ->  <DISCO>:\Respaldo-Diego\Contratos 2026\
   b) C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS    ->  <DISCO>:\Respaldo-Diego\PORTERO_DOCUMENTOS\
   Excluye solo archivos de bloqueo de Office (~$*). Guarda los logs en
   C:\Users\ASUS\Documents\Codex\ecosistema-informes\E11\.
3. Si Excel tiene abierto el Prototipo y robocopy no puede copiarlo, anótalo, pide a Diego que cierre Excel y
   repite solo ese archivo.
4. VERIFICAR COMPLETO (no muestra): para cada una de las dos carpetas, compara origen y destino: cantidad de archivos,
   bytes totales, lista de rutas relativas y SHA-256 de TODOS los archivos. Se permite que falten solo archivos de
   sistema desktop.ini/Thumbs.db y bloqueos ~$*; cualquier otra diferencia = verificación fallida.
5. SOLO SI EL PASO 4 SALIÓ PERFECTO EN LAS DOS CARPETAS: elimina H:\Mi unidad\Respaldo-temporal-expedientes\
   (comprueba la ruta exacta antes de borrar). Comprueba después que ya no existe y anota el espacio libre de H:
   antes y después. Si el paso 4 falló, NO borres nada y explica qué falló.
6. RESPALDO CON UN CLIC (para el futuro): crea en  <DISCO>:\Respaldo-Diego\ACTUALIZAR RESPALDO.bat  que repita los
   dos robocopy del paso 2 (mismas opciones, sin /MIR ni /PURGE, para que nunca borre nada del disco) y al final
   muestre "Respaldo actualizado" con fecha y hora, y deje un log con fecha en <DISCO>:\Respaldo-Diego\logs\.
   Pruébalo una vez: debe terminar casi sin copiar nada. Y un LEEME.txt de 5 líneas en sencillo: qué hay en el disco
   y que se actualiza con doble clic al .bat.

ENTREGA
- C:\Users\ASUS\Documents\Codex\ecosistema-informes\E11\INFORME_E11.md: disco identificado, totales de origen y destino,
  resultado de la verificación completa, si se borró el temporal de Drive, espacio de H: antes y después, prueba del .bat.
- Al final del chat, en 5 líneas: copia completa (sí/no), verificación completa (sí/no), temporal de Drive borrado
  (sí/no), .bat probado (sí/no) y este aviso para Diego: "Para liberar el espacio en Drive, entra a
  drive.google.com > Papelera, busca Respaldo-temporal-expedientes y elige Eliminar definitivamente."
```

## Después
E12 · Limpieza del Centro (D-15): retirar SECUENCIADOR del catálogo sin borrarlo, quitar los accesos viejos (Inicio y
`Codex\2026-07-22`), reubicar PORTERO en `Documentos\Codex\PORTERO` y ubicar el libro 2027.
