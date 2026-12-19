# Checklist maestro del ecosistema (sigue el Prompt maestro v0.4)

Actualizado: 2026-12-09 (hilo 3) · Claude. Este es el mapa de TODO el proyecto. `Estado.md` dice qué se hace hoy;
este archivo dice dónde estamos frente al encargo completo. Se actualiza al cerrar cada tarea.

Leyenda: ✅ hecho (con evidencia) · 🔶 en curso · ⬜ pendiente · ⏸ aplazado por decisión · ⏩ adelantado de una etapa posterior

## Cómo encaja lo de egresos
El encargo pedía que la etapa 1 solo diagnosticara y que el piloto fuera la etapa 3. Diego aprobó
adelantar un piloto (D: tarjeta 2026-12-08 "Sí, empecemos la prueba") porque el ahorro era claro.
Ese piloto (nombres y rutas sin IA, egresos de GIDI) es ⏩ etapa 3. No cierra la etapa 1: el
diagnóstico sigue abierto en los frentes B, C y D de abajo.

## Puerta de cierre de pilotos (adoptada 2026-12-09, propuesta de ChatGPT, Evidencias/09)
Ningún piloto se da por cerrado sin: 1) procedimiento real confirmado por Diego · 2) versión identificable
entregada por Codex · 3) prueba técnica en ventana real con casos normales y excepcionales · 4) prueba de
Diego en una tanda real · 5) medición de tiempo y errores antes/después · 6) cierre documentado y vuelta al
diagnóstico. **No se abre un desarrollo nuevo mientras haya un piloto sin cerrar.**

## Criterios de cierre de la etapa 1 (11 de 11 · ETAPA 1 CERRADA el 2026-12-13, D-18)
- [x] Inventario de programas validado por Diego (usos confirmados, D-14 a D-16)
- [x] Matriz de capacidades y redundancias terminada (A2, Evidencias/13; 2 usos por confirmar con Diego en D1)
- [x] Procesos cotidianos validados por Diego (B1, B2)
- [x] Liquidación documentada (B4)
- [x] Prototipo 2026 comprendido funcional y técnicamente (A3 + diccionario; dudas resueltas en D-14, D-16, D-17)
- [x] Piloto de egresos probado y cerrado con la puerta de cierre (cerrado 2026-12-13; P5 sigue para contratos e informes)
- [x] Alternativas documentales investigadas y comparadas (C1, Evidencias/09; la prueba con Windows Search queda para el hilo 4)
- [x] Seguridad, portabilidad y restauración documentadas (C4, C6, Evidencias/14; restauración se prueba en hilo 7)
- [x] Necesidades priorizadas (Evidencias/15, propuesta para D1)
- [x] Decisiones pendientes y riesgos identificados (Evidencias/15)
- [x] Informe de diagnóstico revisado y aprobado por Diego (D1 v1.2, D-18)

## §3 Memoria mínima
| # | Punto | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| 3.1 | Memoria externa versionada | ✅ | Este repo (D-06). README, Estado, Decisiones, Evidencias |
| 3.2 | Resumen de reanudación para hilos nuevos | ⬜ | Escribir `Reanudar.md` (1 página) |
| 3.3 | Distinguir hechos / dichos / hipótesis en cada evidencia | 🔶 | Aplicado en 01-04; revisar 05-07 |

## Etapa 1 · Frente A · Inventario
| # | Punto | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| A1 | Inventario de programas (13) | ✅ | Evidencias/02 |
| A2 | Matriz de capacidades y clasificación (conservar, coordinar...) | ✅ | Evidencias/13 (tabla final). Confirmar uso de MINUTARIO, GENERADOR y RUTAS en D1 |
| A3 | Auditoría de Prototipo 2026 (§4.2) | ✅ estructura, calidad de datos y respuestas de Diego (D-12) | Evidencias/03 y 11 |
| A4 | Respaldo antes de tocar nada | ✅ | Estado.md, sección Respaldo |
| A5 | Interfaz JSON de VIGÍA confirmada (§4.1) | ✅ | Evidencias/17 §3 (esquema vigia-avisos/1 verificado en código) |
| A6 | Inventario de equipos (PC: CPU, RAM, disco, Windows, Office) | ✅ | Evidencias/17 §1 |
| A7 | Registro de versiones instaladas (qué .exe es el vigente) | ✅ | Evidencias/17 §2: anclado OK; acceso de Inicio roto y uno de julio abren versiones viejas |
| A8 | Diccionario de datos del Prototipo (qué es cada columna, de dónde sale) | 🔶 | Borrador en Evidencias/11 §1; significados [I] por confirmar con Diego |
| A9 | Dependencias y licencias de lo que ya usamos | ✅ | Evidencias/17 §4: todo libre, sin costo |

