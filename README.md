# Ecosistema digital de Diego · LEEME

Versión 0.2 · 2026-12-08 · Repositorio privado `diegoramsnow/ecosistema-memoria` (Decisiones D-06)

## Para qué existe
Memoria común del proyecto. Cualquier persona o agente (Claude, Codex, ChatGPT) que retome el trabajo
lee primero este archivo, luego `Checklist.md` (mapa de todo el encargo, empezar aquí) · `Estado.md`, y solo después las evidencias que necesite.

## Objetivo del proyecto
Reducir el tiempo y los errores del trabajo diario de Diego: menos ventanas, menos copiar y pegar,
reutilizar datos y aprovechar los programas que ya existen. No construir un programa grande por gusto.
La tecnología se adapta a sus rutinas.

## Fase actual
Etapa 1: investigación, inventario y diagnóstico. **No autoriza instalar, migrar, modificar ni
ejecutar programas o datos de Diego.** Ver `Estado.md`.

## Roles
- **Diego:** propietario. Explica rutinas y reglas de negocio. Aprueba accesos, decisiones de impacto,
  cambios de fase y gastos.
- **Claude:** arquitecto y director técnico. Investiga, diseña, redacta encargos, valida evidencia.
  No actúa en el PC de Diego.
- **Codex:** ejecutor técnico en el PC de Diego. Inventarios, inspección, (más adelante) implementación.
- **ChatGPT:** investigación y revisión independiente cuando aporte.

## Reglas permanentes
1. Un solo registro autorizado por dato o decisión; lo demás son referencias.
2. Etiquetar cada afirmación: [VERIFICADO], [DICHO POR DIEGO], [HIPÓTESIS], [PROPUESTA],
   [DECIDIDO], [PENDIENTE DE VERIFICAR], [DESCONOCIDO]. Citar archivo/línea/celda o URL y fecha.
3. Ningún dato de clientes, documento privado ni secreto entra a esta memoria, a GitHub ni a un
   servicio de IA sin autorización expresa de Diego. Nombres de archivos de clientes también cuentan.
4. Nada se da por hecho sin evidencia. Si dos fuentes discrepan, se registra la contradicción.
5. Al terminar una tarea: actualizar `Estado.md` y, si hubo decisión, `Decisiones.md`.
6. Para Diego: español sencillo, sin jerga. Para Codex y documentos técnicos: precisión total.

## Ubicaciones autorizadas
| Qué | Dónde | Estado |
|---|---|---|
| Esta memoria | Este repositorio privado de GitHub | Vigente |
| Programas (lectura) | `C:\Users\ASUS\Documents\Codex` | Autorizada |
| Clon local para Codex | Pendiente: `Documentos\Codex\ecosistema-memoria` | Pendiente |
| Prototipo 2026 (lectura, siempre sobre copia) | `…\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica` | Autorizada |

## Índice
- `Estado.md`: fase, tareas activas, siguiente acción, bloqueos, preguntas.
- `Decisiones.md`: decisiones aprobadas, propuestas y descartadas.
- `Evidencias/00-antecedentes.md`: qué se consultó de verdad y qué no.
- `Evidencias/01-revision-catalogo.md`: revisión crítica del catálogo de ChatGPT.
- `Evidencias/02-inventario-programas.md`: los 13 programas, riesgos y solapamientos.
- `Evidencias/03-prototipo-2026.md`: estructura y macros del Prototipo.
- `Evidencias/11-prototipo-diccionario-y-2027.md`: diccionario de datos, calidad y plan 2027.
- `Encargos-Codex/`: encargos para Codex (E01 quedó sin usar).
- Relación con MIMI Context System: MIMI-OS tiene su propia memoria en `docs/context`; esta no la reemplaza, la enlaza.
- Antecedente: proyecto VIGÍA Avisos en `../vigia-avisos/`.

## Resumen de reanudación (para un hilo nuevo)
Etapa 1 en curso. Leer Estado.md. Claude puede leer en el PC (D-07); cualquier cambio lo hace
Codex con encargo escrito. Inventario y auditoría del Prototipo hechos; sigue la entrevista de un flujo real.
