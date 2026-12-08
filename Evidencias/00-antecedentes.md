# Antecedentes consultados · 2026-12-08 (Claude)

## Consultado de verdad
| Fuente | Qué se obtuvo | Etiqueta |
|---|---|---|
| `01_Prompt_maestro.md` v0.4 (adjunto, 2026-12-07) | Encargo completo, leído entero | VERIFICADO |
| `02_Catalogo_de_referencia.md` v0.4 (adjunto) | Catálogo completo, leído entero | VERIFICADO |
| Hilo "Construir VIGÍA Avisos para Windows" (2026-12-05 a 12-06) | Requisitos, decisiones, roles, avance con Codex | VERIFICADO |
| Memoria del proyecto (`MEMORY.md`, `vigia-avisos.md`) | Preferencias y decisiones previas | Notas de trabajo, no prueba |
| `vigia-avisos/` en archivos del proyecto | Docs 05 y 06, PARA-DIEGO, USO, snow-instrucciones, maqueta, zips entrega 1 y 2 | VERIFICADO |
| `vigia-avisos-entrega2.zip` | Repo de la entrega de Claude (núcleo + esqueleto). NO es la versión final hecha por Codex | VERIFICADO |
| `VigiaAvisos.exe`, `VigiaAvisos 2.exe`, `VigiaAvisos 3.exe` (raíz del proyecto) | SHA-256: el 1 y el 2 son idénticos (a2135730…); el 3 es distinto (7df2f3ea…, subido 2026-12-06 18:07 UTC) | VERIFICADO |

## Datos firmes sobre VIGÍA Avisos v1
- .NET 10 + Avalonia; SQLite local en `%LOCALAPPDATA%\VigiaAvisos`; exe portable single-file. [VERIFICADO en docs del repo]
- Interfaz de importación: JSON `"formato": "vigia-avisos/1"`, carpeta Entrada, idempotente por `id`. [VERIFICADO en `snow-instrucciones.md` y `docs/04-formato-importacion.md`]
- Comunicación local permitida: solo NamedPipe del usuario actual; sin red. [VERIFICADO en Prompt 9]
- Dada por terminada 2026-12-08; pendientes de Diego: oír el sonido y arranque tras reinicio. [Memoria del proyecto]

## No consultado (no hay acceso o no existe aquí)
- El PC de Diego y sus otros programas (renombradores, copiadores, organizadores, Prototipo 2026). [DESCONOCIDO]
- Código final de VIGÍA Avisos tras los Prompts 3 a 9 de Codex: vive en el PC de Diego. [DESCONOCIDO]
- Programas mencionados solo por nombre en el hilo de VIGÍA Avisos: **VIGÍA** (app anterior, distinta de VIGÍA Avisos), **PORTERO**, **catálogo de MIMI-OS**, **Centro Documental Pixel**. [DICHO POR DIEGO, sin detalle]
- Repositorios de GitHub: esta sesión no ve ninguno (lista vacía 2026-12-08). [VERIFICADO: sin acceso]
- Hilos de ChatGPT donde se preparó el encargo. [DESCONOCIDO]
