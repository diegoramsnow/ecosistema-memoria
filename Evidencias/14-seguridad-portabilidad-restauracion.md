# Evidencia 14 · Seguridad de datos, portabilidad y restauración (C4, C6)

Fecha: 2026-12-13 · Claude · Fuentes: Evidencias/02, 11, Estado.md (respaldo 2026-12-08), lectura de solo lectura del
PC hoy (`git log/remote/status` de MIMI-OS, CAUCE, PORTERO, MIMI Context System). [V] verificado · [D] Diego · [I] inferido.

## 1. Qué datos hay y qué tan sensibles son
| Dato | Dónde | Sensibilidad | Regla |
|---|---|---|---|
| Expedientes de contratos (PDF: CDP, RP, contratos, actas, egresos) | `Documentos\Contratos 2026` y `PORTERO_DOCUMENTOS\...\Contratos 2026` | Pública en su mayoría (SECOP), pero con cédulas, cuentas bancarias y firmas | No salen del PC ni van a IA ni a GitHub |
| Prototipo 2026 (.xlsm) | `PORTERO_DOCUMENTOS\...\Prototipo clinica` | Datos públicos según Diego (D-08) | Repo solo guarda estructura. Siempre sobre copia |
| Bases locales: `portero.db`, MINUTARIO (`%LOCALAPPDATA%`), VIGÍA (`%LOCALAPPDATA%\VigiaAvisos`) | PC | Media (nombres de archivos de clientes) | No se suben. Futuro índice de búsqueda (C1) = igual de sensible |
| Código de los programas | `Documentos\Codex` | Baja | Puede ir a un repo privado si Diego lo aprueba |
| Esta memoria | GitHub privado | Baja (solo estructura) | Regla 3 del README |

Normas que aplican (para el diagnóstico, sin implementar nada): Ley 1581 de 2012 (datos personales: cédulas,
cuentas) y Ley 594 de 2000 (archivo). Ambas citadas también por ChatGPT en G2 (Evidencias/12). Conclusión: el
modelo actual, todo local y sin servidor, es el adecuado. Lo único que sale del PC son copias de respaldo a la
cuenta de Google Drive de Diego.

## 2. Estado real de los respaldos hoy [V 2026-12-13]
| Programa | Historial local (Git) | Copia fuera del PC | Riesgo |
|---|---|---|---|
| MIMI-OS (8 módulos) | Sí, `main` 67fb7af, etiquetas nombres-v2.3.0 a 2.3.2. Los "cambios" que muestra son solo finales de línea; lo sin versionar son respaldos y capturas a propósito | ZIP del 2026-12-08 en Drive. **No incluye NOMBRES 2.3.x** | Medio: si falla el disco se pierden 5 días de trabajo de egresos |
| PORTERO | Sí, 73d046b (2026-12-08), sin cambios desde entonces | ZIP + copia de `portero.db` del 2026-12-08 en Drive | Bajo; sigue mal ubicado (dentro de carpeta de conversación) |
| CAUCE | Sí, f6fc063, 7 cambios sin guardar | ZIP del 2026-12-08 en Drive | Bajo-medio (otro proyecto) |
| MIMI Context System | **No tiene Git** | No | Bajo (es una herramienta de memoria) |
| Prototipo 2026 | No aplica | Versiones en Drive (H:) [V Ev. 02] | Bajo |
| Bases locales (MINUTARIO, VIGÍA) | No | [?] | [?] se confirma en E09 |
Ningún programa tiene repositorio remoto [V: `git remote -v` vacío en todos].

## 3. Portabilidad (llevarlo a otro PC)
- Rutas fijas a `C:\Users\ASUS\...` en PORTERO (configurable en `portero.yaml`) y en el Prototipo (hoja Parametros). [V Ev. 02]
- Los .exe publicados en `entrega\Centro Documental Pixel` funcionan sin instalar Python [I: PyInstaller].
- Falta saber: versión de Windows y Office, Python instalado, espacio en disco, qué hay en el inicio de Windows (A6, E09).
- Costo: todo es gratuito o ya pagado (Office). No se propone comprar nada.

## 4. Plan de restauración en un PC limpio (borrador, se prueba en el hilo 7)
1. Instalar Office y, si hace falta desarrollar, Python 3.12.
2. Copiar desde Drive el ZIP más reciente de MIMI-OS a `Documentos\Codex\MIMI-OS`; abrir `entrega\Centro Documental Pixel\Centro Documental Pixel.exe`.
3. Copiar PORTERO y `portero.db`; ajustar rutas en `portero.yaml`.
4. Copiar `Documentos\Contratos 2026` y `PORTERO_DOCUMENTOS` (los datos, que ya deberían estar en Drive o disco externo; **confirmar en E09**).
5. Abrir el Prototipo y ajustar la hoja Parametros a las rutas nuevas.
6. Instalar VIGÍA Avisos y restaurar su base o su exportación JSON.
7. Probar una tanda ficticia de egresos con NOMBRES antes de usarlo en real.

## 5. Recomendaciones (propuestas, requieren aprobación de Diego; no son de etapa 1)
1. **Respaldo nuevo de MIMI-OS** con NOMBRES 2.3.2 (un ZIP más en Drive). Pequeño, rápido, alto valor. [PROPUESTA]
2. Rutina simple: un ZIP a Drive después de cada versión publicada, que Codex haga al cerrar cada encargo. [PROPUESTA]
3. Repo privado en GitHub para el código de MIMI-OS (sin datos ni respaldos). Opcional; decide Diego. [PROPUESTA]
4. Reubicar PORTERO a `Documentos\Codex\PORTERO`, con su base. Fase 2. [PROPUESTA]
