# Encargo E06 para Codex · PARTIR con descargas numeradas, ORGANIZAR Y ARCHIVAR y NOMBRES 2.3.0 definitivo

Autor: Claude. Aprobado por Diego el 2026-12-10 (al pegar este encargo).
Referencia: repo ecosistema-memoria, `Encargos-Codex/E04`, `E05`, `Evidencias/07-flujo-egresos.md`.

## Resultado de la prueba real (2026-12-10)
Diego usó NOMBRES 2.3.0-prueba con su tanda real 26-02433 a 26-02456: 24 de 24 con nombre correcto,
0 REVISAR, CONTROL sin incidencias. Ejecutó el lote. Lo único que falló fue **PARTIR DESCARGAS**:
Diego no guardó las descargas con el nombre largo del plan (lo encuentra incómodo) y terminó partiendo a
mano. Prefiere numerarlas 1, 2, 3 en el orden del plan.

## Regla obligatoria de este encargo
Antes de informar, abrir el Centro Documental como lo abre Diego (acceso anclado), pulsar la tarjeta
NOMBRES y recorrer la "Prueba real en ventana" (paso 7) con datos ficticios y capturas. No basta con pytest.

## Pasos
0. Leer `AGENTS.md`. **Respaldo** en `docs\archive\respaldo_antes_E06\`: ZIP de `apps\nombres` y
   `apps\centro` (sin `.venv`), copia de `catalogo_apps.json` de la entrega, de los exe de NOMBRES 2.2.0
   y NOMBRES_PRUEBA_EGRESOS, y copia de `%LOCALAPPDATA%\MIMI-OS\Nombres Prueba Egresos` y de la
   configuración de NOMBRES de siempre. Trabajar en la rama `e03-egresos-gidi`.
1. **PARTIR DESCARGAS con descargas numeradas (sin unir PDF).** Decisión de Diego 2026-12-10: no quiere unir
   PDF. Guardará cada descarga de GIDI con el número de su tramo en el PLAN DE DESCARGA: «1.pdf», «2.pdf»,
   «3.pdf» (o solo «1.pdf» si hay un tramo). Cambiar así:
   - En la ventana del plan, COPIAR NOMBRE copia «1», «2»... (el número de orden del tramo), y la columna
     de nombre muestra «1.pdf», «2.pdf». `PLAN DE DESCARGA.txt` igual.
   - PARTIR toma de la raíz de la carpeta de trabajo los PDF llamados con un número («1.pdf», «2.pdf»...),
     en orden numérico, y los trata como una sola secuencia de hojas. Los comprobantes esperados son los de
     los tramos del plan en ese mismo orden (tramo 1, tramo 2...), todos (también anulados y pagos sin
     contrato). Seguir aceptando también los nombres largos de E04, por compatibilidad.
   - Faltan o sobran archivos respecto del plan (por ejemplo hay 1.pdf y 3.pdf pero no 2.pdf): no partir y
     avisar cuál falta.
   - **Hojas = egresos:** mostrar confirmación («Voy a partir 1.pdf y 2.pdf (24 hojas) en 24 archivos, del
     26-02457 al 26-02480. ¿Seguir?»). Al aceptar: una hoja por archivo («26-02457.pdf»), sin sobrescribir.
     Cuando todos los archivos se crearon bien, **enviar las descargas numeradas a la Papelera de reciclaje
     de Windows** (no borrado definitivo; usar `send2trash`, licencia BSD, agregarlo a requirements). Diego
     lo pidió así. Si algo falla a mitad, no enviar nada a la papelera y avisar.
   - **Más hojas que egresos** (rara vez un egreso trae 2 hojas): no partir, no tocar las descargas y
     avisar en sencillo: «Las descargas tienen 25 hojas y hay 24 egresos: algún egreso tiene 2 hojas.
     Revisa cuál, únelo o quita la hoja de más, y vuelve a pulsar PARTIR». Para ayudar, intentar leer con
     pypdf el texto de cada hoja y, si en alguna hoja no aparece ningún comprobante esperado (formato
     «26-0xxxx» o el número sin prefijo, según lo que traiga el PDF de GIDI), decir en qué archivo y
     número de hoja está la hoja sospechosa. Si el texto no se puede leer, solo dar el aviso general.
   - **Menos hojas que egresos:** no partir, no tocar las descargas y avisar con los dos números y el
     primer y último comprobante esperado.
   - Escribir la lógica como funciones puras en `reglas_documentales\gidi.py` (junto a
     `nombres_por_pagina`), con sus pruebas.
2. **Pruebas automáticas nuevas** (PDF ficticios con pypdf): 1.pdf solo; 1.pdf + 2.pdf + 3.pdf; falta 2.pdf;
   hojas exactas (las descargas van a la papelera; simular `send2trash` en las pruebas); una hoja de más
   (con texto de comprobante para señalar la hoja sospechosa y sin texto); una de menos; destino ya existente;
   y que los nombres largos de E04 sigan funcionando.
3. **Versión definitiva.** Quitar la etiqueta PRUEBA y el sufijo: versión `2.3.0`, título
   «NOMBRES 2.3.0». Hacer commit en `e03-egresos-gidi` y luego merge a `main` con la etiqueta git
   `nombres-v2.3.0`. Si el merge tiene conflictos, no forzar: detenerse e informar.
4. **Conservar los datos de la prueba.** La versión definitiva debe heredar lo que guardó la versión de
   prueba: preferencias y rutas (GIDI, Prototipo, Informes SIA, lotes), la anotación del último egreso
   trabajado (debe mostrar «Próximo egreso a buscar en GIDI: 26-02457») y el diario de DESHACER del
   último lote. Copiar (no mover) desde `%LOCALAPPDATA%\MIMI-OS\Nombres Prueba Egresos` y
   `.mimi_os_nombres\prueba_egresos` a las ubicaciones de la versión definitiva, solo si allí no hay un
   dato más reciente. Informar qué se copió.
5. **Barra «Procesando».** En 2.2.0 la barra seguía diciendo «Procesando» tras exportar. Comprobar si
   pasa en 2.3.0 y corregirlo si pasa.
5a. **Solo la raíz.** Con regla Egresos, PARTIR, el emparejamiento y ORGANIZAR Y ARCHIVAR solo usan los PDF
   de la raíz de la carpeta de trabajo. Los de subcarpetas (carpetas de cuenta de tandas anteriores,
   `_descargas_originales`) se ignoran, para que una tanda nueva no tome copias de la anterior.
5b. **Botón ORGANIZAR Y ARCHIVAR** (regla Egresos, activo después de EJECUTAR EXCEL VALIDADO, junto a
   PLAN DE DESCARGA y PARTIR DESCARGAS). Reemplaza lo que Diego hacía con GENERADOR + Prototipo
   (hoja Proc_Egresos) + RUTAS. Para cada PDF renombrado de la tanda, en este orden:
   a) Crear la carpeta de su cuenta dentro de Organizar (`Organizar\1`, `\2`, ... `\FINAL`), que es
      DESTINO 1. Si ya existe, usarla.
   b) **Copiar** el PDF a esa carpeta de cuenta.
   c) **Mover** el PDF original a la carpeta `03_Ejecucion_y_Cuentas` de su contrato (DESTINO 2). Es la
      misma ruta que calcula el Prototipo en Proc_Egresos, columna O («Ruta destino interno» =
      LINK CARPETA & «\03_Ejecucion_y_Cuentas»), con la carpeta del contrato en `Documentos\Contratos 2026`.
   Antes de hacer nada, mostrar un resumen para confirmar: cuántas carpetas de cuenta se crean, cuántos
   PDF se copian y cuántos se mueven, y la lista de avisos. Reglas: nunca sobrescribir (si el destino ya
   existe, no tocar ese PDF y avisar); si falta la carpeta del contrato o su `03_Ejecucion_y_Cuentas`, no
   crearla, dejar ese PDF en Organizar y avisar; PDF sin contrato o sin cuenta se quedan donde están.
   Guardar un diario para que **DESHACER ÚLTIMO LOTE** revierta también esto: la primera pulsación deshace
   ORGANIZAR Y ARCHIVAR (devuelve los movidos a Organizar, quita solo las copias que el propio programa
   creó y quita las carpetas de cuenta solo si quedaron vacías); una segunda pulsación deshace el
   renombrado, como hoy. El botón dice en su aviso qué va a deshacer. Al final, resumen: carpetas
   creadas, copiados, movidos, avisos. Lógica en funciones puras con pruebas (archivos temporales):
   caso normal, destino existente, falta la carpeta del contrato, deshacer completo.
5d. **Enlaces SECOP y SIA en el Excel.** Al exportar con regla Egresos, agregar al final de OPERACIONES las
   columnas **LINK SECOP** y **LINK SIAO** como vínculos («Abrir SECOP», «Abrir SIAO»), tomados del Prototipo
   (hoja `Contratos`, encabezados en la fila 2: «ID CONTRATO», «LINK  SECOP» con dos espacios, «LINK SIAO»;
   leer el hipervínculo de la celda o su texto si empieza por http). Solo lectura del Prototipo. Si un
   contrato no tiene enlace, dejar la celda vacía sin error. La importación ignora estas columnas.
   OPERACIONES conserva el orden de GIDI (no se reordena). Agregar una hoja nueva **PARA SECOP**, justo después
   de OPERACIONES, con COMPROBANTE GIDI, NOMBRE PROPUESTO, RUTA ACTUAL, DESTINO 2, LINK SECOP y LINK SIAO,
   ordenada primero por número de cuenta (E01, E02, ... E11, y EFINAL al final) y luego por número de
   contrato (primero los numéricos, después los CP-TC). Solo filas con nombre. La importación la ignora.
5e. **Abrir SECOP por tandas sin copiar y pegar.** Botón **ABRIR SECOP EN ENLACES** (activo después de exportar).
   NOMBRES crea en la carpeta de trabajo `ENLACES SECOP <primer> a <último>.xlsx` en el formato del módulo
   ENLACES (hoja `ENLACES` con ENLACE, TITULO, GRUPO, ESTADO, TANDA, FECHA APERTURA, VECES, DETALLE; hoja
   `CONFIG`), en el mismo orden de la hoja PARA SECOP: ENLACE = link SECOP, TITULO = «contrato cuenta ·
   comprobante», GRUPO = cuenta, ESTADO = PENDIENTE. Luego abre el exe de ENLACES de la entrega con
   `--archivo "<ruta>"` (ENLACES ya acepta ese argumento y no abre nada al arrancar). No modificar ENLACES.
   Si ENLACES no se encuentra, aviso claro con la ruta del Excel creado. Probarlo en la prueba real.
5c. **Que sea intuitivo.** En el recuadro de Egresos, poner los botones en el orden del trabajo y numerados:
   «1 PLAN DE DESCARGA», «2 PARTIR DESCARGAS», y debajo una línea de guía: «3 ESCANEAR y EXPORTAR · 4 revisar
   el Excel, IMPORTAR + VALIDAR y EJECUTAR · 5 ORGANIZAR Y ARCHIVAR». El botón «5 ORGANIZAR Y ARCHIVAR» queda
   desactivado hasta que se ejecute la tanda, con un texto que diga por qué. Todos los avisos en español
   sencillo, diciendo qué pasó y qué hacer, sin términos técnicos. Mismo estilo pastel pixel de MIMI-OS.
6. **Compilar y publicar.** Compilar NOMBRES 2.3.0 y ponerlo en el lugar del exe de NOMBRES de siempre
   dentro de `entrega\Centro Documental Pixel` (el 2.2.0 ya está respaldado). En `catalogo_apps.json`,
   la tarjeta NOMBRES abre 2.3.0 y se **retira la tarjeta NOMBRES · PRUEBA EGRESOS**. La carpeta
   `apps\nombres_prueba_egresos` se mueve a `docs\archive\nombres_prueba_egresos\` (no se borra).
7. **Prueba real en ventana** (datos ficticios en carpeta temporal, nunca en carpetas de Diego, salvo
   leer su anotación para comprobar el paso 4): abrir el Centro desde el acceso anclado; comprobar que
   solo hay una tarjeta NOMBRES; abrirla y ver «NOMBRES 2.3.0» sin etiqueta PRUEBA; con los datos reales
   de Diego, solo mirar que «Próximo egreso a buscar» diga 26-02457 (no exportar ni ejecutar nada ahí).
   Luego, con una configuración temporal y un GIDI ficticio de 24 filas nuevas de dos personas: PLAN DE
   DESCARGA; crear «1.pdf» y «2.pdf» con las hojas de cada tramo; PARTIR DESCARGAS (debe pedir confirmación,
   crear 24 archivos y mandar 1.pdf y 2.pdf a la papelera); repetir con una hoja de más (debe avisar,
   señalar la hoja y no tocar nada) y con 2.pdf faltante; ESCANEAR; EXPORTAR (comprobar que la barra no queda en «Procesando»); IMPORTAR +
   VALIDAR; EJECUTAR; ABRIR SECOP EN ENLACES (ENLACES debe abrir con el lote cargado; no
   pulsar abrir enlaces); ORGANIZAR Y ARCHIVAR (con carpetas de contrato ficticias, una sin
   `03_Ejecucion_y_Cuentas` para ver el aviso); DESHACER (todo vuelve a como estaba). Captura de cada paso. Volver a dejar la configuración real de Diego.
8. Correr todas las pruebas de NOMBRES y del Centro y `herramientas\auditar.py`. Actualizar README de
   NOMBRES (Egresos paso a paso: «une las descargas en un solo PDF, en orden, y pulsa PARTIR»),
   `02_CURRENT_STATE.md`, `11_WORKING_MEMORY.md`, `10_SESSION_LOG.md`.

## Prohibido
Escribir, renombrar, mover o ejecutar en carpetas reales de Diego, en el Prototipo 2026 o en sus originales
(durante la prueba; el botón ORGANIZAR Y ARCHIVAR lo usa Diego después).
Borrar archivos. Excepciones: DESHACER quita las copias que el propio programa creó, y PARTIR envía a la
Papelera de reciclaje las descargas ya partidas con éxito.
Cambiar el formato de importación. Internet o IA.

## Informe final (en español sencillo)
1. Qué cambió en PARTIR (y si el PDF de GIDI trae texto legible), en ORGANIZAR Y ARCHIVAR, y número de pruebas.
2. Commit, merge a main y etiqueta.
3. Qué datos de la prueba se copiaron a la versión definitiva.
4. Dónde quedó el exe y cómo se ve el Centro (captura).
5. Capturas de la prueba real (paso 7) y problemas corregidos.
6. Cómo volver atrás (qué restaurar del respaldo).
