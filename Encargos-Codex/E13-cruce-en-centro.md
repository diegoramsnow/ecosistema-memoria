# Encargo E13 para Codex · Tarjeta CRUCE en el Centro (contratos nuevos SECOP ↔ Neyla)

Autor: Claude · 2026-12-13 · Aprobado por Diego (tarjeta «¿Hago el CRUCE de contratos nuevos así?» → «Sí, así»).
Núcleo programado y probado por Claude (Evidencias/22 y 23, 27 pruebas, 98,9 % de exactitud con datos reales).

## Instrucciones para Diego
1. Descarga `entrada_cruce.zip` (te lo adjunto en el chat).
2. Descomprímelo dentro de `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Debe quedar la carpeta
   `entrada_claude\cruce` con `cruce_contratos`, `pruebas`, `README.md` y `ENCARGO_E13.md`.
3. Dentro de `entrada_claude\cruce` crea la carpeta `muestras` y copia ahí tus dos archivos de siempre:
   el export de Datos Abiertos de SECOP y la base de Neyla (los mismos que me pasaste u otros más nuevos).
4. Cierra el Centro y Excel. En Codex pega el bloque que empieza con «ENCARGO E13» y envíalo.
5. Cuando termine, escribe aquí «E13 listo».

```text
ENCARGO E13 · TARJETA CRUCE EN EL CENTRO DOCUMENTAL PIXEL

Contexto: Claude ya programó y probó el núcleo del CRUCE (entrada_claude\cruce, léelo entero: README.md y
cruce_contratos\nucleo.py). Tu trabajo es SOLO ponerle ventana, meterlo al Centro y probarlo de verdad. No cambies
las reglas del núcleo; si encuentras un error en él, corrígelo con una prueba nueva y explícalo en el informe.
Lee AGENTS.md de MIMI-OS. Sin internet ni IA en el programa. Informe en
C:\Users\ASUS\Documents\Codex\ecosistema-informes\E13\INFORME_E13.md con capturas.

1. RESPALDO: commit limpio en MIMI-OS antes de empezar. Copia de los dos catalogo_apps.json y del exe del Centro
   en C:\Users\ASUS\Documents\Codex\_cuarentena\E13\.
2. MÓDULO: copia el paquete a apps\cruce (cruce_contratos + pruebas). Corre sus pruebas: deben pasar las 27.
3. VENTANA (Tkinter, mismo estilo pastel pixel de NOMBRES y RUTAS, título «CRUCE 1.0.0 · Contratos nuevos»):
   - Tres campos con botón «Elegir…»: «Export de SECOP (Datos Abiertos)», «Base de Neyla», «Prototipo».
     Recordar las tres rutas de la última vez. Prototipo propuesto la primera vez:
     C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica\Prototipo 2026.xlsm
   - Campo «Año» (por defecto el año actual, editable).
   - Botón grande «CRUZAR». Antes de leer, copiar el Prototipo y la base de Neyla a una carpeta temporal y leer
     SOLO las copias (así funciona aunque estén abiertos en Excel y nunca se tocan los originales). Nunca ejecutar
     macros ni guardar en el Prototipo ni en la base de Neyla.
   - Guardar el resultado en C:\Users\ASUS\Documents\Codex\MIMI-OS\salidas\cruce\CRUCE_<año>_<AAAA-MM-DD_HHMM>.xlsx
     y abrirlo solo al terminar.
   - Mostrar en la ventana el resumen con palabras: «N contratos nuevos para pegar», «N cosas para revisar»,
     «N no encontrados» y los avisos. Botón «Abrir carpeta de resultados».
   - Errores (archivo equivocado, falta la hoja CONTRATOS <año>, archivo abierto o bloqueado) con aviso claro en
     español, sin cerrarse.
4. CENTRO: tarjeta nueva «CRUCE · Contratos nuevos», lema «SECOP + base de Neyla → filas para Carga_Contratos»,
   categoría «Contratación», en los dos catalogo_apps.json. Compilar el exe con PyInstaller como los demás y
   dejarlo donde el Centro lo busca. Volver a compilar el Centro si hace falta. Deben verse 7 tarjetas.
5. PRUEBA REAL EN VENTANA (obligatoria): abre el Centro desde el anclado de la barra de tareas, pulsa CRUCE, elige
   los dos archivos de entrada_claude\cruce\muestras y el Prototipo 2026 real, pulsa CRUZAR.
   Resultado esperado con las muestras que Claude usó: 1 contrato para pegar (478-2026), 4 líneas en REVISAR (todas
   de 478) y 8 no encontrados. Si Diego dejó archivos más nuevos, los números pueden cambiar: anótalos.
   Luego, sobre una COPIA del Prototipo 2026 en una carpeta temporal (nunca el original): pega la fila de
   PARA PEGAR en Carga_Contratos desde la fila 4 (pegado de valores), pulsa «Crear contratos» y comprueba en la hoja
   Contratos de la copia que el contrato quedó con UID, fechas, valor, CDP, RP, rubro y enlaces correctos. Si el
   pegado o las fechas fallan, ajusta la exportación del CRUCE (formato de celdas) y repite. Borra la copia temporal.
   Capturas de cada paso.
6. Commit en MIMI-OS main: «E13: CRUCE 1.0.0 en el Centro». Actualiza README del Centro, 02_CURRENT_STATE.md,
   11_WORKING_MEMORY.md y 10_SESSION_LOG.md.

Prohibido: tocar el Prototipo 2026 original, el Prototipo 2027 o la base de Neyla; borrar archivos de Diego;
cambiar otras tarjetas.

Al final del chat, en 5 líneas: tarjeta CRUCE visible con 7 tarjetas (sí/no), CRUZAR con las muestras dio
(nuevos / revisar / no encontrados), pegado y «Crear contratos» en la copia funcionó (sí/no), pruebas (número y
resultado), commit hecho (sí/no).
```
