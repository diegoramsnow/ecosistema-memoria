# Encargo E05 para Codex · NOMBRES de prueba (egresos) como acceso aparte en el Centro Documental

Autor: Claude. Pedido por Diego el 2026-12-09 (01:29 UTC): «integrar esa versión de NOMBRES en el
Centro Documental Pixel para mañana probarla, pero como cosa aparte».
Referencia: repo ecosistema-memoria, `Encargos-Codex/E04` y `Evidencias/07-flujo-egresos.md`.

## Objetivo
Mañana Diego abre el Centro Documental Pixel como siempre y ve DOS accesos:
- **NOMBRES** (el de siempre): abre la versión actual, sin ningún cambio.
- **NOMBRES · PRUEBA EGRESOS** (nuevo, aparte): abre la versión de la rama `e03-egresos-gidi`
  con todo lo de E02, E03, E03b y E04 (Egresos, Próximo egreso, PLAN DE DESCARGA, PARTIR DESCARGAS).
Si la prueba sale mal, Diego sigue trabajando con el NOMBRES de siempre.

## Regla obligatoria de este encargo
Antes de informar, abrir el Centro Documental de la misma forma en que lo abre Diego, pulsar el
acceso nuevo y recorrer la "Prueba real en ventana" (paso 6) con datos ficticios y capturas.
Luego pulsar el acceso viejo y comprobar que abre la versión de siempre. No basta con pytest.

## Pasos
0. Leer `AGENTS.md`. Averiguar y anotar en el informe: cómo abre Diego hoy el Centro (exe, .bat o
   acceso directo, con su ruta exacta), cómo registra el Centro sus módulos (lista en código, JSON,
   carpeta de exe) y qué abre hoy el acceso NOMBRES.
1. **Respaldo** antes de tocar nada: ZIP de `apps\centro` y `apps\nombres` (sin `.venv`) y copia del
   exe actual del Centro y del exe actual de NOMBRES en `docs\archive\respaldo_antes_E05\`.
   Además, commit en la rama `e03-egresos-gidi` (NO en `main`, sin merge) con el mensaje
   «E02-E04: egresos GIDI (versión de prueba)», para que la versión de prueba quede guardada en git.
2. **Versión de prueba con nombre propio.** En la rama `e03-egresos-gidi`, poner a NOMBRES la versión
   `2.3.0-prueba` y el título de ventana «NOMBRES 2.3.0 · PRUEBA EGRESOS». Que en la cabecera se vea
   una etiqueta clara «PRUEBA» (color distinto, dentro del estilo pastel pixel). No cambiar nada más.
3. **Compilar un exe aparte** de esa versión con PyInstaller, con otro nombre y en otra carpeta, por
   ejemplo `dist\nombres_prueba_egresos\NOMBRES_PRUEBA_EGRESOS.exe` (o la ruta equivalente que use el
   proyecto). Nunca sobrescribir el exe de NOMBRES de siempre. Debe incluir `pypdf`.
   Comprobar que el exe abre solo, fuera de la consola de Codex.
4. **Acceso nuevo en el Centro.** Agregar una tarjeta o botón «NOMBRES · PRUEBA EGRESOS» que abra el exe
   del paso 3, con una línea que diga «Versión de prueba de egresos (GIDI). La de siempre es NOMBRES».
   Si el Centro se abre como exe y hace falta compilarlo de nuevo para que aparezca la tarjeta,
   compilarlo y dejarlo en el mismo lugar desde donde Diego lo abre hoy (el exe anterior ya está
   respaldado en el paso 1). La tarjeta NOMBRES de siempre sigue igual y abre lo mismo que antes.
   Si el acceso nuevo no encuentra el exe, debe mostrar un aviso claro, no cerrarse.
5. **Convivencia.** Revisar si las dos versiones comparten configuración, rutas guardadas o la bitácora
   de DESHACER. Si las comparten, comprobar que la versión de siempre sigue abriendo y funcionando
   después de usar la de prueba. Si hay riesgo de que se mezclen, separar la configuración de la de
   prueba (carpeta propia) e informarlo.
6. **Prueba real en ventana** (obligatoria, datos ficticios en una carpeta temporal, nunca en carpetas de
   Diego): abrir el Centro como lo abre Diego; pulsar NOMBRES · PRUEBA EGRESOS; comprobar título y
   etiqueta PRUEBA; elegir Egresos (debe verse «Próximo egreso a buscar» y los botones PLAN DE DESCARGA y
   PARTIR DESCARGAS); recorrer el flujo de E04 paso 8 con el GIDI ficticio (PLAN DE DESCARGA, PARTIR
   DESCARGAS, ESCANEAR, EXPORTAR, IMPORTAR + VALIDAR, EJECUTAR, DESHACER). Cerrar. Pulsar NOMBRES (el de
   siempre) y comprobar que abre la versión 2.2.0 sin la etiqueta PRUEBA. Captura de cada paso.
7. Correr todas las pruebas de NOMBRES y del Centro y `herramientas\auditar.py`. Actualizar README del
   Centro (acceso de prueba), `02_CURRENT_STATE.md`, `11_WORKING_MEMORY.md`, `10_SESSION_LOG.md`.

## Prohibido
Tocar o sobrescribir el exe de NOMBRES de siempre. Hacer commit o merge en `main`. Escribir en carpetas
reales de Diego, en el Prototipo 2026 o en sus originales. Borrar archivos. Internet o IA.

## Informe final (en español sencillo)
1. Cómo abre Diego el Centro (ruta exacta) y dónde quedó el exe de prueba.
2. Archivos cambiados y commit hecho en `e03-egresos-gidi`.
3. Número de pruebas y resultado.
4. Capturas de la prueba real (paso 6), incluida la del acceso viejo abriendo la versión de siempre.
5. Problemas encontrados en la ventana y cómo se corrigieron.
6. Cómo volver atrás si hiciera falta (qué archivo del respaldo restaurar).
