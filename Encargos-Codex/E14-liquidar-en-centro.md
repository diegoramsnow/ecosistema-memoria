# Encargo E14 para Codex · LIQUIDAR (lector de actas + visor) en el Centro

Autor: Claude · 2026-12-14 · Aprobado por Diego (tarjetas «Liquidaciones de fin de año» y «Sí, con lector y visor»).
Núcleo programado y medido por Claude (Evidencias/25 y 26, 24 pruebas).

## Instrucciones para Diego
1. Descarga `entrada_liquidar.zip` (adjunto en el chat) y descomprímelo dentro de
   `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Debe quedar la carpeta `entrada_claude\liquidar`.
2. Descarga de SIA Observa el **Informe de contratos extendido** de hoy y guárdalo, como siempre, en
   `Contratos 2026\Egresos en proceso\Informes SIA`.
3. Cierra el Centro y Excel. En Codex pega el bloque que empieza con «ENCARGO E14» y envíalo.
4. Cuando termine, escribe aquí «E14 listo».

```text
ENCARGO E14 · LIQUIDAR: LECTOR DE ACTAS + VISOR, TARJETA EN EL CENTRO

Contexto: Claude programó y probó el núcleo (entrada_claude\liquidar: léelo entero, README.md, liquidar\lector.py y
liquidar\nucleo.py). Tu trabajo: instalar el lector de texto, hacer la ventana con el visor, meterla al Centro y
probarla de verdad. No cambies las reglas del núcleo; si hallas un error, corrígelo con una prueba nueva y explícalo.
Lee AGENTS.md de MIMI-OS. Diego autorizó descargar herramientas gratuitas. Sin IA y sin internet en el programa.
Informe en C:\Users\ASUS\Documents\Codex\ecosistema-informes\E14\INFORME_E14.md con capturas.

1. RESPALDO: commit limpio en MIMI-OS; copia de los dos catalogo_apps.json y del exe del Centro en
   Documents\Codex\_cuarentena\E14\.
2. LECTOR: instala Tesseract OCR para Windows (versión de UB Mannheim, código abierto) con el idioma español
   (spa.traineddata). Comprueba «tesseract --list-langs». Para pasar PDF a imagen usa pypdfium2 (300 ppp, gris).
3. MÓDULO apps\liquidar con el núcleo y sus 24 pruebas (deben pasar). Agrega:
   - OCR de cada acta en segundo plano (tesseract -l spa --psm 6), con barra de progreso. Guarda el texto en caché
     por huella SHA-256 del PDF en MIMI-OS\salidas\liquidar\cache (nunca en git) para que la segunda vez sea inmediata.
   - Recortes para el visor: con las cajas de palabras de Tesseract (TSV) ubica la fila «SALDO … POR EJECUTAR» y las
     frases de fecha («En Girón, Santander…», «presentada el día», «numeral anterior», «se firma en el Municipio») y
     recorta una franja alrededor de cada una. Si no las encuentra, muestra la mitad inferior de la última página.
4. VENTANA «LIQUIDAR 1.0.0 · Actas de liquidación» (estilo pastel pixel de NOMBRES, RUTAS y CRUCE):
   - Tres casillas con «Elegir…» y rutas recordadas: «Carpeta de contratos» (por defecto
     C:\Users\ASUS\Documents\Contratos 2026), «Prototipo» (Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\
     Contratos 2026\Prototipo clinica\Prototipo 2026.xlsm) e «Informe SIA extendido» (proponer el más reciente de
     Contratos 2026\Egresos en proceso\Informes SIA). Leer SOLO copias temporales del Prototipo y del informe.
   - Botón «BUSCAR Y LEER ACTAS»: lista los pendientes (núcleo: pendientes) y lee sus actas. Resumen con palabras:
     «N actas pendientes · N listas · N para confirmar · N sin acta legible».
   - VISOR, un acta a la vez: a la izquierda los recortes (zoom con la rueda); a la derecha contrato, formato, valor
     total, saldo por ejecutar (editable), valor ejecutado (se recalcula), fecha del acta (editable, aaaa/mm/dd),
     notas del núcleo y estado (verde LISTO, ámbar CONFIRMAR). Teclas: Enter = aceptar y pasar al siguiente;
     Re Pág / Av Pág = anterior / siguiente. Botón «Abrir acta» abre el PDF. Casilla «Solo los que hay que
     confirmar». Contador «Confirmadas X de N». Todo se guarda solo (JSON en salidas\liquidar) para seguir después.
   - Botón «EXPORTAR PARA SIA»: salidas\liquidar\LIQUIDAR_<AAAA-MM-DD_HHMM>.xlsx (hojas PARA SIA y CONTROL del núcleo,
     solo actas confirmadas o LISTO), lo abre al terminar.
   - Revisa el código de PEGADOR y deja PARA SIA en la forma en que PEGADOR la usa (columna o fila); explica en el
     informe, en pasos, cómo pega Diego fecha y valor de cada contrato en SIA con PEGADOR.
5. CENTRO: tarjeta «LIQUIDAR · Actas de liquidación», lema «Lee las actas y prepara fecha y valor ejecutado para SIA»,
   categoría «Contratación». Compila el exe con PyInstaller (incluye lo necesario; Tesseract queda instalado aparte y
   el programa lo busca en su ruta normal, con aviso claro si falta). Recompila el Centro si hace falta: 8 tarjetas.
6. PRUEBA REAL (obligatoria): abre el Centro desde el anclado, pulsa LIQUIDAR, elige las rutas reales y pulsa BUSCAR Y
   LEER ACTAS sobre los pendientes reales. Anota cuántos hay, cuántos quedan LISTO, en cuántos leyó la fecha y el
   tiempo de lectura. Recorre el visor en 5 actas (al menos una con sello y una de terminación anticipada),
   confirma con Enter o escribiendo, exporta y abre el Excel. No entres a SIA ni toques el Prototipo, el informe ni
   las actas (comprueba sus SHA-256 antes y después). Capturas de cada paso.
7. Commit en MIMI-OS main «E14: LIQUIDAR 1.0.0 en el Centro», sin cachés, textos de actas ni resultados. Actualiza
   README del Centro, 02_CURRENT_STATE.md, 11_WORKING_MEMORY.md y 10_SESSION_LOG.md.

Prohibido: modificar el Prototipo, el informe de SIA o las actas; borrar archivos de Diego; cambiar otras tarjetas;
subir textos o imágenes de actas a internet o a git.

Al final del chat, en 6 líneas: Tesseract con español instalado (sí/no), tarjeta LIQUIDAR visible con 8 tarjetas
(sí/no), pendientes / listas / para confirmar, fechas leídas (N de N) y tiempo de lectura, cómo se pega con PEGADOR
(una línea), pruebas (número y resultado) y commit (sí/no).
```
