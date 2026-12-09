# 11 · Prototipo 2026: diccionario de datos, calidad de datos y plantilla 2027 (A3, A8, C3)

Hilo 3 "Entender el Prototipo 2026 y preparar 2027" (D-11) · 2026-12-09 · Claude. Solo diagnóstico, sin programar.
Complementa Evidencias/03 (estructura y macros). Aquí: qué es cada dato, qué tan lleno y limpio está,
qué depende del año y qué haría falta para enero de 2027.

## Copia analizada
- `Prototipo 2026.xlsm`, 937.110 bytes, SHA-256 `8649f38d…2d4e`, modificado 2026-12-08. Copiado a la
  máquina de Claude; el original no se abrió en Excel, no se ejecutaron macros, no se guardó nada. [V]
- `terminados.xlsm` (897.855 bytes, 2026-11-23) y `Bitacora_uso.csv` (254 eventos, 5 a 8 dic.). [V]
- Lectura con openpyxl (valores) y olevba (macros como texto). Este archivo guarda solo estructura,
  conteos y formas de los datos, sin nombres ni cifras de contratos (regla 3 del README).

## 1. Diccionario de datos (A8)
Leyenda de origen: **SECOP** = viene de la carga masiva (`Carga_Contratos`, encabezados de Datos Abiertos/SECOP
más columnas de la base de Neyla) [V, modCargaContratos]; **Macro** = lo calcula el libro; **Diego** = se llena a mano.
"Lleno" = filas con dato sobre el total. Significados marcados [I] son inferidos, por confirmar con Diego.

### Contratos (tbContratos, 528 filas, 37 columnas)
| Col. | Dato | Origen | Lleno | Forma / observación |
|---|---|---|---|---|
| UID | Identificador SECOP del contrato | SECOP "ID Contrato" | 528 | `CO1.PCCNTR.nnnnnnn`; único. Es la llave de todo el libro |
| ID CONTRATO | Número interno | SECOP "Referencia del Contrato" | 528 | `nnn-2026` (496) o `CP-TC-nnn-2026` (32); único. **El año sale de aquí** |
| CLASE DE CONTRATO | Persona natural o jurídica | Macro, desde TipoDocProveedor | 528 | Natural 482 · Jurídica 46 |
| OBJETO · CONTRATISTA · CEDULA/NIT | Partes y objeto | SECOP | 528 | Cédula/NIT: 486 número, 42 texto [uniformar] |
| SUPERVISOR · Direccion | Supervisor y dependencia | Base de Neyla | 528 | 9 supervisores; Dirección con 10 escrituras para ≈6 dependencias (tildes, espacios, "DIRECTORA…", una fila con tres) |
| FECHA SUSCRIPCION · INICIO · TERMINACION ACTUAL | Fechas | SECOP; la terminación cambia con novedades | 528 | 73 suscritos en 2025 que inician en 2026; 4 terminan en 2027 |
| VALOR INICIAL · VALOR ACTUAL | Valor | SECOP; actual cambia con adiciones | 528 | 6 contratos con valor actual distinto |
| # CDP · EXPEDICION · RUBRO · VALOR CDP | Disponibilidad | Base de Neyla | 528 | `26-nnnnn`; 1 con espacio al final; 11 con valor CDP ≠ valor inicial |
| # RP · FECHA RP · VALOR RP | Registro presupuestal | Base de Neyla | 528 | `26-nnnnn`; 4 RP repetidos en dos contratos [¿normal?]; 10 con CDP ≠ RP |
| LINK CARPETA | Carpeta del expediente | Macro | 528 | `Documents\Contratos 2026\<ID> - <contratista>` (la carpeta de Documentos, no la de PORTERO) |
| LINK SIAO · LINK SECOP · LINK EXTERNO | Enlaces a SIA Observa, SECOP interno y público | SECOP / Diego | 528 | SECOP: 387 enlaces "View" y 138 "Update" [¿importa?] |
| ESTADO JURIDICO | Suscrito, en ejecución, suspendido, terminado | Diego | 528 | Terminado 357 · En ejecución 170 · Suscrito 1 |
| ESTADO PLATAFORMA | Avance en SIA Observa | Diego (carga masiva pone RENDIDO) | 528 | Liquidado 337 · Rendido 147 · Terminado 44 |
| ESTADO DOCUMENTAL | Expediente completo o no | Diego | 528 | Completo 527 · Incompleto no esencial 1 |
| OBSERVACION BREVE | Nota libre | Diego | 54 | |
| FECHA APROBACION LIQUIDACION | Fecha del acta | Diego | **2** | Hay 337 liquidados: casi no se usa |
| VIGENCIA VF y 7 columnas VF | Vigencias futuras (CDP y RP del año siguiente) | Diego | 4 | Los 4 contratos que siguen en 2027 |

