# Evidencia 12 · Respuesta de ChatGPT al encargo G2 (contratación de ESE y minutas en Word)

Fecha: 2026-12-13 · Registró: Claude · Fuente: respuesta de ChatGPT pegada por Diego en el proyecto (≈52 000 caracteres, secciones 1 a 17, **llegó completa**).
Marcas: **[CHATGPT]** lo dice ChatGPT · **[CLAUDE]** lo comprobé o es mi opinión · **[POR VERIFICAR]** pendiente.

## 1. Resumen de lo que dice ChatGPT

### Parte I · Régimen contractual de las ESE
- [CHATGPT] Las ESE contratan por derecho privado (Ley 100 de 1993, art. 195 num. 6), con principios de la función pública y reglas del Ministerio de Salud. Señala que la Res. 5185 de 2013 cita por error el art. 194.
- [CHATGPT] La Res. 5185 de 2013 (lineamientos para que cada ESE adopte su estatuto) fue modificada por la **Res. 1440 de 2024** (arts. 9, 10 y 16) y por la **Res. 2053 de 2025** (art. 9).
- [CHATGPT] Otras normas: Ley 1150 art. 13; Ley 1438 art. 76; Ley 1474 arts. 83-84 (supervisión); Ley 1712 (transparencia); Ley 2195 de 2022 arts. 53 (SECOP II) y 56 (documentos tipo). Complementarias: Ley 996 (garantías electorales), 594 (archivo), 1581 (datos), 527 (mensajes de datos), Decreto 111 (presupuesto). Conceptos de Colombia Compra Eficiente C-912/2025, C-221/2026 y C-207/2026; Circular 006/2025.
- [CHATGPT] Cada ESE tiene su propio estatuto y manual: el sistema debe tener **reglas configurables por entidad, vigencia, modalidad y tipo de contrato**, con historial de versiones. Trae una lista de qué revisar en el manual de cada ESE.

### Parte II · Minutas en Word
- [CHATGPT] Opciones evaluadas: combinación de correspondencia, controles de contenido de Word, VBA, **pywin32 controlando Word** (nueva, la que más recomienda por fidelidad de formato), python-docx (MIT; advierte que reemplazar `paragraph.text` borra el formato), docxtpl (LGPL-2.1), Open XML SDK (MIT), Docxtemplater (MIT/GPL; módulos avanzados de pago, descartable por ser JavaScript).
- [CHATGPT] Orden de prueba: 1) controles de contenido + pywin32; 2) docxtpl para lotes grandes; 3) combinación de correspondencia para formatos simples. No son excluyentes; Diego solo vería "contrato → minuta → documentos a generar".
- [CHATGPT] Propone **correspondencia cruzada** entre Prototipo, CDP/RP y minuta con tipos de campo (debe coincidir, puede diferir con justificación, regla presupuestal, no aplica, pendiente). No corregir nada en automático; un CDP mayor que el contrato no es error por sí mismo.
- [CHATGPT] Antes de elegir motor, auditar en el Prototipo: columnas de origen, fórmulas, macros, fiabilidad, relaciones, vigencias 2026/2027, contextos por entidad. Leer el .xlsm por copia; no dejar que una biblioteca sobrescriba el original.
- [CHATGPT] Prueba técnica para Codex con 6 documentos (designación de supervisor, acta de inicio, estudios previos, contrato PS, contrato complejo, acta de liquidación) y 14 criterios (original intacto, membrete, encabezados, estilos, numeración, tablas multipágina, controles, cláusulas condicionales, sin campos sueltos, valores correctos, editable, sin aviso de reparación, revisión antes de aprobar).
- [CHATGPT] Limitaciones que reconoce: no vio el manual de la ESE, ni minutas reales, ni el Prototipo; no verificó versiones exactas de bibliotecas ni la licencia completa de pywin32; posibles cambios de 2026 no buscados a fondo.

## 2. Contraste de Claude

| Punto | Estado | Nota |
|---|---|---|
| Res. 1440/2024 modifica la 5185/2013 | [CLAUDE] confirmado que existe y trata contratación de ESE (MinSalud, normograma Supersalud) | Falta leer el texto exacto de los artículos modificados antes de usarlo en reglas |
| Res. 2053/2025 modifica la 5185/2013 | [CLAUDE] confirmado que existe en MinSalud y Supersalud | Igual: leer el artículo 9 vigente |
| Conceptos CCE 2025-2026 y Circular 006/2025 | [POR VERIFICAR] | Solo interpretativos; no bloquean nada |
| Estatuto y manual de contratación de la Clínica Girón | [POR VERIFICAR] | **Pieza clave.** Hay que conseguirlo (Diego o web de la ESE). Sin él no se fija ninguna regla |
| pywin32 + Word como opción principal | [CLAUDE] de acuerdo como candidato | Ventaja: Word hace el trabajo, el formato no se rompe. Costo: necesita Word abierto, es más lento y frágil en lotes. Se decide con la prueba sobre minutas reales, no antes |
| docxtpl | [CLAUDE] sigue siendo candidato | Bueno para lotes; con controles de contenido o etiquetas en la plantilla |
| Correspondencia cruzada con tipos de campo | [CLAUDE] de acuerdo; encaja con el hilo 5 (cruces de datos) | El diccionario del Prototipo (Evidencias/11) ya da las columnas de origen |
| Leer el Prototipo por copia | [CLAUDE] ya es regla del proyecto | Sin cambios |
| Revisar MINUTARIO antes de diseñar | [CLAUDE] coincide con lo pendiente | Primer paso del hilo 6 |

## 3. Conclusión para el plan
- G2 queda **respondido y registrado**. C2 pasa a 🔶: falta el manual de la ESE, ver MINUTARIO y la prueba con minutas reales.
- Nada de esto se implementa en la etapa 1. Es insumo para el hilo 6 (minutas y contratación ESE), que va después del 3 según D-11.
- Lo que se necesitará de Diego cuando llegue el hilo 6 (no ahora): el estatuto/manual de contratación de su ESE y 3 a 6 minutas reales autorizadas para trabajar sobre copias.
