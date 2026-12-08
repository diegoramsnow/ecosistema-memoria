# Inventario de programas · primera pasada · 2026-12-08 (Claude)

Método: lectura directa, solo lectura, de `C:\Users\ASUS\Documents\Codex` con autorización de Diego
(2026-12-08 05:04 UTC). Sin ejecutar programas, pruebas ni macros. Fuentes: README, AGENTS.md,
app_manifest.json, docs/context, BITACORA, `git --no-optional-locks status/log`. Lo que no se
abrió se dice. Etiquetas: [V] verificado en archivo · [I] inferido · [?] desconocido.

## Cómo está organizada la carpeta Codex
- Carpetas con fecha (`2026-07-22/…` a `2026-12-05/…`): una por conversación de Codex. Dentro,
  `outputs/` (entregas) y `work/` (pruebas temporales). Varias están vacías. [V]
- Proyectos con nombre propio: `MIMI-OS`, `CAUCE`, `MIMI-CONTEXT-SYSTEM`, `Presentaciones`. [V]
- PORTERO **no** tiene carpeta propia: vive dentro de una conversación
  (`2026-09-12/files-pasted-by-the-user-prompt/outputs/PORTERO`). [V]
- Prototipo 2026 y VIGÍA Avisos no están en esta carpeta. VIGÍA (la app anterior) no aparece por
  nombre. [V búsqueda por nombre, profundidad 5]

## Tabla maestra
| ID | Programa | Para qué sirve (1 línea) | Tecnología | Versión | Dónde | Estado |
|---|---|---|---|---|---|---|
| P01 | Centro Documental Pixel (CENTRO) | Lanzador y catálogo de los 7 módulos de MIMI-OS | Python 3.12 + Tkinter, PyInstaller | 1.5.0 | `Codex\MIMI-OS\apps\centro` | Activo [V] |
| P02 | GENERADOR · Estructura documental | Crea árboles de carpetas desde Excel/CSV, con simulación | Python + Tkinter + openpyxl | 2.0.0 | `MIMI-OS\apps\generador` | Activo [V] |
| P03 | RUTAS · Copiador documental | Copia/mueve lotes desde Excel/CSV sin sobrescribir y revierte | Python + Tkinter | 3.0.0 | `MIMI-OS\apps\rutas` | Activo [V] |
| P04 | NOMBRES · Renombrador | Exporta árbol a Excel, renombra por Excel, deshace el último lote | Python + Tkinter | 2.2.0 | `MIMI-OS\apps\nombres` | Activo [V] |
| P05 | ENLACES · Apertura por tandas | Abre enlaces de un Excel por tandas con bitácora | Python + Tkinter | 1.2.1 | `MIMI-OS\apps\enlaces` | Activo [V] |
| P06 | MINUTARIO | Expedientes, plantillas y generación de Word individual o masiva | Python + Tkinter + python-docx, SQLite en `%LOCALAPPDATA%\MIMI-OS\MINUTARIO` | 1.0.0 | `MIMI-OS\apps\minutario` | Activo [V]; uso real [?] |
| P07 | PEGADOR · Secuencial | Pega en orden, con un atajo, una columna copiada de Excel | PowerShell 5.1 + WinForms | 0.2.1 | `MIMI-OS\apps\pegador` | Activo; **no funciona en el formulario VBA `frmContrato`** del Prototipo [V 02_CURRENT_STATE] |
| P08 | SECUENCIADOR | Graba y repite secuencias de teclas y clics | PowerShell 5.1 + WinForms | 0.1.2 | `MIMI-OS\apps\secuenciador` | Falta confirmación física con Alt+Tab [V] |
| P09 | PORTERO | Clasifica a mano lo que llega a Descargas hacia `PORTERO_DOCUMENTOS`; buscar; "trabajo continuo" | Python + PySide6, SQLite `portero.db`, watchdog, pypdfium2 | 1.1.0 | `Codex\2026-09-12\…\outputs\PORTERO` | Activo [I: db modificada 2026-10-20] |
| P10 | CAUCE | Dibuja y revisa flujogramas de procesos (YAML) con biblioteca de procesos y fichas | Python + PySide6 | [?] último commit 2026-12-07 | `Codex\CAUCE` (programa instalado en `Documentos\CAUCE`) | Activo, en desarrollo con Claude (fuera de este proyecto) [V AGENTS.md] |
| P11 | MIMI Context System | Memoria por proyectos en Markdown para Obsidian y Codex | Python CLI + skill de Codex | Fase 1 | `Codex\MIMI-CONTEXT-SYSTEM` | Instalado en MIMI-OS (`docs/context`) [V] |
| P12 | Prototipo 2026 | Registro de contratos, novedades, egresos, informes por período | Excel .xlsm + VBA (≈3.700 líneas) | — | `PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica` | Activo, uso diario. Ver Evidencias/03 |
| P13 | VIGÍA Avisos | Recordatorios con aviso de Windows | .NET 10 + Avalonia | v1 | Código final: [?] | Terminado 2026-12-08 |
| — | Presentaciones | Kit de instrucciones y plantillas para hacer presentaciones con Codex | Markdown | — | `Codex\Presentaciones` | Método, no programa |
| — | Mantenimiento PC, Marcadores Chrome, collage | Tareas puntuales | — | — | carpetas con fecha | Archivar [I] |
| — | Fuentes antiguas de renombrador, generador, copiador, centro | Versiones previas a la consolidación en MIMI-OS | Python | — | `Codex\2026-07-22\…` | Históricas; MIMI-OS dice no modificarlas [V README] |