### Otras tablas
| Tabla | Filas | Qué guarda | Observaciones |
|---|---|---|---|
| Carga_Contratos (26 col.) | plantilla vacía | Pegado de Datos Abiertos + base de Neyla para crear contratos en lote (crea carpetas 01/02/03 y períodos) | Valida fechas, clase, listas; escribe RESULTADO |
| Novedades (14 col.) | 10 | Terminación anticipada 8, prórroga 1, otra 1 | Las 7 columnas de CDP/RP de adición **nunca se han llenado** |
| Informes (4 col.) | 528 | Inicio y fin por contrato (copia de Contratos) | Duplica datos de Contratos [I: para el cálculo de períodos] |
| Informes_Periodos (14 col.) | 2.388 | Un renglón por mes de informe: estado SECOP, descarga, SIA, observación | FECHA_APROBACION y RUTA_ARCHIVO **vacías**; 126 períodos "NO APLICA" por ajuste de plazo; los estados que escribe la macro ("PENDIENTE", "NO APLICA") no coinciden en mayúsculas con la hoja Listas ("Pendiente", "No aplica") |
| Egresos (11 col.) | 1.868 | Un renglón por PDF de egreso: número (E01…, EFINAL), abono, fecha, archivo, ruta | VALOR_EGRESO **siempre 0**; ESTADO_EGRESO siempre "Pagado"; OBSERVACION vacía. **2 egresos con fecha 2028** (ver §2) |
| Proc_Egresos | ≈337 | Área de trabajo para rutas de egresos | Se reutiliza en cada tanda |
| IACT | ≈1.880 | Cruce períodos de informe ↔ egresos por contrato | Se recalcula con botón |
| Listas | 8 listas | Estados permitidos | |
| Parametros | 7 | Ruta raíz, subcarpetas 01/02/03, máx. 15 enlaces, carpeta temporal de informes | `RUTA_RAIZ_2026` lleva el año en el nombre |
| Log | 1.571 | Crear 536 · Editar 795 · Proc. egresos 189 · Lote 41 · Novedad 10; 7 errores | Desde 2026-01-21 |

### Uso real (Bitacora_uso.csv, 5 a 8 dic.) [V]
Filtrar panel de períodos 39 · abrir SECOP por lote 28 · marcar visibles 23 · procesar egresos 19 · quitar filtros 18 ·
IACT 10 · formulario de contratos 4 · carga masiva 1. Confirma Evidencias/03: lo diario es informes y egresos.

### terminados.xlsm [V estructura · I uso]
Copia anterior del Prototipo (23 nov.) con 6 hojas extra, una por dependencia (Administrativa, Financiera,
Calidad, Médico asistencial, Ambulatorios, Gerencia), y "INF PEND" (informes pendientes con supervisor y
enlace a SECOP). Tiene 3 contratos de años anteriores que ya no están en el Prototipo. Parece un reporte
por dependencia de informes pendientes [HIPÓTESIS, preguntar a Diego].

## 2. Hallazgos de calidad (para corregir o decidir, no urgentes salvo el 1)
1. **Fecha de egreso y cambio de año** [V, modEgresos `ParseNombreEgreso` + `ExtraerAnioDeId`]: el nombre del PDF trae
   solo mes y día (`E05 12-02`); el año lo toma del número de contrato (`-2026`). En enero de 2027, un pago de un
   contrato 2026 quedaría fechado en enero de **2026**. Además, si el nombre trae día y mes al revés, Excel corre
   la fecha sin avisar: así se registraron 2 egresos EFINAL con fecha 2028-02-01 (nombre terminado en `26-01`).
