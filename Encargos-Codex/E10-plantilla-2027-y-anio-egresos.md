# Encargo E10 para Codex · Año de egresos corregido y libro 2027 (BORRADOR)

Autor: Claude · 2026-12-13 · Estado: **BORRADOR, no entregar hasta que Diego lo apruebe** (decisión 1 del diagnóstico D1).
Base: Evidencias/11 (§2.1, §3, §4), D-12. Fecha límite práctica: **libro 2026 corregido antes del 1 de enero de 2027;**
libro 2027 listo para la primera carga de contratos de enero.

## Por qué es urgente [V 2026-12-13]
- El libro 2026 **sigue registrando egresos**: `ProcesarEgresos` se usó 40 veces, la última el 2026-12-12, después de
  NOMBRES 2.3.x (Bitacora_uso.csv); la hoja Egresos pasó de 1.868 a 1.936 filas.
- `modEgresos` toma el año del número de contrato (`-2026`). En enero, un pago de diciembre o de enero de un contrato
  2026 quedaría con fecha equivocada (enero de 2026). Si el nombre trae día y mes al revés, Excel corre la fecha sin
  avisar: hay 2 egresos EFINAL con fecha 2028-02-01.
- D-12: en 2027 los contratos 2026 se siguen trabajando en el libro 2026. Por eso la corrección va en los dos libros.

## Parte A · Corregir el año de egresos (libro 2026 y plantilla 2027)
Regla nueva, determinista:
1. Del nombre del PDF se leen mes y día (`E05 12-02` = 2 de diciembre). Fecha armada con `DateSerial`, nunca
   dejando que Excel interprete texto.
2. Año = año de la fecha de proceso (hoy). Si la fecha resultante queda más de 7 días en el futuro, usar el año
   anterior (pagos de diciembre procesados en enero).
3. Si el mes es mayor que 12, o el día no existe en ese mes, **no registrar**: escribir en RESULTADO «Revisar fecha
   del nombre» y seguir con los demás.
4. Pruebas obligatorias en la copia: 12-02 procesado el 2026-12-13 → 2026-12-02; 12-30 procesado el 2027-01-05 →
   2026-12-30; 01-03 procesado el 2027-01-05 → 2027-01-03; 26-01 → no registra y avisa; 02-30 → no registra y avisa.
5. Listar en el informe los egresos con fecha posterior a hoy (incluye los 2 de 2028), con contrato y archivo como
   [DATO]. **No corregirlos solos:** Diego confirma la fecha correcta y se corrigen después.

## Parte B · Libro 2027
1. Copia del libro 2026 sin filas de datos (Contratos, Novedades, Informes, Informes_Periodos, Egresos, Proc_Egresos,
   IACT, Log), con macros, listas, formularios y parámetros.
2. Cambios de año (Evidencias/11 §3): parámetro `RUTA_RAIZ_2026` → `RUTA_RAIZ` (ajustar la única línea de modCore);
   carpeta de expedientes `Documentos\Contratos 2027` (✏️ confirmar con Diego); carpeta de versiones en Drive propia
   de 2027 (constante de modBitacora).
3. Quitar las columnas sin uso (D-12): VALOR_EGRESO, ESTADO_EGRESO, FECHA APROBACION LIQUIDACION, CDP/RP DE ADICION,
   RUTA_ARCHIVO y FECHA_APROBACION de períodos, **ajustando todas las líneas de macro que las nombran** y probando
   cada formulario.
4. Uniformar la lista de dependencias (hoy escrita de 10 maneras) en la hoja Listas. ✏️ Diego da la lista oficial.
5. Prueba completa en la copia 2027, abriendo Excel de verdad: crear 2 contratos ficticios con la carga masiva,
   abrir el formulario, generar períodos, procesar 3 egresos ficticios (incluido uno de diciembre procesado con
   fecha simulada de enero), IACT, panel de filtros, abrir SECOP por lote. Capturas de cada paso.

## Reglas
- Trabajar siempre sobre copias en `Documentos\Codex\prototipo-2027\`. No abrir el original con Excel mientras Diego trabaja.
- Para pasar la Parte A al libro 2026 original: Diego cierra Excel; Codex guarda una copia de respaldo con fecha y
  hash, reemplaza solo el módulo `modEgresos`, abre el libro, corre las pruebas del punto A.4 en una copia y avisa.
- No borrar ni mover `terminados.xlsm` ni ninguna versión.
- Informe en `Documentos\Codex\ecosistema-informes\E10\INFORME_E10.md`.

## Pendientes antes de entregar (✏️)
1. Aprobación de Diego (decisión 1 del D1).
2. Ruta de expedientes 2027 y lista oficial de dependencias.
3. ~~Datos de E09~~ resuelto: Microsoft 365 de 64 bits, Papelera activa, H: disponible con 27,8 GB libres (Evidencias/17).