## Riesgos encontrados (por prioridad)
1. **MIMI-OS sin respaldo de versiones al día.** Último commit 2026-07-26; hay 35 cambios sin
   guardar en Git, incluidos 4 módulos completos (ENLACES, MINUTARIO, PEGADOR, SECUENCIADOR) que
   Git no conoce. Sin repositorio remoto. Si el disco falla, se pierden. [V git status]
2. **PORTERO dentro de una carpeta de conversación**, sin Git propio [V: sin .git], con su base de
   datos junto al código. Fácil de borrar por error al limpiar carpetas de Codex. [I]
3. **Ningún proyecto tiene copia fuera del PC** salvo las versiones del Prototipo en Google Drive
   (H:). CAUCE tiene Git y etiquetas, pero sin remoto. [V]
4. **Dos memorias de proyecto compitiendo**: MIMI Context System (en MIMI-OS) y la que estamos
   creando. Hay que enlazarlas, no duplicarlas. [PROPUESTA]
5. **Rutas fijas a `C:\Users\ASUS\…`** en PORTERO (portero.yaml, configurable) y en el Prototipo
   (Parametros, configurable). Bien que sean configurables; impide mover a otro PC sin ajuste. [V]

## Solapamientos y conexiones
- **Abrir enlaces por lotes** existe dos veces: ENLACES (P05) y las macros del Prototipo
  (`PI_AbrirSECOP_SEL_Lote`, `PI_AbrirSIAO_SEL_Lote`). [V]
- **Generar documentos Word**: MINUTARIO (P06) ya hace lo que pide §4.4 del encargo en parte.
  Debe evaluarse antes de buscar herramientas nuevas. [V README MINUTARIO]
- **Carpetas de contratos**: el Prototipo crea carpetas `01_Precontractual / 02_Contractual /
  03_Ejecucion_y_Cuentas`; GENERADOR crea estructuras desde Excel; PORTERO clasifica en
  `PORTERO_DOCUMENTOS`. Tres maneras de ordenar carpetas. [V]
- **PEGADOR nació para alimentar el Prototipo** y falla justo en su formulario. [V]
- CAUCE ya tiene una **biblioteca de procesos jurídicos**; puede servir para el frente B
  (mapear rutinas). [I]

## Clasificación provisional (no se borra nada)
CENTRO, GENERADOR, RUTAS, NOMBRES: conservar · ENLACES: coordinar con el Prototipo ·
MINUTARIO: evaluar a fondo (candidato para minutas) · PEGADOR, SECUENCIADOR: pendiente de uso
real · PORTERO: conservar y **reubicar con Git** (requiere aprobación) · CAUCE: conservar ·
MIMI Context System: integrar con la memoria nueva · Prototipo: ver Evidencias/03 ·
fuentes antiguas y tareas puntuales: archivar (requiere aprobación).

## No revisado todavía
`Documentos\Programas`, `Documentos\claude`, `Documentos\Proyecto revision de documentos`,
`Documentos\CAUCE`, `%LOCALAPPDATA%`. Código interno de cada módulo (solo documentación y
manifiestos). Carpetas `work/` (temporales de pruebas).
