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

## Ronda 3 · Proceso D, liquidación en SIA Observa (B4)
Relato de Diego, 2026-12-09 02:16 UTC [DICHO POR DIEGO]. Pasos escritos por Claude y **confirmados** por Diego (08:07 UTC: "sí, bien").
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

**Volumen:** 10 a 20 liquidaciones al mes; cerca de 100 a fin de año. [DICHO POR DIEGO 08:07]
**Formato del acta descargada de SIA:** escaneo (imagen), no texto seleccionable. [DICHO POR DIEGO 08:07]
**Cierre en SECOP y liberaciones:** más rápidos; el tiempo es sobre todo esperar documentos (certificado
de liberación de Neyla). El marcado de pagos es "muy ágil" con su método. [DICHO POR DIEGO 08:07]

**Lectura de Claude [HIPÓTESIS]:** el paso 2 es transcripción pura. Como el acta es un escaneo, leerla con
programa exigiría OCR (frente C1, hilo 4): posible, pero con riesgo de leer mal cifras, así que siempre con
revisión de Diego. Ahorro estimado modesto en un mes normal (≈ 30 a 60 min) y mayor a fin de año
(≈ 100 actas, unas 5 h). Alternativa sin OCR por verificar: tomar valor total y pagado desde el Prototipo
o los egresos ya registrados y usar el acta solo para cotejar. No se propone construir nada ahora.


## Síntesis · línea base, casos excepcionales y lo que no se automatiza (B5, B6, B7)
Cerrado 2026-12-09. Fuentes: rondas 1-3 de este archivo, Evidencias/04 y 07. [DICHO POR DIEGO salvo que se indique]

### Línea base de tiempos y errores (B5)
| Proceso | Frecuencia | Volumen | Tiempo | Dónde se va el tiempo | Errores / reprocesos |
|---|---|---|---|---|---|
| A Crear y rendir contratos | Mensual | 20-30 (pico: 300 una vez) | 2-4 h por tanda | Armar y cotejar el Excel (SECOP vs base de Neyla); cambiar de programa; firmas; comprimir PDF | Pegar un dato equivocado en SIA y recargar (poco frecuente) |
| B Informes | Días 1, 5, 10…30 | Sin cifra | "No demora mucho" (carga en SIA 2-4 h acumulada, Ev. 04) | Cambiar de programa | Casi ninguno; informes partidos (Parte1/Parte2) ya resueltos |
| C Egresos | Dentro de 3 días hábiles del pago | Tandas desde GIDI | ≈ 1 h por tanda (antes del piloto) | Ver Evidencias/07 | Ver Evidencias/07; piloto en curso (hilo 1) |
| D Liquidación en SIA | Mensual | 10-20; ≈ 100 a fin de año | ≈ 30 min por cada 10 | Leer cada acta escaneada y anotar valores y fecha | Pegar mal algún dato (poco); cuidado en terminaciones anticipadas |
| D Cierre en SECOP y liberaciones | Según contratos terminados | — | Rápido | Esperar documentos (certificado de Neyla) | Ninguno señalado |

Total mensual aproximado sin egresos: 3 a 6 h, más días pico a fin de año. [HIPÓTESIS de Claude, suma de lo dicho]

### Casos excepcionales (B7)
- Terminación anticipada: se trabaja contrato por contrato; cambia la fecha en el Prototipo (informes) y en la
  liquidación aparece saldo por ejecutar (> 0). Es el caso que pide más cuidado.
- Vigencias futuras: se trabajan de forma individual.
- Prórrogas: las hace Neyla.
- Informe dividido por tamaño: Parte1 / Parte2.
- CDP mayor que RP: liberación con certificado de Neyla.
- Adiciones sin CDP registrado en el Prototipo (Evidencias/04, egresos).
Ninguno es frecuente; Diego prefiere tratarlos a mano fuera de la tanda. Un programa solo debería
**detectarlos y apartarlos**, no resolverlos. [PROPUESTA]

### Lo que no conviene automatizar (B6)
1. Carga en SIA Observa (crear, rendir, informes, liquidar): ya mecanizada con ENLACES y PEGADOR y a Diego
   le gusta así. Además es un portal con sesión (riesgo y términos de uso).
2. Marcado de pagos y cierre en SECOP: ágil con su método.
3. Revisión de firmas: la decide Diego. Se admite ayuda para señalar espacios de firma vacíos (C1, hilo 4).
4. Qué hacer cuando SECOP y la base de Neyla no coinciden: decisión de Diego.
5. Casos excepcionales: tratamiento individual.
La liquidación en SIA no implica decisión jurídica (dicho por Diego): es transcripción del acta.

### Dónde está el ahorro, en orden [HIPÓTESIS de Claude, para el diagnóstico D1]
1. Armar y cotejar el Excel de contratos nuevos (A pasos 1-4): lo que más tiempo toma; determinista.
2. Menos cambios de programa en A y B (reutilizar el método del piloto de nombres, P5).
3. Revisión de firmas (C1).
4. Compresión de PDF por debajo de 4.000 KB.
5. Lectura de actas de liquidación a fin de año (OCR con revisión, o cruce con egresos).
Nada de esto se abre antes de cerrar el piloto de egresos (puerta de cierre).
