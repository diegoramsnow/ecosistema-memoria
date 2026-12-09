# Checklist maestro del ecosistema (sigue el Prompt maestro v0.4)

Actualizado: 2026-12-09 · Claude. Este es el mapa de TODO el proyecto. `Estado.md` dice qué se hace hoy;
este archivo dice dónde estamos frente al encargo completo. Se actualiza al cerrar cada tarea.

Leyenda: ✅ hecho (con evidencia) · 🔶 en curso · ⬜ pendiente · ⏸ aplazado por decisión · ⏩ adelantado de una etapa posterior

## Cómo encaja lo de egresos
El encargo pedía que la etapa 1 solo diagnosticara y que el piloto fuera la etapa 3. Diego aprobó
adelantar un piloto (D: tarjeta 2026-12-08 "Sí, empecemos la prueba") porque el ahorro era claro.
Ese piloto (nombres y rutas sin IA, egresos de GIDI) es ⏩ etapa 3. No cierra la etapa 1: el
diagnóstico sigue abierto en los frentes B, C y D de abajo.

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
| A2 | Matriz de capacidades y clasificación (conservar, coordinar...) | 🔶 | Provisional en 02; falta tabla final por programa |
| A3 | Auditoría de Prototipo 2026 (§4.2) | ✅ estructura · ⬜ fiabilidad de datos con Diego | Evidencias/03 |
| A4 | Respaldo antes de tocar nada | ✅ | Estado.md, sección Respaldo |
| A5 | Interfaz JSON de VIGÍA confirmada (§4.1) | ⬜ | Leer esquema real en su código |

## Etapa 1 · Frente B · Procesos reales
| # | Punto | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| B1 | Mapa A crear/rendir contratos | 🔶 | Evidencias/04; Diego debe validarlo |
| B2 | Mapa B informes | 🔶 | Evidencias/04; validar |
| B3 | Mapa C egresos | ✅ | Evidencias/07 (validado con Diego) |
| B4 | Mapa D cierre y liquidación | ⬜ | Diego: "lo otro en que más demoro es liquidando" |
| B5 | Línea base de tiempos | 🔶 | Evidencias/04 (egresos ~1 h, informes 3-5 h, SIA 2-4 h); faltan errores y reprocesos |
| B6 | Qué NO conviene automatizar (revisión jurídica) | ⬜ | Revisión de firmas, decisiones de liquidación |

## Etapa 1 · Frente C · Investigación tecnológica (§4.3 a §4.9)
| # | Línea | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| C0 | Revisión crítica del catálogo de ChatGPT | ✅ 1.ª pasada | Evidencias/01 |
| C1 | §4.3 Base documental, OCR, detección de firmas | ⬜ | Prioridad 1 (Diego pidió revisar firmas). Encargo ChatGPT G1 abajo |
| C2 | §4.4 Contratación ESE y minutas DOCX | ⬜ | Prioridad 2 (Diego hará minutas). Encargo ChatGPT G2 abajo |
| C3 | §4.5 Correspondencia cruzada (Prototipo, SECOP, Neyla, SIA) | 🔶 | Parte resuelta en piloto (CDP/RP). Falta mapa de fuentes por dato |
| C4 | §4.6 Contextos y seguridad, normativa de datos | ⬜ | Después de C1-C2 |
| C5 | §4.7 Pantallas y tablet Lenovo | ⏸ | Banco de ideas; no bloquea |
| C6 | §4.8 Portabilidad, costos, restauración | 🔶 | Respaldo hecho; falta plan de restauración en PC limpio |
| C7 | §4.9 Buscador SECOP II / Datos Abiertos | ⏸ | Investigación breve en G3; construcción después |

## Etapa 1 · Frente D · Consolidación
| # | Punto | Estado | Evidencia / siguiente acción |
|---|---|---|---|
| D1 | Diagnóstico breve para Diego + documentación técnica | ⬜ | Cuando B y C1-C2 estén |
| D2 | Alternativas comparadas (coordinar, integrar, sustituir) | ⬜ | |
| D3 | Revisión independiente del diagnóstico por ChatGPT | ⬜ | Encargo G4, al final |
| D4 | Aprobación de Diego para cerrar etapa 1 | ⬜ | |

## ⏩ Piloto adelantado (etapa 3): nombres y rutas sin IA
| # | Punto | Estado | Evidencia |
|---|---|---|---|
| P1 | 4 reglas de ChatGPT en código, con pruebas | ✅ | Piloto-nombres/, Evidencias/06 |
| P2 | Integración en NOMBRES (E02, E03, E03b, E04) | ✅ | Informes de Codex 2026-12-08/09; rama `e03-egresos-gidi` |
| P3 | Prueba real con la próxima tanda de egresos | ⬜ | Diego, instructivo del 2026-12-09 |
| P4 | Commit en MIMI-OS y .exe nuevo | ⬜ | Tras P3 aprobado |
| P5 | Mismo método para contratos e informes en uso real | ⬜ | Tras P3 |

## Reparto en hilos (propuesta 2026-12-09, Diego pidió separar)
Cada hilo lee este checklist y Estado.md al empezar y devuelve sus hallazgos aquí y en Evidencias.
| Orden | Hilo | Cubre | Estado |
|---|---|---|---|
| — | Diagnosticar el ecosistema digital de Diego (este) | Coordinación, checklist, frente A, frente D | Activo |
| — | Terminar herramienta de egresos | P3-P5: prueba real, commit, .exe | Abierto 2026-12-09 |
| 1 | Validar procesos de contratos, informes y liquidación | B1, B2, B4, B5, B6 (entrevista corta y mapas) | Propuesto |
| 2 | Revisión de documentos y firmas | C1 (§4.3) con encargo G1 de ChatGPT | Propuesto |
| 3 | Minutas y contratación de ESE | C2 (§4.4) con encargo G2; MINUTARIO | Propuesto |
| 4 | Prototipo 2026: fiabilidad de datos y plantilla del año siguiente | A3 parte 2, C3 (§4.5), plantilla | Propuesto |
| 5 | Portabilidad y restauración | C6 (§4.8) | Más adelante |
| — | SECOP, tablet, finanzas | C5, C7 | Aplazado (banco de ideas) |

## Otros pendientes registrados
- P-04 Retirar SECUENCIADOR (propuesta, sin ejecutar).
- Plantilla del Prototipo para el año siguiente, replicable por entidad (fin de año).
- Preguntas abiertas de Estado.md (dos carpetas "Contratos 2026", terminados.xlsm, MINUTARIO).

## Uso de ChatGPT clásico: ayudante de Claude y revisor independiente (D-09)
Dos roles: (1) ayudante para consultas puntuales (GitHub, internet, normas, licencias, comparaciones);
(2) revisor independiente de planes y diagnóstico. Flujo: Claude escribe el encargo Gn aquí → Diego lo
pega en el chat "Ayudante de Claude" de ChatGPT → Diego trae la respuesta → Claude verifica y registra en
Evidencias como "fuente: ChatGPT, fecha". No es aprobación obligatoria. Presentación de contexto para
ChatGPT: Evidencias/08 (se renueva cuando cambie mucho el proyecto).

| Encargo | Tema | Estado |
|---|---|---|
| G0 | Informe de avance y preguntas (Evidencias/08) | Enviado a Diego 2026-12-09 |
| G1 | Base documental y firmas | Listo para pegar |
| G2 | ESE y minutas Word | Listo, después de G1 |
| G3 | SECOP II | Listo, aplazado |
| G4 | Revisión del diagnóstico | Al final |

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
