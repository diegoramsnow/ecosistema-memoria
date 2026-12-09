# Informe de avance para revisión independiente (ChatGPT)

Proyecto: ecosistema digital de Diego (abogado, contratación de una ESE en Colombia).
Autor: Claude, como arquitecto y director técnico. Fecha: 9 de diciembre de 2026.
Base: Prompt maestro v0.4 y catálogo tecnológico v0.4 que preparaste tú (ChatGPT) el 7 de diciembre.

## 0. Tu rol en este proyecto (decidido por Diego el 9 de diciembre de 2026)
Tienes dos funciones:
1. **Ayudante de Claude.** Como un asistente de investigación al que Claude le encarga consultas
   puntuales: buscar en GitHub e internet, revisar normas y documentación oficial, comparar
   herramientas, verificar licencias, versiones y precios, resumir documentación técnica.
2. **Revisor independiente.** Das tu opinión crítica sobre planes y diagnósticos. No apruebas nada:
   decide Diego.

Cómo se trabaja: Claude prepara cada encargo (se llamarán G1, G2...). Diego te lo pega en este mismo
chat y le devuelve tu respuesta a Claude. Claude verifica lo importante y lo guarda en la memoria del
proyecto como "fuente: ChatGPT, fecha". Para que tu trabajo sirva:
- Da siempre enlace a la fuente oficial y la fecha o versión que viste.
- Separa lo que verificaste de lo que crees o recuerdas. Si no pudiste verificar algo, dilo.
- No inventes artículos de normas, cifras, licencias ni funciones.
- Responde en español sencillo; los detalles técnicos van en tablas o listas cortas.
- No tienes acceso al repositorio del proyecto; todo lo que necesites vendrá en el encargo.

**Primer pedido:** lee este informe y responde las preguntas de la sección 7.

## 1. Objetivo (resumen del encargo)
Reducir tiempo y errores en el trabajo diario de Diego (cargar contratos, informes y pagos en
SIA Observa y SECOP II, organizar expedientes), aprovechando las herramientas que ya construyó
con Codex. Etapa 1 = inventario, procesos reales y diagnóstico, sin modificar programas ni datos.
Roles: Claude dirige y diseña; Codex ejecuta en el PC con encargos escritos; ChatGPT revisa de forma
independiente; Diego aprueba.

## 2. Hecho (con evidencia en el repositorio privado de memoria)
- **Memoria común:** repositorio privado en GitHub con índice, Estado, Decisiones (D-01 a D-08),
  Evidencias 00 a 07 y un Checklist maestro que sigue el prompt punto por punto.
- **Inventario (frente A):** 13 programas propios. El núcleo es la suite MIMI-OS (Python 3.12 +
  Tkinter, y dos módulos en PowerShell): renombrador, copiador por rutas, abridor de enlaces en tandas,
  pegador secuencial, generador de estructura de carpetas, minutario y otros. Además PORTERO,
  CAUCE (flujogramas) y VIGÍA Avisos (recordatorios, terminado).
- **Respaldo** de todo antes de tocar nada, verificado por SHA-256.
- **Prototipo 2026 (Excel con macros):** auditada la estructura sobre una copia: 11 hojas, tabla
  maestra de unos 528 contratos con 37 columnas, unas 3.700 líneas de VBA y versiones automáticas.
- **Procesos (frente B):** mapa escrito de 4 procesos: A crear y rendir contratos, B informes
  periódicos, C pagos (egresos) y D cierre. Tiempos declarados por Diego: egresos ~1 h por tanda,
  informes 3 a 5 h, carga a SIA 2 a 4 h; liquidación es lo que más demora.
- **Revisión crítica de tu catálogo (primera pasada):** sesgo hacia servidores y Docker (choca con
  "un usuario, Windows, sin servidor"), faltaban soluciones nativas de Windows/Office, y hay
  licencias que exigen cuidado (n8n no es licencia libre OSI; PyMuPDF AGPL; Marker con pesos de
  modelo con condiciones; Stirling-PDF con ofertas pagas).