## Etapa 1 · Frente B · Procesos reales
| # | Punto | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| B1 | Mapa A crear/rendir contratos | ✅ | Validado por Diego 2026-12-09 (Evidencias/10, ronda 1) |
| B2 | Mapa B informes | ✅ | Validado por Diego 2026-12-09 (Evidencias/10, ronda 2) |
| B3 | Mapa C egresos | ✅ | Evidencias/07 (validado con Diego) |
| B4 | Mapa D cierre y liquidación | ✅ | Documentado y confirmado (Evidencias/10, ronda 3): ≈30 min/10 contratos, actas escaneadas |
| B5 | Línea base de tiempos | ✅ | Tabla en Evidencias/10 §Síntesis (tiempos, volúmenes, errores, reprocesos) |
| B6 | Qué NO conviene automatizar (revisión jurídica) | ✅ | Evidencias/10 §Síntesis: SIA, SECOP, firmas, discrepancias, casos raros |
| B7 | Casos excepcionales por proceso | ✅ | Evidencias/10 §Síntesis; se tratan a mano, un programa solo los apartaría |

## Etapa 1 · Frente C · Investigación tecnológica (§4.3 a §4.9)
| # | Línea | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| C0 | Revisión crítica del catálogo de ChatGPT | ✅ 1.ª pasada | Evidencias/01 |
| C1 | §4.3 Base documental, OCR, detección de firmas | 🔶 | G1 respondido (Evidencias/09): evaluar Windows Search → Recoll+Tesseract → módulo propio. Índice = dato sensible |
| C2 | §4.4 Contratación ESE y minutas DOCX | 🔶 | G2 respondido (Evidencias/12). Falta: manual de la ESE, revisar MINUTARIO, prueba con minutas reales (hilo 6) |
| C3 | §4.5 Correspondencia cruzada (Prototipo, SECOP, Neyla, SIA) | 🔶 | Parte resuelta en piloto (CDP/RP). Falta **mapa de fuentes por dato** (qué fuente prevalece, con Diego) |
| C4 | §4.6 Contextos y seguridad, normativa de datos | ✅ | Evidencias/14 §1: todo local, nada de terceros a IA ni GitHub |
| C5 | §4.7 Pantallas y tablet Lenovo | ⏸ | Banco de ideas; no bloquea |
| C6 | §4.8 Portabilidad, costos, restauración | ✅ | Plan en Ev/14 §4; programas en Drive (Ev/17); expedientes en disco de 1 TB con actualización de un clic (Ev/19). La prueba de restauración en un PC limpio queda para el hilo 7 |
| C7 | §4.9 Buscador SECOP II / Datos Abiertos | ⏸ | Investigación breve en G3; construcción después |

## Etapa 1 · Frente D · Consolidación
| # | Punto | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| D1 | Diagnóstico breve para Diego + documentación técnica | ✅ | Evidencias/16 v1.2 aprobado |
| D2 | Alternativas comparadas (coordinar, integrar, sustituir) | ⬜ | |
| D3 | Revisión independiente del diagnóstico por ChatGPT | ✅ | G4 respondido: favorable con condiciones (Evidencias/20); D1 v1.2 lo incorpora |
| D4 | Aprobación de Diego para cerrar etapa 1 | ✅ | D-18, 2026-12-13 |

