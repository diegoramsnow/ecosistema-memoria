# Encargo E07 para Codex · Ajustes de NOMBRES tras la segunda tanda real (2.3.1)

Autor: Claude. Aprobado por Diego el 2026-12-11 (al pegar este encargo).
Referencia: repo ecosistema-memoria, `Encargos-Codex/E06`, `Evidencias/07-flujo-egresos.md`.

## Contexto
Diego hizo su segunda tanda real con NOMBRES 2.3.0 (2026-12-10/11) y le pareció ágil. Salieron cuatro ajustes.
Partir de `main` (merge b4ea5e5, etiqueta `nombres-v2.3.0`). Rama nueva `e07-ajustes-egresos`.

## Regla obligatoria de este encargo
Antes de informar, abrir el Centro Documental como lo abre Diego (acceso anclado), pulsar NOMBRES y recorrer la
"Prueba real en ventana" (paso 6) con datos ficticios y capturas. No basta con pytest.

## Pasos
0. Leer `AGENTS.md`. Respaldo en `docs\archive\respaldo_antes_E07\` (ZIP de `apps\nombres` sin `.venv`, copia
   del exe publicado de NOMBRES y de `catalogo_apps.json`).
1. **Plan de descarga como lista de chequeo.** En GIDI los rangos no se pueden pegar (Diego los escribe a mano),
   así que COPIAR DESDE y COPIAR HASTA no sirven. En la ventana del plan:
   - Quitar COPIAR DESDE y COPIAR HASTA. Mostrar DESDE y HASTA en letra grande y fácil de leer.
   - Cada tramo con una casilla «Descargado». Al marcarla, la fila se ilumina (verde pastel) y la siguiente
     fila pendiente queda resaltada como «siguiente».
   - Marcado automático: si en la carpeta de trabajo ya existe `N.pdf` de ese tramo, la casilla se marca sola
     (revisar al abrir la ventana y cada pocos segundos mientras está abierta). Diego puede desmarcar a mano.
   - Mantener COPIAR NOMBRE (copia «1», «2»...).
   - Guardar el estado de las casillas en la carpeta de trabajo (junto a `PLAN DE DESCARGA.txt`) para que, si
     cierra y vuelve a abrir el plan, siga marcado. Cuando todos estén marcados: «Listo. Pulsa 2 PARTIR DESCARGAS».
2. **ENLACES y PARA SECOP con los nombres finales.** Hoy salen de los nombres propuestos al exportar, y un
   egreso en REVISAR al que Diego le escribió el nombre a mano (26-02485 → «414-2026 E04 12-09.pdf») quedó
   fuera de ENLACES. ABRIR SECOP EN ENLACES debe usar los nombres finales del Excel importado y validado
   (o ya ejecutado), incluidos los escritos a mano, con el mismo orden por cuenta y contrato y sus enlaces del
   Prototipo. Si se pulsa antes de importar, avisar «Primero IMPORTAR + VALIDAR».
3. **Aviso de PDF abierto antes de ejecutar.** Con 26-02485.pdf abierto en otro programa, EJECUTAR falló
   (WinError 32) y revirtió el grupo. Antes de ejecutar (y antes de PARTIR y de ORGANIZAR Y ARCHIVAR),
   comprobar si algún PDF de la operación está bloqueado y, si lo está, no empezar y avisar en sencillo:
   «Cierra 26-02485.pdf (está abierto en otro programa) y vuelve a pulsar EJECUTAR». Si aun así falla a mitad,
   el mensaje de error también debe ser sencillo y decir que no se cambió nada.
4. **PARTE 2 en ORGANIZAR Y ARCHIVAR.** Si en `03_Ejecucion_y_Cuentas` del contrato o en la carpeta de cuenta ya
   existe un PDF con el mismo nombre, preguntar uno por uno: «Ya existe 414-2026 E04 12-09.pdf en el
   expediente. ¿Es una parte 2?».
   - Sí: la copia y el original se guardan como «414-2026 E04 12-09 PARTE 2.pdf» (si ya existe PARTE 2,
     proponer PARTE 3, y así). El PDF en Organizar también queda con ese nombre.
   - No: se excluye. Ni se copia ni se mueve; queda en Organizar y sale en el resumen.
   - DESHACER ÚLTIMO LOTE revierte también los PARTE n (nombre y ubicación).
   - Revisar que `contrato_y_cuenta_egreso` y la regla reconozcan «PARTE n» al final del nombre.
5. **Pruebas automáticas nuevas:** casillas (manual, automática por N.pdf, estado guardado); ENLACES con
   nombre manual; PDF bloqueado (simulado) en EJECUTAR, PARTIR y ARCHIVAR; PARTE 2 sí, no, y PARTE 3;
   deshacer con PARTE 2.
6. **Prueba real en ventana** (datos ficticios en carpeta temporal, nunca en carpetas de Diego): abrir el
   Centro; NOMBRES; plan con 3 tramos; crear 1.pdf y ver que se marca solo; marcar 2 a mano; cerrar y
   reabrir el plan (siguen marcados); crear 3.pdf; PARTIR; dejar un PDF abierto y pulsar EJECUTAR (debe
   avisar sin tocar nada); cerrarlo y ejecutar con una fila REVISAR nombrada a mano; ABRIR SECOP EN ENLACES
   (debe incluir la fila manual); ORGANIZAR Y ARCHIVAR con un expediente que ya tenga el mismo PDF: probar
   «Sí» (PARTE 2) y «No» (excluido); DESHACER dos veces. Captura de cada paso.
7. Versión `2.3.1`, título «NOMBRES 2.3.1». Pruebas de NOMBRES y del Centro y `herramientas\auditar.py`.
   Compilar y reemplazar el exe publicado de NOMBRES en `entrega\Centro Documental Pixel` (el anterior ya
   está respaldado). Actualizar README de NOMBRES (Egresos paso a paso), `02_CURRENT_STATE.md`,
   `11_WORKING_MEMORY.md`, `10_SESSION_LOG.md`.
8. **Git (Diego lo autoriza con este encargo):** commit en `e07-ajustes-egresos` con el mensaje «E07: ajustes
   de egresos (lista de chequeo, ENLACES, PDF abierto, PARTE 2)», merge a `main` sin forzar (si hay
   conflictos, detenerse e informar) y etiqueta local `nombres-v2.3.1`. Sin ejecutables ni datos de prueba en
   el commit. Sin push. No borrar ramas.

## Prohibido
Escribir, renombrar, mover o ejecutar en carpetas reales de Diego, en el Prototipo 2026 o en sus originales.
Borrar archivos (salvo lo que ya hacen PARTIR y DESHACER). Cambiar el formato de importación. Internet o IA.

## Informe final (en español sencillo)
1. Qué cambió en cada uno de los 4 ajustes y número de pruebas.
2. Capturas de la prueba real (paso 6) y problemas corregidos.
3. Commit, merge y etiqueta (`git log --oneline -3`).
4. Cómo volver atrás.
