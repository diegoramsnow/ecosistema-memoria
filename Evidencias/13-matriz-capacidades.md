# Evidencia 13 · Matriz de capacidades y clasificación de los 13 programas (A2)

Fecha: 2026-12-13 · Claude · Fuentes: Evidencias/02 (inventario), 03 y 11 (Prototipo), 07 y 10 (procesos),
lectura de solo lectura del PC de Diego hoy (manifiestos `app_manifest.json`, `catalogo_apps.json`, `git log/remote/status`).
Etiquetas: [V] verificado hoy · [D] dicho por Diego · [I] inferido · [?] desconocido.
Procesos (Evidencias/10): **A** crear y rendir contratos · **B** informes · **C** egresos · **D** liquidación y cierre.
Clasificación: **Conservar** (sirve, seguir igual) · **Coordinar** (sirve, pero se cruza con otro) · **Integrar** (unir con otro) ·
**Evaluar** (falta saber si se usa) · **Retirar** (sacar del Centro sin borrar) · **Archivar** (guardar aparte, sin borrar).
Nada se borra; toda acción es propuesta hasta que Diego la apruebe (fase 2 o 3).

## Tabla final
| ID | Programa | Versión hoy | Qué hace | Proceso | Uso real | Se cruza con | Clasificación | Riesgo / nota |
|---|---|---|---|---|---|---|---|---|
| P01 | Centro Documental Pixel | 1.5.0 [V] | Lanzador de los módulos | Todos | Diario [D] | — | Conservar | Es la puerta de entrada: debe abrir siempre la versión vigente (lección E03) |
| P02 | GENERADOR | 2.0.0 [V] | Crea carpetas desde Excel | A | **No se usa** [D, D-16] | Macros de carpetas del Prototipo | Conservar sin uso (reserva) | Tres formas de crear carpetas (Prototipo, GENERADOR, PORTERO): definir una por proceso |
| P03 | RUTAS | 3.0.0 [V] | Copia o mueve lotes desde Excel y deshace | A, B | **Sí**: contratos nuevos e informes a sus carpetas [D, D-16] | NOMBRES (ORGANIZAR Y ARCHIVAR) | Conservar; coordinar con NOMBRES en P5 | Candidato a absorberse en NOMBRES cuando P5 llegue a contratos e informes |
| P04 | NOMBRES | **2.3.2** [V] | Renombra, plan GIDI, parte PDF, empareja egresos, organiza y archiva | C (A y B por venir) | Cada tanda de egresos [D] | RUTAS, ENLACES | Conservar (módulo central) | Piloto cerrado: de ≈1 h a ≈30 min por tanda [D] |
| P05 | ENLACES | 1.2.1 [V] | Abre enlaces por tandas | A, B, C | Frecuente [D] | Macros PI_AbrirSECOP/SIAO del Prototipo | Coordinar | Dos formas de abrir enlaces; Diego usa ambas. No tocar mientras funcione |
| P06 | MINUTARIO | 1.0.0 [V] | Expedientes y Word desde plantillas (python-docx, SQLite) | A | [?] pregunta abierta 4 | Prototipo (datos), G2 | Conservar; evaluar a fondo en hilo 6 (actividad 20-nov, Ev/17) | Ya hace parte de lo que pide §4.4. Revisarlo antes de cualquier diseño de minutas (hilo 6) |
| P07 | PEGADOR | 0.2.1 [V] | Pega una columna en orden con atajo | A, B, D (carga en SIA) | Frecuente en SIA [D, Ev. 10] | — | Conservar | No funciona en el formulario VBA del Prototipo [V Ev. 02] |
| P08 | SECUENCIADOR | 0.1.2 [V] | Graba y repite teclas y clics | — | No [D: "puede desconfigurar el PC"] | PEGADOR | Retirar (P-04) | Sigue en el Centro [V catálogo]. Sacarlo sin borrar, cuando Diego apruebe |
| P09 | PORTERO | 1.1.0 [V] | Clasifica lo que llega a Descargas; buscar | Entrada de documentos | [I] db con uso hasta oct. | Carpetas del Prototipo; C1 búsqueda | Conservar y reubicar | Vive dentro de una carpeta de conversación de Codex; ya tiene Git local (73d046b) [V] |
| P10 | CAUCE | [?] último commit 2026-12-07 [V] | Flujogramas de procesos jurídicos | Fuera de los procesos A-D | Activo con Claude, otro proyecto [V] | — | Conservar (fuera de alcance) | Git local con etiquetas de respaldo [V] |
| P11 | MIMI Context System | Fase 1 | Memoria por proyecto para Codex | Soporte | Usado dentro de MIMI-OS (`docs/context`) [V] | Este repo de memoria | Integrar (enlazar) | Sin Git propio [V]. Dos memorias: enlazar, no duplicar |
| P12 | Prototipo 2026 | .xlsm + VBA | Registro de contratos, egresos, informes | A, B, C, D | Diario [D] | Todos | Conservar; plantilla 2027 | Año de egresos mal en enero (Ev. 11 §2.1); 2 egresos ya en 2028 |
| P13 | VIGÍA Avisos | v1 | Recordatorios de Windows | Soporte (plazos) | Terminado [D] | — | Conservar | Código final y esquema JSON sin confirmar (A5) |
| — | Fuentes antiguas, tareas puntuales | — | Versiones previas y encargos sueltos | — | No | MIMI-OS | Archivar | Solo con aprobación; hoy no estorban |

## Redundancias que importan (en orden)
1. **Organizar archivos**: NOMBRES, RUTAS, GENERADOR, macros del Prototipo y PORTERO hacen partes de lo mismo.
   Propuesta: que NOMBRES sea el módulo único para nombres y archivo por proceso (ya lo es en egresos), y que
   RUTAS y GENERADOR queden como herramientas sueltas para casos no previstos. Decisión en fase 2.
2. **Abrir enlaces**: ENLACES y macros del Prototipo. Funciona; no se toca (B6).
3. **Generar Word**: MINUTARIO frente a las opciones de G2 (Evidencias/12). Primero ver qué hace MINUTARIO con
   minutas reales.
4. **Memoria**: MIMI Context System y este repo. Enlazar.

## Lo que falta para dar A2 por validado
Que Diego confirme dos datos de uso: si usa MINUTARIO hoy y si usa GENERADOR y RUTAS fuera de egresos.
Se le preguntará junto con la revisión del diagnóstico (D1), no antes.
