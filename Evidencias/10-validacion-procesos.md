# 10 · Validación de procesos con Diego: contratos, informes, liquidación (B1, B2, B4-B7)

Inicio: 2026-12-09 · Claude, hilo 2 "Validar procesos de contratos, informes y liquidación" (D-11).
Base: mapas en borrador de Evidencias/04. Modelo: Evidencias/07. Solo diagnóstico, sin programar.

## Ronda 1 · Proceso A, crear y rendir contratos (B1)
Resumen presentado a Diego en 10 pasos (equivale a los 15 de Evidencias/04 §A).

**Validación:** "por ahora todo bien" → mapa A **validado** sin cambios. [DICHO POR DIEGO, 2026-12-09 01:37 UTC]

**Tiempo (B5):** una tanda de 20 a 30 contratos toma **2 a 4 horas** en total, con revisiones. [DICHO POR DIEGO]
(Evidencias/04 decía 3 a 5 h; prevalece este dato, más reciente.)

**Dónde se va el tiempo, en orden de peso según Diego:**
1. Organizar el Excel de trabajo y comparar que todo esté bien (SECOP contra base de Neyla). Lo que más tiempo lleva.
2. Pasos manuales y "tanta abridera y cambiadera de programa".
3. Revisión de firmas ("de lo más tedioso").
4. Reducir el tamaño de los PDF.

**Errores y reprocesos (B5):** el más frecuente es pegar un dato equivocado en SIA Observa (un valor de otro
contrato, una fecha de CDP) y tener que retroceder y volver a cargar. Poco frecuente. [DICHO POR DIEGO]

**Casos excepcionales (B7):** no suelen pasar. Terminaciones anticipadas, vigencias futuras y similares se
trabajan contrato por contrato, fuera de la tanda. Las prórrogas las hace Neyla. [DICHO POR DIEGO]

**Qué no conviene automatizar (B6):** la carga en SIA Observa la tiene "muy automatizada" con ENLACES y
PEGADOR y le gusta así: no se toca. Firmas: la revisión la sigue haciendo él; acepta ayuda si se puede
mejorar (enlaza con C1, hilo 4). [DICHO POR DIEGO]

**Lectura de Claude [HIPÓTESIS]:** el mayor ahorro en A está en armar y cotejar el Excel de trabajo
(pasos 1 a 4: depurar Datos Abiertos, cruzar con base de Neyla, uniformar números). Es determinista y
sin portal con sesión. Un cotejo previo de valores y fechas también reduciría el error de pegado en SIA.

## Ronda 2 · Proceso B, informes de actividades (B2)
Resumen presentado en 9 pasos (Evidencias/04 §B).

**Validación:** "por ahora está bien" → mapa B **validado** sin cambios. [DICHO POR DIEGO, 2026-12-09 01:55 UTC]

**Tiempo (B5):** "no demora mucho"; sin cifra. Lo tedioso es cambiar de programa. [DICHO POR DIEGO]
(Evidencias/04: carga en SIA de informes/egresos 2 a 4 h por el renombrado; dato anterior, se conserva.)

**Errores y reprocesos (B5):** casi ninguno. [DICHO POR DIEGO]

**Casos excepcionales (B7):** informe que se divide en dos (por tamaño) → nombre con "Parte1" y "Parte2".
Ya resuelto en su rutina. [DICHO POR DIEGO]

**Lectura de Claude [HIPÓTESIS]:** en B el costo no es el tiempo de cada paso sino el ir y venir entre
Prototipo, SECOP, NOMBRES, ChatGPT, Proc_Egresos, ENLACES y SIA. Ganancia probable: menos cambios de
ventana (reutilizar el método del piloto de nombres, P5), no rediseñar el proceso.

## Ronda 3 · Proceso D, liquidación en SIA Observa (B4) · borrador por confirmar
Relato de Diego, 2026-12-09 02:16 UTC [DICHO POR DIEGO]. Pasos escritos por Claude, pendientes de confirmar.
1. Aunque ya tiene las actas en sus carpetas, le resulta más fácil entrar a SIA Observa y abrir con Ctrl+Tab
   el acta de liquidación que él mismo subió al terminar cada contrato, y descargarla.
2. De cada acta anota en un Excel: valor pendiente por ejecutar (0 si no hubo terminación anticipada) y valor
   total del contrato. Calcula el ejecutado = total menos pendiente, porque el acta no trae el total
   ejecutado sino el detalle mes a mes. Extrae también la fecha de liquidación.
3. Valores ×100 por los decimales de SIA (2.000.000 → 200000000 → 2.000.000,00). Fechas en aaaa-mm-dd.
4. Abre las pestañas de liquidar en SIA y pega con PEGADOR secuencial desde el Excel.
5. Vuelve a cargar el acta descargada como soporte.
Todo sale del acta de liquidación. Antes leía acta por acta y digitaba; ahora es más mecánico.

**Tiempo (B5):** ≈ 30 minutos por cada 10 contratos. **Errores:** pegar mal algún dato, poco frecuente.
**Casos excepcionales (B7):** terminaciones anticipadas: ahí hay diferencia entre valor del contrato y lo no
ejecutado; requieren cuidado. **B6:** "no debo decidir para este proceso nada como tal" → no hay decisión
jurídica en la carga de la liquidación; es transcripción del acta.

**Lectura de Claude [HIPÓTESIS]:** el paso 2 (leer cada acta y anotar total, pendiente y fecha) es
transcripción pura. Si las actas son PDF con texto seleccionable, un lector local sin IA podría llenar el
Excel y marcar para revisión las de terminación anticipada (pendiente > 0). Por confirmar el formato.
