# Propuesta de piloto · Nombres y rutas sin IA · v0.1 · 2026-12-08 (Claude)

Estado: PROPUESTA, requiere aprobación de Diego para pasar a etapa 3 (prueba aislada).

## Por qué este
- El ciclo NOMBRES → ChatGPT (4 reglas) → NOMBRES → Prototipo `Proc_Egresos` → RUTAS aparece en
  los procesos A, B y C (Evidencias/04). Diego atribuye a "renombrar y demás" 2 a 4 h por carga
  en SIA y buena parte de las 3 a 5 h mensuales de crear y rendir.
- Las 4 reglas son deterministas (están escritas con tablas de casos). No requieren IA.
- Riesgo bajo: el piloto solo propone nombres y rutas; mover/renombrar lo siguen haciendo
  NOMBRES y RUTAS, que ya tienen "no sobrescribir" y "deshacer último lote".
- Se descarta como primer piloto: egresos completos (ya ≈1 h), liquidación (requiere leer actas
  escaneadas: OCR, más riesgo; candidata a segundo piloto), llenado de SIA/SECOP (portales con
  sesión; fuera de alcance).

## Alcance
Entrada: el listado que hoy produce NOMBRES al escanear (o una columna pegada), el comando
(Contratos / Informes / Extraer cuentas / Egresos) y, para egresos, contrato y fecha.
Salida: misma cantidad de filas, en el mismo orden, con: nombre nuevo · ruta destino ·
estado (OK / revisar / vacío) · motivo. Filas no reconocibles quedan vacías y marcadas, nunca
inventadas. Rutas: se calculan leyendo los nombres reales de las carpetas en
`C:\Users\ASUS\Documents\Contratos 2026` (no se inventan nombres de contratistas).
Fuera de alcance: mover archivos, tocar el Prototipo, SIA, SECOP, GIDI.

## Diseño
- Núcleo de reglas en Python (mismo entorno que MIMI-OS), con las 4 reglas como datos y casos
  de prueba tomados literalmente de las reglas de ChatGPT (tablas de ejemplos).
- Integración preferida: nueva acción dentro de NOMBRES ("Proponer nombres con regla…"),
  en lugar de un programa nuevo. Exporta también el formato que RUTAS ya lee.
- Sin red, sin IA, sin tokens.
- Reparto: Claude escribe y prueba el núcleo de reglas; Codex lo integra en NOMBRES (UI,
  publicación) en Windows; Claude revisa contra este plano.

## Pruebas y aceptación
1. Pruebas automáticas: todos los ejemplos de las 4 reglas + casos borde (Parte1/2, ABONO,
   CP-TC sin guion, .pdf.pdf, filas separadoras, duplicados).
2. Prueba con historia real (copias): 3 tandas pasadas por regla donde exista el listado de
   entrada y el resultado que Diego aceptó. Meta: ≥ 98 % de filas idénticas; 0 desplazamientos
   de fila; toda diferencia explicada.
3. Prueba en uso: una tanda real de informes y una de egresos sobre copia de las carpetas.
   Meta: de escaneo a lista revisada en ≤ 10 min por 50 archivos; Diego no abre ChatGPT.
4. Ningún archivo movido por el piloto (verificado por hash antes/después).

## Reversión
El piloto no mueve nada. Si falla, se vuelve al flujo actual con ChatGPT. La integración en
NOMBRES se hace en rama Git aparte y con respaldo previo; se revierte con la etiqueta.

## Datos que hacen falta
Pares entrada/salida de tandas pasadas (listados de NOMBRES y respuestas aceptadas de
ChatGPT). Pueden estar en los Excel que NOMBRES exporta o en el historial de ChatGPT de Diego.

## Pendientes paralelos del diagnóstico (no bloquean el piloto)
Investigación de minutas (MINUTARIO frente a alternativas, §4.4), detección de trazo en firmas,
apoyo para liquidación, plantilla del Prototipo.
