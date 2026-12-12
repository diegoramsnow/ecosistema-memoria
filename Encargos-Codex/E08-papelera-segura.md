# Encargo E08 para Codex · Papelera segura en PARTIR DESCARGAS (NOMBRES 2.3.2)

Autor: Claude. Aprobado por Diego el 2026-12-11 (al pegar este encargo).
Referencia: repo ecosistema-memoria, `Encargos-Codex/E07`. Partir de `main` (ca7a732, etiqueta `nombres-v2.3.1`).
Rama nueva `e08-papelera-segura`.

## Problema
En la prueba de E07, al terminar PARTIR, Windows mostró un cuadro ofreciendo **borrar permanentemente** las
descargas numeradas. Causa probable: `apps\nombres\src\papelera_windows.py` usa `FOF_WANTNUKEWARNING`, que
hace que Windows pregunte si quiere borrar para siempre cuando no puede reciclar. Diego no quiere que eso
pueda pasar nunca: si un archivo no se puede reciclar, se queda en la carpeta y NOMBRES avisa.

## Regla obligatoria de este encargo
Antes de informar, abrir el Centro Documental desde el acceso anclado, pulsar NOMBRES y hacer la prueba del
paso 4 con datos ficticios y capturas. No basta con pytest.

## Pasos
0. Leer `AGENTS.md`. Respaldo en `docs\archive\respaldo_antes_E08\` (ZIP de `apps\nombres` sin `.venv` y copia
   del exe publicado).
1. **Averiguar la causa** en la prueba de E07: por qué Windows no pudo reciclar (unidad, carpeta temporal,
   Papelera desactivada o llena, tamaño) y anotarlo en el informe.
2. **Nunca ofrecer ni hacer borrado permanente:**
   - Quitar `FOF_WANTNUKEWARNING`. Ningún cuadro de Windows debe aparecer durante el envío a la Papelera.
   - Usar un `IFileOperationProgressSink` (o equivalente) y, en `PreDeleteItem`, cancelar con `E_ABORT` todo
     elemento cuyo `dwFlags` no incluya `TSF_DELETE_RECYCLE_IF_POSSIBLE` (es decir, que Windows iba a borrar
     sin reciclar). Mantener la comprobación final de que los archivos ya no existen.
   - Si Send2Trash está instalado, verificar que no pueda caer en borrado permanente; si no hay garantía,
     usar solo la vía nativa con la protección anterior.
3. **Si no se puede reciclar:** PARTIR igual deja creados los PDF por comprobante (eso ya salió bien), deja
   `1.pdf`, `2.pdf`... **en la carpeta, intactos**, y avisa en sencillo: «Ya partí las descargas. Windows no
   pudo enviar 1.pdf y 2.pdf a la Papelera; quedaron en la carpeta. Bórralos tú cuando quieras.». Los
   numerados que quedan no deben confundir el siguiente paso: ESCANEAR/EXPORTAR los ignora en la tanda y,
   si se vuelve a pulsar PARTIR, avisa que ya están partidos (no vuelve a crear ni duplica).
4. **Prueba real en ventana** (datos ficticios en carpeta temporal): desde el Centro anclado, NOMBRES,
   plan de 2 tramos, 1.pdf y 2.pdf, PARTIR:
   a) en una carpeta donde la Papelera funcione: van a la Papelera sin ningún cuadro de Windows;
   b) en una situación donde no se pueda reciclar (por ejemplo, una unidad o carpeta sin Papelera, o
      simulando el rechazo): no aparece ningún cuadro de borrado permanente, quedan 1.pdf y 2.pdf intactos
      y sale el aviso; luego ESCANEAR y EXPORTAR funcionan normal y un segundo PARTIR no duplica.
   Captura de cada paso. Si en algún momento aparece un cuadro de Windows, **pulsar Cancelar o No**, nunca Sí.
5. **Excel que no se abre solo.** En la prueba de E07 la apertura automática de Excel dio el error 1753.
   Comprobar que, si Excel no se abre, NOMBRES no se cuelga y muestra la ruta del Excel con un botón
   «Abrir carpeta». No cambiar nada más de la exportación.
6. Pruebas automáticas nuevas (simular reciclaje aceptado, rechazado y cancelado; segundo PARTIR). Todas las
   pruebas de NOMBRES y del Centro y `herramientas\auditar.py`. Versión `2.3.2`, título «NOMBRES 2.3.2».
   Compilar y reemplazar el exe publicado (el anterior queda en el respaldo). Actualizar README,
   `02_CURRENT_STATE.md`, `11_WORKING_MEMORY.md`, `10_SESSION_LOG.md`.
7. **Git (Diego lo autoriza con este encargo):** commit en `e08-papelera-segura` «E08: papelera segura en
   PARTIR», merge a `main` sin forzar (si hay conflictos, detenerse e informar), etiqueta local
   `nombres-v2.3.2`. Sin ejecutables ni datos de prueba en el commit. Sin push. No borrar ramas.

## Prohibido
Borrado permanente de cualquier archivo. Escribir, renombrar o mover en carpetas reales de Diego, en el
Prototipo 2026 o en sus originales. Internet o IA.

## Informe final (en español sencillo)
1. Causa del cuadro de borrado permanente. 2. Qué cambió. 3. Número de pruebas. 4. Capturas de 4a y 4b.
5. `git log --oneline -3`. 6. Cómo volver atrás.
