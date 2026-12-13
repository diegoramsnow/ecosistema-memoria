# Evidencia 20 · Respuesta de ChatGPT al encargo G4 (revisión independiente del diagnóstico D1 v1.1)

Fecha: 2026-12-13 · Registró: Claude · Fuente: respuesta pegada por Diego (completa, secciones 1-9).
Concepto de ChatGPT: **favorable con condiciones**. Recomienda cerrar la etapa 1 sin abrir otra investigación general.
Marcas: [ACEPTO] se incorpora · [MATIZO] se incorpora en parte, con motivo · [NO ACEPTO] con motivo.

| # | Observación de ChatGPT | Decisión de Claude |
|---|---|---|
| 1 | D1 tenía contradicciones: §5 y §6 seguían pidiendo E10 y respaldo ya hechos | [ACEPTO] Corregido en D1 v1.2 |
| 2 | "Todo el software es gratuito y libre" es falso (Windows y Office son propietarios) | [ACEPTO] Nueva redacción: "no hace falta comprar nada nuevo; se usan las licencias que ya tienes y software libre" |
| 3 | "Equipo bien para todo" es demasiado categórico (no se ha probado OCR masivo) | [ACEPTO] Matizado |
| 4 | Línea base de tiempos incoherente: Ev/04 decía 3-5 h crear/rendir + 2-4 h SIA; D1 decía 3-6 h total | [ACEPTO] Error mío: la suma de lo dicho por Diego da unas **6 a 10 h/mes** sin egresos. Corregido y marcado como estimación que se medirá en cada desarrollo |
| 5 | Regla del año de egresos falla en casos límite (egresos viejos, procesar en junio un egreso de mayo de 2026, bisiesto) | [MATIZO] La regla es correcta para el proceso real: Diego registra los egresos **dentro de 3 días hábiles del pago** (Ev/10), y con esa condición la fecha siempre cae pocos días antes del proceso. Los casos de ChatGPT exigen procesar con meses de atraso. Se confirma con una pregunta a Diego. La idea de guardar el año completo en el nombre que genera NOMBRES (GIDI trae la fecha completa) se anota como mejora futura, no urgente |
| 6 | Robocopy puede sobrescribir una copia sana con un archivo dañado; no hay versiones | [ACEPTO] Riesgo real. El Prototipo ya guarda versiones solas (carpeta Versiones en C: y Drive). Para los expedientes: **copia mensual con fecha** en el disco (caben unas 20) → va en E12 |
| 7 | Falta copia en otro lugar físico (robo, incendio) | [ACEPTO] Sin costo: guardar el disco en un lugar distinto al computador. Pregunta a Diego. Queda documentado como riesgo residual |
| 8 | Cifrar el disco con BitLocker To Go (incluido en Windows 11 Pro) y guardar la clave aparte | [ACEPTO como opción] Decide Diego: si pierde la clave, pierde el respaldo |
| 9 | Prueba de recuperación periódica | [ACEPTO] Prueba de restauración de una muestra en E12. La reinstalación completa de programas queda para el hilo 7 |
| 10 | Autorización institucional para tener expedientes en equipo y disco personales (Ley 1581, art. 4 g y h) | [ACEPTO] Pregunta a Diego. No bloquea nada |
| 11 | Más riesgos: corrupción del Prototipo, automatizaciones con errores, dependencia de las IA, pérdida de la memoria, diferencias entre fuentes | [ACEPTO en parte] Se añaden a la tabla de riesgos con su control actual: el Prototipo tiene versiones automáticas; las automatizaciones siempre llevan vista previa y la decisión es de Diego; las herramientas funcionan sin IA; la memoria está en GitHub y en el PC |
| 12 | Prioridades: adelantar liquidaciones; ampliar la detección de firmas a documentos faltantes | [MATIZO] Liquidaciones ≈5 h solo a fin de año: sube un puesto, pero el cruce SECOP-Neyla sigue primero (ChatGPT coincide). Firmas + documentos faltantes: aceptado como un solo frente |
| 13 | Automatización asistida en SIA y SECOP | [NO ACEPTO por ahora] Diego dijo expresamente que le gusta su método (B6). Se reabre solo si él lo pide |
| 14 | Cruce SECOP-Neyla con 6 tipos de resultado (coincide, formato, justificada, relevante, no localizado, duplicado) | [ACEPTO] Va al diseño del siguiente desarrollo |
| 15 | Preguntas para Diego (12) | [MATIZO] Se hacen ahora solo 4. El resto, cuando toque cada desarrollo |

Verificación de Claude: Windows 11 Pro trae BitLocker To Go [V: E09 confirmó la edición Pro]; los 15 GB gratuitos de
Google no aplican porque H: tiene 100 GB [V: E09]. Sus enlaces oficiales (Robocopy, BitLocker, Google, Ley 1581) se
dan por correctos en lo general y no se revisaron uno por uno.
