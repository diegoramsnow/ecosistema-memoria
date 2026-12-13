# Evidencia 22 · Diseño v0.1 del CRUCE de contratos nuevos (SECOP ↔ base de Neyla → Carga_Contratos)

Fecha: 2026-12-13 · Claude · Estado: propuesta para Diego. Base: Ev/04 §A pasos 1-6, Ev/10 ronda 1 (lo que más tiempo
lleva), muestras de Diego (estructura, sin datos), encabezados reales de `Carga_Contratos` (Prototipo 2027, A:Z).

## Qué reemplaza (proceso A, pasos 1 a 6)
Depurar el export de Datos Abiertos, buscar el último número cargado, extraer datos de la base de Neyla, uniformar
números (reglas de ChatGPT), armar el enlace SECOP interno y comparar fechas y valores (hoy con ChatGPT).

## Entradas
1. El export de Datos Abiertos SECOP II, **sin depurar**: hoja Data, 60+ columnas, `Referencia del Contrato` y `ID Contrato`.
2. La base de Neyla, hoja `CONTRATOS 2026` (o la del año), 55 columnas, `NÚMERO DE CONSECUTIVO`.
3. El Prototipo (solo lectura de una copia), para saber qué contratos ya están cargados.

## Llave y normalización (verificado con las muestras)
- Neyla: `nnn-2026` (496), `CP TC nnn-2026` (39) y 1 caso con texto extra entre paréntesis.
- SECOP: `nnn-2026`, `CP TC`, `CPTC`, `CP-TC`, `CP SC`, `nnnn-2026` y algunos `CO1.PCCNTR…` en la referencia.
- Todo se lleva al formato del Prototipo: `001-2026` y `CP-TC-001-2026` (las reglas de nombres ya programadas en `reglas_documentales`).
- CDP de Neyla: `26-nnnnn` en casi todos los casos. Hay variantes (`/` con dos CDP, sin guion) que van a REVISAR.
- En Neyla, las fechas y los valores vienen como texto. Se leen con reglas fijas y, si no se pueden leer, el caso va a REVISAR.

## Salida: un solo Excel con 3 hojas
1. **PARA PEGAR**: las columnas A a Y de `Carga_Contratos`, en el mismo orden, solo con los contratos nuevos (los que
   no están en el Prototipo). El objeto se toma de Neyla. `Secop interno` se arma con la fórmula de siempre a partir
   del ID. Se pega en la fila 4 y se pulsa Crear contratos.
2. **REVISAR**: una línea por diferencia, con el tipo: fecha de firma o de inicio distinta; valor del contrato distinto
   (SECOP frente a Neyla); CDP mayor que RP (liberación pendiente, no es error); RP repetido (hay aviso desde E10);
   dato que no se pudo leer; supervisor con "encargo".
3. **NO ENCONTRADOS**: lo que está en SECOP y no en Neyla, o al revés.

## Lo que NO hace
No entra a SECOP ni a SIA, no modifica el Prototipo ni la base de Neyla, no decide qué dato vale: eso lo decide Diego.
Funciona sin IA.

## Cómo se construye (método del piloto)
Claude programa y prueba el núcleo (lectura, normalización, cruce, comparación) con las muestras. Codex lo pone como
tarjeta «CRUCE» en el Centro y lo prueba en la ventana real. Diego lo usa en su próxima tanda de contratos nuevos y
se mide el tiempo, que hoy es de 2-4 h por tanda.
