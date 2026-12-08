# Prototipo 2026 · auditoría estructural · 2026-12-08 (Claude)

Copia analizada: `Prototipo 2026.xlsm`, 937.082 bytes, SHA-256 `2770d981…f872`, tomada
2026-12-08 05:08 (hora del archivo). El original no se abrió en Excel ni se modificó. Macros
leídas como texto con oletools/olevba, sin ejecutarlas. Lectura de estructura con openpyxl.
Diego indica que los datos son públicos; aun así aquí solo va estructura.

## Dónde está y sus versiones
- Original: `PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica\`.
  Estaba abierto en ese momento (existe `~$Prototipo 2026.xlsm`). [V]
- `Versiones\`: 3 copias automáticas (macro `GuardarVersion`: una por hora como máximo, borra la
  más vieja al pasar de 3; también copia a Google Drive `H:\Mi unidad\Prototipo clinica\Versiones`). [V]
- `Respaldo\`: 7 copias manuales nombradas por cambio ("antes CDP RP", "antes carga masiva"…). [V]
- `terminados.xlsm` (2026-11-23) junto al libro: relación [?].
- `Bitacora_uso.csv`: registro automático de uso desde 2026-12-05 (247 eventos). [V]

## Hojas (11, todas visibles)
| Hoja | Tabla | Filas aprox. | Para qué [I salvo V] |
|---|---|---|---|
| Contratos | tbContratos (37 columnas) | 528 contratos | Registro maestro: partes, fechas, valores, CDP, RP, vigencias futuras, enlaces a carpeta/SIA Observa/SECOP, tres estados |
| Carga_Contratos | tbCargaContratos (26 col.) | plantilla | Carga masiva pegando datos tipo SECOP [V encabezados] |
| Novedades | tbNovedades (14 col.) | 17 | Adiciones, prórrogas, terminaciones, con CDP/RP de adición |
| Informes | tbInformes | ≈538 | Fechas de inicio y fin por contrato |
| Informes_Periodos | tbInformesPeriodos (14 col.) | ≈2.455 | Un renglón por período de informe: estado SECOP, descarga, SIA, ruta del archivo; panel con filtros y botones |
| IACT | — | ≈1.880 | Cruce períodos ↔ egresos por contrato |
| Proc_Egresos | — | ≈337 | Área de trabajo para procesar archivos de egreso (rutas origen/destino) |
| Egresos | tbEgresos (11 col.) | ≈1.868 | Registro de egresos con ruta del PDF |
| Listas | 8 tablas | — | Listas de estados (jurídico, plataforma, documental, SECOP, descarga, SIA, egreso, tipo de novedad) |
| Parametros | tbParametros | 7 | Ruta raíz, subcarpetas, máximo de enlaces a abrir (15), carpeta temporal |
| Log | tbLog | ≈1.610 | Registro de crear/editar/novedad |

Casi sin fórmulas (≈230 en total): la lógica está en VBA. Sin vínculos externos ni conexiones de
datos. Hay 12 nombres `_xlpm.*` con #NAME? (restos de fórmulas LAMBDA/LET) [V]; posible basura
inofensiva, por confirmar.

## Macros (VBA, ≈3.700 líneas en 16 módulos + 2 formularios)
- Formularios: `frmContrato` (crear/editar contrato, ver novedades, abrir carpeta/SIA/SECOP) y
  `frmNovedad`.
- Módulos: núcleo de contratos y carpetas (`modCore`), unicidad y duplicados, períodos de
  informes, panel de informes (abrir SECOP/SIA por lotes), egresos (lee nombres de archivo y los
  registra), IACT, carga masiva, bitácora y versiones, atajos (`modRapido`).
- Al abrir y al guardar el libro corre la bitácora y la copia de versión. [V ThisWorkbook]
- Operaciones con archivos: crea carpetas (MkDir), abre carpetas/enlaces con explorer.exe,
  copia versiones y **borra versiones viejas** (Kill, solo en carpetas Versiones). No se
  encontraron borrados de documentos de contratos. [V búsqueda de Kill/Shell/FileCopy]

## Uso real según la bitácora (5 a 8 dic.)
Lo más usado: filtrar el panel de períodos (39), abrir SECOP por lotes (28), marcar visibles (23),
procesar egresos (19), actualizar IACT (10). Es la evidencia de las rutinas que más se repiten. [V]

## Hallazgos y preguntas
1. `Parametros!RUTA_RAIZ_2026 = C:\Users\ASUS\Documents\Contratos 2026`, distinta de la carpeta
   donde vive el libro. Existe esa carpeta en Documentos [V nombre]. ¿Las carpetas de los
   contratos están ahí y el libro aparte a propósito? [PREGUNTA]
2. El libro es a la vez base de datos, interfaz y motor. Funciona y está en uso diario: cualquier
   propuesta debe conservarlo mientras no haya algo probado mejor. [PROPUESTA]
3. Plantilla del año siguiente: el código casi no depende del año. Solo el nombre del parámetro
   `RUTA_RAIZ_2026` (modCore, línea de `GetParam`) y la ruta de Google Drive de las versiones
   (constante en modBitacora) son fijos. Una plantilla limpia = copia sin filas de datos + ajustar
   Parametros + revisar esa constante. [V búsqueda de "2026"/"2027" en el VBA]
