# 09 · Respuesta de ChatGPT a G0 (informe) y G1 (documental y firmas), y contraste de Claude

Fuente: ChatGPT, chat "Ayudante de Claude", traída por Diego el 2026-12-09 01:25 UTC. Texto completo
guardado por Diego en su chat; aquí va el resumen y la postura de Claude. Etiquetas: [CHATGPT] dicho por
ChatGPT, [CLAUDE] valoración, [POR VERIFICAR] dato que Claude no comprobó.

## 1. Piloto adelantado
[CHATGPT] No fue un error, pero debe ser excepción controlada. Coincidir con nombres históricos no prueba
que el flujo real funcione. Propone una **puerta de cierre de pilotos** en 6 pasos: procedimiento real
comprendido · desarrollo terminado con versión identificable · prueba técnica con casos normales y
excepcionales · prueba de Diego en tanda real · medición de tiempo y errores · cierre documentado y
vuelta al diagnóstico. No abrir otro desarrollo hasta cerrar egresos.
[CLAUDE] De acuerdo, se adopta (ver Checklist). Coincide con el autoanálisis de Evidencias/07.

## 2. Orden de hilos
[CHATGPT] 1 cerrar egresos · 2 validar procesos (incluida liquidación) · 3 Prototipo 2026 y plantilla 2027 ·
4 documental, OCR y firmas · 5 correspondencia cruzada · 6 minutas · 7 portabilidad · después tablet y SECOP.
Razón: el Prototipo es la fuente de datos de minutas y cruces, y se acerca el cambio de vigencia.
Investigación de firmas puede avanzar en paralelo.
[CLAUDE] De acuerdo; mejor que mi orden (yo ponía minutas antes del Prototipo). Se propone a Diego.

## 3. Documental, OCR y firmas (G1)
[CHATGPT] No hace falta un gestor documental: una capa de búsqueda y revisión sobre las carpetas actuales.
Evaluar en este orden: A) Windows Search (ya instalado) · B) Recoll + Tesseract (GPL-2.0+, instalador de
Windows con contribución sugerida) · C) módulo propio: SQLite FTS5 + Tesseract (Apache-2.0) + pypdfium2
(Apache/BSD) + OpenCV (Apache-2.0). Everything como complemento por nombre. pyHanko (MIT) solo para firmas
digitales. Documentos faltantes: comparador de requisitos configurable por entidad, modalidad y etapa, que
diga "no localizado", nunca "no existe". Firmas: distinguir espacio vacío, marca visual, campo digital vacío
y firma digital verificable; empezar por zonas conocidas de cada formato; prueba con 100-200 documentos
clasificados a mano; el peor error es dar por firmada una zona vacía.
[CLAUDE] Enfoque correcto y coherente con §4.3 y §4.8. [POR VERIFICAR] las versiones y fechas que cita
(p. ej. Recoll 1.46.x, Tesseract 5.5.5, SQLite 3.55.0, OpenCV 5.1.0) y la licencia exacta de Everything
(gratuito; ChatGPT la describe como "equivalente a MIT"). Añadido de Claude: el comparador de requisitos
puede reutilizar las reglas ya programadas en el piloto (tipos de documento y nombres canónicos), lo que
lo vuelve barato. MIMI-OS ya tiene pypdf (E04) para dividir PDF; evaluar si basta antes de sumar pypdfium2.

## 4. Minutas
[CHATGPT] No una sola tecnología: probar 3 minutas (simple → combinación de correspondencia; institucional
con campos → controles de contenido; compleja con cláusulas y tablas → docxtpl, LGPL-2.1). Revisar antes el
MINUTARIO de MIMI-OS. Separar datos, reglas/modelos y documento generado; registrar qué plantilla y datos
generaron cada documento.
[CLAUDE] De acuerdo. MINUTARIO ya existe en MIMI-OS (Evidencias/02): se revisa primero.

## 5. Controles que faltan
[CHATGPT] Criterios de cierre de etapa 1 (11 puntos) · inventario de equipos · matriz de capacidades ·
mapa de fuentes por dato · diccionario de datos del Prototipo · casos excepcionales · criterios de
aceptación · dependencias y licencias · protocolo de protección de documentos · prueba de restauración ·
rutas portables · banco de ideas · registro de versiones instaladas · medición de tiempos y errores.
Riesgo nuevo: **el índice de búsqueda es una copia de información sensible** y necesita la misma protección
que los documentos; nunca en el repositorio de memoria.
[CLAUDE] Se incorporan al Checklist los que faltaban.

## 6. Catálogo
[CHATGPT] Conserva como capacidades: Tesseract, OpenCV, SQLite FTS5, docxtpl, python-docx, Git. Útiles no
prioritarias: PowerToys, Syncthing, Macro Deck, scrcpy, Restic/Kopia, WinGet, Docling, PaddleOCR. Retira de
la selección inicial: Paperless-ngx, Mayan, Nextcloud, n8n, Home Assistant, Homarr, Meilisearch, Docassemble.
[CLAUDE] Coincide con la crítica de Evidencias/01. Conservar Excel mientras no haya algo demostrablemente mejor.
