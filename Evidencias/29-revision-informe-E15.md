# 29 · Revisión del informe E15 (NOMBRES 2.4.0) · P5

2026-12-14 · Claude, solo lectura en el PC (ecosistema-informes\E15\INFORME_E15.md, 43 capturas, código en MIMI-OS).
Codex se quedó sin cuota a mitad y retomó en el mismo chat (transcripción traída por Diego).

## Resultado frente al encargo
| Punto | Resultado | Verificado por Claude |
|---|---|---|
| 1 Respaldo | Fuente y exe 2.3.2 en Codex\_cuarentena\E15; base git 84b68bd | Informe |
| 2 Núcleo | Integrado conservando GIDI/egresos; 5 correcciones con pruebas (Parte10, año explícito distinto → REVISAR, CP-TC-001-2025 solo 2026, «Informe de actividades 04» en carpeta 5 → REVISAR, PARTE en egresos) | Diff del código: correcto; núcleo del repo sincronizado (111 pruebas) |
| 3 Listas PEGADOR | 6 listas; el lector real de PEGADOR 0.2.1 las acepta; patrones editables | Captura 03_dividir: 10 líneas correctas |
| 4 Comprimir | Ghostscript 10.08.1 x64 por usuario; 3 copias 3.989→1.862, 3.993→1.519, 3.993→2.889 KB; USAR 150 ppp | Página de firmas 327 después: legible |
| 5 Archivar | Vista previa, mover, deshacer, repetir; REVISAR/OMITIR quedan en origen; PARA SIA + ENLACES con Prototipo de prueba | Capturas 12 y 18: estados y motivos correctos |
| 6 Versión | NOMBRES 2.4.0 desde el Centro anclado, tarjeta 03; 3 copias del exe con igual SHA-256 | Captura |
| 7 .bat D: | Contratos 2027 agregado (si existe, sin /MIR); ejecución código 0; 2027 omitido porque la carpeta no existe aún | Informe |
| 8 Prueba real | En copias; Contratos 2026 (7.593) e Informes ultimos sin cambios por SHA-256; _prueba_E15 a la Papelera | Informe |
| 9 Commit | MIMI-OS main e686106, etiqueta nombres-v2.4.0; 301 pruebas | Informe |

## Observaciones
- Un instalador global de Ghostscript quedó colgado en segundo plano (Windows no dejó cerrarlo). No afecta: la copia por
  usuario funciona. Se va con un reinicio del PC; si aparece un aviso de permisos de Ghostscript, se puede cancelar.
- Ligera pixelación de bordes de firma al ampliar (Codex); legible. Firmas digitales: la recompresión puede invalidarlas
  (no se usan en estos escaneos, pero queda dicho en el manual: comprimir es opcional).
- Para cargar informes en SIA con los nombres finales, el renombrado se hace antes en la pestaña RENOMBRAR (regla
  Informes) y ARCHIVAR mueve después: queda así en el manual.
- Pendiente: prueba con la tanda real de Diego (puerta de cierre: punto 4 y 5) y orden de los CP al dividir.

Veredicto: E15 revisado OK.