## ⏩ Piloto adelantado (etapa 3): nombres y rutas sin IA
| # | Punto | Estado | Evidencia |
|---|---|---|---|
| P1 | 4 reglas de ChatGPT en código, con pruebas | ✅ | Piloto-nombres/, Evidencias/06 |
| P2 | Integración en NOMBRES (E02, E03, E03b, E04) | ✅ | Informes de Codex 2026-12-08/09; rama `e03-egresos-gidi` |
| P3 | Prueba real con la próxima tanda de egresos | ✅ | 2026-12-10: tanda real 26-02433 a 26-02456 con 2.3.0-prueba, 24/24 bien, ejecutada por Diego. PARTIR no se usó (nombres largos incómodos) → E06. |
| P3b | Encargo E06: NOMBRES 2.3.0 definitivo de punta a punta (D-13) | ✅ | 2026-12-10: publicado en el Centro, 204+28 pruebas, prueba en ventana, revisado OK. |
| P3a | Acceso aparte «NOMBRES · PRUEBA EGRESOS» en el Centro (E05) | ✅ | Codex 2026-12-09: exe aparte `entrega\Centro Documental Pixel\apps\nombres_prueba_egresos`, tarjeta en catalogo_apps.json, commit 28bc66f en e03-egresos-gidi, 181+28 pruebas, prueba real 45 egresos. Revisado OK por Claude. Respaldo en docs\archive\respaldo_antes_E05. Detalle menor: en 2.2.0 la barra queda en «Procesando» tras exportar (ya existía). |
| P4 | Commit en MIMI-OS y .exe nuevo | ✅ | 2026-12-10: commit 73f899e, merge a main b4ea5e5, etiqueta nombres-v2.3.0 (local, sin push); exe 2.3.0 en entrega\Centro Documental Pixel |
| P4b | Medir la próxima tanda real con el flujo completo y cerrar el piloto | ✅ | 2026-12-11: segunda tanda real hecha, Diego: «bastante ágil», ≈30 min o menos (antes ≈1 h: ahorro ≈50 %). 4 ajustes → E07 |
| P4c | Encargo E07: lista de chequeo del plan, ENLACES con nombres finales, aviso de PDF abierto, PARTE 2 (NOMBRES 2.3.1) | ✅ | 2026-12-11 Codex: NOMBRES 2.3.1 publicado, 224+28 pruebas, prueba en ventana (29 capturas), main ca7a732, etiqueta nombres-v2.3.1. Revisado OK |
| P4d | Encargo E08: papelera segura en PARTIR (nunca borrado permanente) y Excel que no abre (2.3.2) | ✅ | 2026-12-12 Codex: NOMBRES 2.3.2, sin FOF_WANTNUKEWARNING y con PreDeleteItem que cancela todo borrado no reciclable (verificado en el código por Claude); 4a y 4b probados desde el Centro; 262 pruebas; main 67fb7af, etiqueta nombres-v2.3.2. Revisado OK |
| P4e | Usar 2.3.2 en la próxima tanda real y cerrar el piloto de egresos | ✅ | 2026-12-13: Diego, «todo perfecto, sin problemas». Piloto de egresos CERRADO (NOMBRES 2.3.2) |
| P5 | Mismo método para contratos e informes en uso real | ⬜ | Tras P3 |

## Reparto en hilos (orden aprobado por Diego, D-11, 2026-12-09)
Cada hilo lee este checklist y Estado.md al empezar y devuelve sus hallazgos aquí y en Evidencias.
| Orden | Hilo | Cubre | Estado |
|---|---|---|---|
| — | Coordinar el plan maestro del ecosistema (este) | Checklist, frentes A y D | Activo |
| 1 | Terminar herramienta de egresos | P3-P5 con la puerta de cierre | Cerrado 2026-12-13 |
| 2 | Validar procesos de contratos, informes y liquidación | B1, B2, B4-B7 | ✅ Hecho 2026-12-09 (Evidencias/10) |
| 3 | Prototipo 2026: diccionario de datos y plantilla 2027 | A3, A8, C3 | ✅ Diagnóstico hecho y respondido (Evidencias/11, D-12). Encargo a Codex para 2027 después de cerrar egresos |
| 4 | Revisión de documentos y firmas (+ fecha del informe final) | C1 | 🔶 E21 hecho (hojas ANTICIPADAS en Prototipo). Siguen E22 (HASTA + expediente, Codex) y E23 (firmas). Ev/30 |
| 5 | Correspondencia cruzada | C3 mapa de fuentes | Después de 3 |
| 6 | Minutas y contratación de ESE | C2, MINUTARIO, G2 | Después de 3 |
| 7 | Portabilidad y restauración | C6, prueba de restauración | Más adelante |
| — | SECOP, tablet, finanzas | C5, C7 | Aplazado (banco de ideas) |

