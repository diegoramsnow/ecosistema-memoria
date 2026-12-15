# Encargo E17 para Codex · NOMBRES 2.4.2: orden de PARA SIA, un enlace por contrato y comprimir subcarpetas

Autor: Claude · 2026-12-15 · Confirmado por Diego («sí», chat del proyecto 22:58 UTC) tras su primera tanda real de
informes con 2.4.1 (tardó la mitad de lo normal). Evidencias/30. Sin zip: el cambio es solo en NOMBRES.

## Instrucciones para Diego
1. Cierra el Centro, NOMBRES y Excel.
2. En Codex pega el bloque que empieza con «ENCARGO E17» y envíalo.
3. Cuando termine, escribe aquí «E17 listo».

```text
ENCARGO E17 · NOMBRES 2.4.2: ORDEN DE PARA SIA, UN ENLACE POR CONTRATO Y COMPRIMIR CON SUBCARPETAS

Contexto: Diego usó NOMBRES 2.4.1 en una tanda real de informes. Sus carpetas: Informes ultimos\informes\<cuenta>\ (1, 2…
11) e informes\final\<cuenta>\ (acta de liquidación + informe final). Carga en SIA abriendo las carpetas en orden y
eligiendo en ENLACES cuántos vínculos abrir según los archivos de cada carpeta. Tres fallas confirmadas en el código
(apps\nombres\src\excel_archivo.py y compresion_pdf.py). Lee AGENTS.md. No cambies las reglas de nombres.
Informe en C:\Users\ASUS\Documents\Codex\ecosistema-informes\E17\INFORME_E17.md con capturas.

1. RESPALDO: commit limpio; copia del exe 2.4.1 en Documents\Codex\_cuarentena\E17\.
2. ORDEN DE PARA SIA (filas_sia): hoy ordena por contrato y guarda la cuenta como texto («10», «11», «2» al filtrar).
   - La cuenta de cada fila sale de la CARPETA (el grupo de grupo_informe_desde_ruta: «7» o «FINAL»), no del nombre.
   - Orden: carpeta numérica ascendente (1, 2… 10, 11) y FINAL al final; dentro de cada carpeta, contratos en orden
     natural (001, 009, 163… y luego CP-TC-009, CP-TC-031); dentro del contrato, el nombre.
   - En Excel, la columna CUENTA como número (FINAL como texto «FINAL») para que el filtro ordene 1, 2… 10.
3. UN ENLACE POR CONTRATO EN CADA CARPETA (crear_enlaces_sia): hoy hay un vínculo por documento, y el acta + informe final
   (o Parte1 + Parte2) abren dos veces el mismo contrato. Agrupa por (carpeta, contrato): un solo vínculo, con título que
   junte los documentos («392-InformeAct-Final.pdf + 392-ActaLiq-Final.pdf») y grupo = carpeta. Mismo orden del punto 2.
   La hoja PARA SIA sigue mostrando una fila por documento (para saber qué subir), con una columna N.º ENLACE que diga a
   qué vínculo pertenece.
4. RESUMEN POR CARPETA: en la vista previa de informes, línea visible «Enlaces SIA · Carpeta 2: 1 · Carpeta 7: 5 · FINAL: 1
   · Total: 7», y una hoja RESUMEN SIA en el Excel (CARPETA, ENLACES, DOCUMENTOS).
5. COMPRIMIR CON SUBCARPETAS (compresion_pdf.py hoy usa iterdir): casilla «Incluir subcarpetas», marcada por defecto, que
   recorre todas las subcarpetas de la elegida. La tabla muestra la carpeta de cada archivo. Las partes de un DIVIDIR
   quedan en la misma subcarpeta del original. Todo lo demás igual (Papelera, nunca fuera de la carpeta elegida).
6. Pruebas nuevas: orden 1, 2, 10, 11, FINAL; un vínculo por (carpeta, contrato) con acta + final y con Parte1 + Parte2;
   resumen por carpeta; compresión que encuentra PDF en subcarpetas y deja las partes junto al original.
7. Versión 2.4.2 visible; compila y publica en el Centro (tarjeta 03).
8. PRUEBA REAL (obligatoria), abriendo NOMBRES desde el Centro anclado, solo con copias:
   - Arma Documents\Codex\_prueba_E17\Informes ultimos\informes con carpetas 1, 2, 7, 10, 11 y final\7, y copia allí PDF
     reales de Contratos 2026\...\03_Ejecucion_y_Cuentas renombrados a su estado de descarga (por ejemplo
     «163-InformeAct-010.pdf» en 10, un informe partido en Parte1 y Parte2 en 7, y en final\7 un informe final y su acta).
     Incluye al menos un PDF de más de 3.800 KB dentro de una subcarpeta.
   - ARCHIVAR INFORMES (año 2026, raíz real Contratos 2026) solo VISTA PREVIA: captura del resumen por carpeta, de PARA SIA
     filtrada por CUENTA (debe salir 1, 2, 7, 10, 11, FINAL) y de ENLACES cargado (un vínculo por contrato y carpeta; no
     abras ninguno). NO pulses MOVER LOS LISTOS.
   - COMPRIMIR la copia de «informes» con la casilla marcada: debe encontrar el PDF de la subcarpeta. Aplica solo en la copia.
   - SHA-256 antes y después de Contratos 2026 e Informes ultimos reales: sin cambios. Al terminar, _prueba_E17 a la Papelera.
9. Commit en main «E17: NOMBRES 2.4.2 orden SIA y comprimir subcarpetas», etiqueta nombres-v2.4.2. README y memorias.

Prohibido: tocar Informes ultimos o Contratos 2026 reales, abrir SIA, borrar sin Papelera, cambiar otras tarjetas.

Al final del chat, en 5 líneas: 2.4.2 visible desde el Centro anclado (sí/no), orden de CUENTA al filtrar (como salió),
enlaces cargados en ENLACES (N) frente a documentos (N), compresión encontró el PDF en subcarpeta (sí/no y KB), pruebas y
commit.
```
