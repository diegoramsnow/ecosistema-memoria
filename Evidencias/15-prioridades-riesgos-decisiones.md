# Evidencia 15 · Necesidades priorizadas, riesgos y decisiones pendientes

Fecha: 2026-12-13 · Claude · Base: Evidencias/10 (línea base), 11 (Prototipo), 12 (G2), 13 (matriz), 14 (seguridad).
Es el insumo directo del informe de diagnóstico (D1). Todo lo de aquí es [PROPUESTA] hasta que Diego lo apruebe.

## 1. Necesidades priorizadas
Criterio: horas que ahorra al mes × qué tan seguro es (determinista, sin IA) × urgencia.
| # | Necesidad | Proceso | Ahorro estimado | Urgencia | Hilo (D-11) |
|---|---|---|---|---|---|
| 1 | **Corregir el año de egresos y preparar el libro 2027** | C, todos | Evita errores en todo 2027 | **Alta: antes del 1 de enero** | 3 (encargo a Codex) |
| 2 | Armar y cotejar el Excel de contratos nuevos (SECOP vs base de Neyla) | A | 1-3 h/mes [I] | Media | 5 cruces de datos |
| 3 | Llevar el método NOMBRES a contratos e informes (P5) | A, B | Menos cambios de programa [I] | Media | después de 1 |
| 4 | Respaldo de MIMI-OS al día y rutina de respaldo | Todos | Protege lo hecho | Media, barato | E09 |
| 5 | Revisión de firmas y documentos (señalar espacios vacíos) | A | [?] | Baja-media | 4 |
| 6 | Minutas (MINUTARIO frente a G2) | A | [?] Diego lo pidió para más adelante | Baja | 6 |
| 7 | Comprimir PDF bajo 4.000 KB | A | Pequeño | Baja | junto con 3 |
| 8 | Lectura de actas de liquidación a fin de año | D | ≈ 5 h en diciembre [I: 100 actas × 3 min] | Estacional | 4 o 5 |
| 9 | Búsqueda documental (Windows Search → Recoll) | Todos | [?] | Baja | 4 |
No se automatiza: carga en SIA, marcado en SECOP, decisión sobre firmas y discrepancias (B6).

## 2. Riesgos
| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Egresos de contratos 2026 quedan con año equivocado desde enero | Alta (seguro si no se corrige) | Alto | Necesidad 1, antes de enero |
| Pérdida del disco: NOMBRES 2.3.x no está en ningún respaldo fuera del PC | Baja | Alto | E09 paso de respaldo |
| Abrir una versión vieja de un programa (ya pasó con NOMBRES) | Media | Medio | Registro de versiones (A7, E09) |
| PORTERO borrado por error al limpiar carpetas de Codex | Baja | Medio | Reubicar en fase 2 |
| Sobrecarga de desarrollos a la vez | Media | Medio | Puerta de cierre: un piloto a la vez |
| Subir por error datos de terceros a IA o GitHub | Baja | Alto | Regla 3; índice de búsqueda nunca al repo |
| Dependencia de una persona (Diego) para saber cómo funciona todo | Alta | Medio | Instructivos en el repo y este diagnóstico |

## 3. Decisiones pendientes de Diego (se le presentarán juntas en D1, no sueltas)
1. Autorizar el encargo de la plantilla 2027 y la corrección del año (necesidad 1). **Con fecha: diciembre.**
2. Orden de las necesidades 2 a 9.
3. Retirar SECUENCIADOR del Centro (P-04).
4. Reubicar PORTERO y, opcionalmente, repo privado para el código de MIMI-OS.
5. Confirmar uso de MINUTARIO, GENERADOR y RUTAS (cierra A2).
6. Confirmar significados [I] del diccionario del Prototipo (cierra A8).