## Otros pendientes registrados
- P-04 Retirar SECUENCIADOR (propuesta, sin ejecutar).
- Plantilla del Prototipo 2027: ✅ hecha en E10. Replicable por entidad: largo plazo.
- ✅ Año de egresos corregido en el libro 2026 y libro 2027 listo (E10, 2026-12-13, Evidencias/18). Falta: Diego corrige las filas 82 y 315 y prueba en la próxima tanda real.
- ✅ Respaldo temporal en Drive (E10) sustituido por el disco de 1 TB (E11).
- ✅ E11: expedientes (9.666 archivos, 25,9 GB) en D:\Respaldo-Diego, verificados con SHA-256, ACTUALIZAR RESPALDO.bat probado; temporal de Drive en la Papelera (Evidencias/19). Falta que Diego vacíe la Papelera de Drive.
- ✅ E12: SECUENCIADOR fuera, accesos viejos en cuarentena, PORTERO en Codex\PORTERO, libro 2027 en su sitio (Ev/21). Pendiente menor: .bat con Contratos 2027 cuando se conecte D:.
- ✅ CRUCE SECOP-Neyla → Carga_Contratos: CRUCE 1.0.0 en el Centro (E13 revisado OK, Ev/24; núcleo Ev/23; MIMI-OS main 76c0451). Manual en Instructivos/. Falta solo medir el tiempo en la próxima tanda real de Diego.
- ✅ LIQUIDAR 1.0.1 en el Centro (E14 Ev/27 + E14b; MIMI-OS main 84b68bd). Etapa cerrada 2026-12-14. Manual en Instructivos/. Falta medir tiempo en la tanda real de diciembre.
- ✅ LIQUIDAR 1.1.0 (E18, Ev/29; MIMI-OS main aaadd2d): pendientes de SIA y SECOP, revisión y marcado del Prototipo. Manual 1.1.0 en Instructivos/. Falta la primera tanda real.
- ✅ LIQUIDAR 1.2.0 (E19+E19b, Ev/29; MIMI-OS main d827b3a): columna ETAPA DE CIERRE, PONER AL DIA, carpeta en PARA SIA, cierre SECOP con SÍ. Manuales 1.2.0 en Instructivos/. Falta: primera puesta al día y tanda real con tiempo.
- ✅ E19c LIQUIDAR 1.2.1 (2026-12-19; Codex hasta su límite, terminado por Claude vía Remote Control a pedido de Diego):
  centavos exactos, cuadro ESTADO FINANCIERO visible en 51/53 actas (270 saldo 0; CP-TC-015 2.007,51 → 5999799249);
  190 pruebas; MIMI-OS main 86beac3; Prototipo real intacto. Manuales 1.2.1. Falta: primera tanda real con tiempo.
- ✅ Autoanálisis 2026-12-19 (Evidencias/31): hecho, lo que falta en orden y qué sigue (incluye arranque de 2027).
- ✅ Preparar 2027 (2026-12-19, Claude por Remote Control): libro 2027 con Consulta, SIA_BASICO, ANTICIPADAS Y ADICIONES,
  FECHA APROBACION LIQUIDACION y ETAPA DE CIERRE; CRUCE y LIQUIDAR listos eligiendo el libro. Falta: NOMBRES egresos para
  contratos 2027 (cambio de programa, antes de los primeros egresos 2027) y .bat de respaldo con Contratos 2027.