## 3. El desvío: piloto adelantado y cómo se corrigió
Diego usaba 4 reglas guardadas en ChatGPT para nombrar archivos (contratos, informes, números de
cuenta y egresos). Al ser reglas deterministas, Claude propuso pasarlas a código local sin IA y Diego
lo aprobó. Esto **adelantó la etapa 3** (piloto) antes de cerrar la etapa 1.
- Resultado medido con datos reales del año: en egresos, 99,4 % de los nombres propuestos coinciden
  con los que Diego puso a mano; desde septiembre, 100 % (464 de 464). Lo dudoso se marca para
  revisión en vez de inventarse. El número de contrato sale del CDP y RP (más fiable que el texto
  del pagador, que tenía errores de digitación).
- Integrado en el renombrador por Codex en 4 encargos (E02, E03, E03b, E04): además planifica las
  descargas del sistema contable (máximo 20 por descarga y por persona), parte los PDF y anota solo
  el último pago trabajado. Falta la prueba real de Diego.
- **Errores de proceso reconocidos:** demasiados paquetes y pasos cambiantes en un día; diseño sin
  conocer antes los pasos reales; Codex probó solo con datos ficticios y una falla de la ventana la
  encontró Diego; Diego abrió una versión vieja.
- **Correcciones adoptadas:** un solo encargo por etapa y un solo instructivo final; escribir y
  validar el paso real antes de programarlo; Codex debe abrir la ventana real y recorrer el flujo
  antes de informar; cada instructivo dice qué abrir y cómo reconocer la versión correcta; checklist
  maestro para no perder la línea del encargo.

## 4. Pendiente por frente
- **A:** matriz final de capacidades (conservar, coordinar, integrar, sustituir); confirmar el esquema
  real de la interfaz JSON de VIGÍA.
- **B:** que Diego valide los mapas de contratos e informes; mapear liquidación y cierre; línea base
  de errores y reprocesos; señalar qué no conviene automatizar (revisión jurídica, firmas).
- **C (casi sin empezar):** base documental con OCR y detección de firmas faltantes (§4.3);
  contratación de ESE y minutas Word (§4.4); correspondencia cruzada entre fuentes (§4.5);
  contextos y seguridad (§4.6); portabilidad y restauración (§4.8). Aplazados: tablet (§4.7) y
  buscador SECOP II (§4.9).
- **D:** diagnóstico breve para Diego, alternativas comparadas, revisión independiente y aprobación.

## 5. Reparto en hilos propuesto
Coordinación (checklist, frentes A y D) · Terminar herramienta de egresos (abierto) · 1) Validar
procesos de contratos, informes y liquidación · 2) Revisión de documentos y firmas · 3) Minutas y
contratación de ESE · 4) Prototipo 2026: fiabilidad de datos y plantilla del año siguiente ·
después, portabilidad. Todos devuelven resultados al checklist.

## 6. Decisiones abiertas
- Retirar el módulo "secuenciador de comandos" (Diego dice que puede desconfigurar el PC); propuesta sin ejecutar.
- Si el Prototipo 2026 sigue como registro maestro o pasa a ser auxiliar (pendiente de diagnóstico).
- Plantilla del Prototipo replicable por entidad para el año siguiente (fin de año).
- Cuándo cerrar la etapa 1, aunque el piloto ya avanzó.

## 7. Preguntas concretas para ti
1. ¿Ves riesgos en haber adelantado el piloto antes de cerrar el diagnóstico? ¿Cómo evitar que el
   proyecto se vuelva una cadena de mejoras sueltas?
2. ¿El orden de hilos (procesos, firmas, minutas, Prototipo) es el correcto según impacto y riesgo
   para un abogado que trabaja solo? ¿Cambiarías algo?
3. Para la base documental con OCR y detección de firmas faltantes, en Windows, local y sin
   servidor: ¿qué 2 o 3 opciones evaluarías primero y por qué? Indica licencia y si lo verificaste.
4. Para minutas Word con formatos propios llenadas desde Excel: ¿combinación de correspondencia,
   controles de contenido o una plantilla con python (docxtpl)? Ventajas y límites reales.
5. ¿Qué le falta al checklist del encargo que tú esperarías ver a esta altura?
6. ¿Qué de tu catálogo original sigue pareciéndote imprescindible y por qué, considerando la crítica
   de la sección 2?

Responde en español sencillo, separa hechos verificados de opiniones y marca lo que no pudiste verificar.