2. Columnas que nunca o casi nunca se llenan: valor del egreso, estado del egreso, fecha de aprobación de
   liquidación, CDP/RP de adición, fecha de aprobación y ruta del informe. Decidir si se quitan en 2027 o se empiezan a usar.
3. Dependencias escritas de 10 maneras: afecta filtros y reportes por dependencia (terminados.xlsm).
4. Estados de períodos con mayúsculas distintas a la lista: inofensivo hoy, confunde filtros.
5. 4 RP compartidos por dos contratos, 11 CDP distintos del valor inicial, 1 CDP con espacio al final:
   probablemente legítimos (adiciones, liberaciones), pero conviene que un cotejo los muestre.

## 3. Qué depende del año (para la plantilla 2027) [V búsqueda en VBA]
| Punto | Dónde | Qué hacer en 2027 |
|---|---|---|
| Nombre del parámetro `RUTA_RAIZ_2026` | Parametros + modCore (una línea) | Nombre sin año (`RUTA_RAIZ`) o `RUTA_RAIZ_2027` |
| Carpeta de expedientes | Parametros | `Documents\Contratos 2027` (por confirmar) |
| Copia de versiones a Google Drive | Constante en modBitacora | Carpeta propia de 2027 para no mezclar versiones |
| Año de los egresos | modEgresos | Corregir hallazgo 1 (afecta sobre todo al libro 2026 en enero) |
| Prefijo de CDP y RP `26-` | Solo datos, no código | Nada; viene de la base de Neyla |
| Formato del ID `nnn-2027` | Solo datos | Nada |
Todo lo demás (formularios, períodos, panel, IACT, carga masiva) no depende del año.

## 4. Propuesta: separar lo inmediato de lo de largo plazo [PROPUESTA, sigue Evidencias/09]
**Inmediato, versión funcional 2027 (para la primera carga de enero):**
1. Libro 2027 = copia del 2026 sin filas de datos, con macros, listas y parámetros; cambios de §3. Lo hace Codex
   con un solo encargo, sobre copia, cuando se cierre el piloto de egresos y Diego lo apruebe.
2. El libro 2026 sigue vivo para cerrar 2026 (pagos de diciembre que llegan en enero, últimos informes,
   liquidaciones) [por confirmar con Diego]. Por eso el hallazgo 1 se corrige también en el libro 2026.
3. Los 4 contratos con vigencia futura: decidir si siguen en el libro 2026 o pasan al 2027.
4. Uniformar listas de dependencias antes de la primera carga.

**Largo plazo (después de la etapa 1):** una sola base de varios años o un libro por año con búsqueda común;
plantilla replicable por entidad (entidad, rutas y listas en Parametros); el Prototipo como fuente de datos de
minutas (C2) y cruces (C3).

## 5. Preguntas para Diego (respondidas abajo)
1. En enero, los contratos 2026 que aún se pagan, informan o liquidan: ¿los sigue trabajando en el libro 2026?
2. ¿Qué es `terminados.xlsm` y lo sigue usando?
3. Las columnas que nunca se llenan (§2.2): ¿se quitan en 2027 o piensa usarlas?

### Respuestas de Diego (2026-12-09 08:23 UTC) [DICHO POR DIEGO]
1. Los contratos 2026 que en 2027 aún se pagan, informan o liquidan **se siguen manejando en el libro 2026**.
   Consecuencia: la corrección del año de egresos (§2.1) es necesaria en el libro 2026 antes de enero.
2. `terminados.xlsm`: no recuerda qué es. Se deja como está, sin borrarlo ni moverlo; se trata como copia
   antigua sin uso conocido [DECIDIDO por Claude a falta de dato; cualquier retiro requiere aprobación de Diego].
3. Las columnas que casi nunca se llenan (§2.2) **se quitan en 2027**. Nota técnica para el encargo: las macros
   las nombran (VALOR_EGRESO, ESTADO_EGRESO, FECHA APROBACION LIQUIDACION en 6 líneas, CDP DE ADICION,
   RUTA_ARCHIVO, FECHA_APROBACION de períodos), así que quitarlas exige ajustar el código y probar formularios.
Pendiente de decidir con Diego cuando se haga el encargo: los 4 contratos con vigencia futura (se asume que
siguen en el libro 2026, por la respuesta 1).