- ✅ Hoja Consulta (2026-12-18): consulta de contratos con casillas en el Prototipo 2026 (E20 de PROCESAR descartado por Diego). Respaldo e informe en Estado.md.
- Preguntas abiertas de Estado.md (dos carpetas "Contratos 2026", terminados.xlsm, MINUTARIO).

## Uso de ChatGPT clásico: ayudante de Claude y revisor independiente (D-09)
Dos roles: (1) ayudante para consultas puntuales (GitHub, internet, normas, licencias, comparaciones);
(2) revisor independiente de planes y diagnóstico. Flujo: Claude escribe el encargo Gn aquí → Diego lo
pega en el chat "Ayudante de Claude" de ChatGPT → Diego trae la respuesta → Claude verifica y registra en
Evidencias como "fuente: ChatGPT, fecha". No es aprobación obligatoria. Presentación de contexto para
ChatGPT: Evidencias/08 (se renueva cuando cambie mucho el proyecto).

| Encargo | Tema | Estado |
|---|---|---|
| G0 | Informe de avance y preguntas (Evidencias/08) | ✅ Respondido, Evidencias/09 |
| G1 | Base documental y firmas | ✅ Respondido, Evidencias/09 |
| G2 | ESE y minutas Word | ✅ Respondido 2026-12-13 (Evidencias/12) |
| G3 | SECOP II | Listo, aplazado |
| G4 | Revisión del diagnóstico | ✅ Respondido 2026-12-13 (Evidencias/20) |

### G1 · Base documental y detección de firmas (para C1)
```
Actúa como investigador independiente. Contexto: abogado en Colombia que gestiona expedientes de
contratos de una ESE en Windows 11, un solo usuario, carpetas por contrato con PDF escaneados
(estudios previos, CDP, RP, contrato, actas, informes, egresos). Requisitos: preferir software libre o
gratuito, funcionar en local sin servidor ni Docker, no mover los archivos (indexarlos donde están).
Necesito: (1) buscar por nombre y por contenido con OCR en español; (2) detectar documentos o firmas
faltantes. Distingue claramente "detectar una marca o espacio de firma vacío" de "validar una firma
digital". Para cada candidato da: nombre, enlace oficial, licencia exacta, última versión y fecha,
si funciona sin conexión, requisitos de PC, y una frase de por qué sirve o no. Máximo 4 por categoría.
Incluye opciones nativas de Windows/Office si son más simples. Marca lo que no pudiste verificar.
```

### G2 · Contratación de ESE y minutas en Word (para C2)
```
Actúa como investigador independiente en derecho público colombiano y ofimática. Contexto: ESE
(Empresa Social del Estado) con régimen especial de contratación (derecho privado con manual propio,
Ley 100 de 1993 art. 194-195 y Resolución 5185 de 2013, por verificar vigencia). Parte 1: lista las
normas y fuentes oficiales vigentes que rigen la contratación de las ESE, con enlace oficial y fecha de
la versión; señala qué cambió después de 2023 y qué debe verificarse en el manual de cada ESE. No
inventes artículos. Parte 2: herramientas para llenar minutas Word propias desde datos de Excel sin
dañar el formato (membretes, tablas, numeración, controles de contenido), editables al final. Compara
combinación de correspondencia de Word, controles de contenido, python-docx/docxtpl y otras opciones
libres: licencia, ventajas, límites con tablas multipágina y campos condicionales. Marca lo no verificado.
```

### G3 · SECOP II y Datos Abiertos (para C7, breve)
```
Investiga cómo consultar contratos de SECOP II por API en datos.gov.co (Socrata): conjuntos de datos
oficiales de contratos y procesos (identificador del conjunto), campos clave (NIT entidad, id contrato,
fechas), límites y paginación de la API SODA, frecuencia de actualización y términos de uso, y si existe
alternativa OCDS de Colombia Compra Eficiente. Da enlaces oficiales y fecha. Marca lo no verificado.
```

### G4 · Revisión del diagnóstico (para D3, al final)
Se preparará con el borrador del diagnóstico.
