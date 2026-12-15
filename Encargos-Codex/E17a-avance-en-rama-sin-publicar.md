# Encargo E17a para Codex · avanzar E17 en una rama aparte, sin publicar (se puede cortar)

Autor: Claude · 2026-12-15 · Pedido por Diego: usar los pocos tokens de Codex en algo que pueda quedar a medias sin
romper nada. NOMBRES 2.4.1 publicado y el Centro no se tocan. Si se acaban los tokens, no pasa nada: el avance queda
guardado en una rama y en un archivo de progreso, y se retoma con E17 completo.

## Instrucciones para Diego
1. Cierra NOMBRES (el Centro puede quedar abierto: no se toca).
2. En Codex pega el bloque que empieza con «ENCARGO E17a» y envíalo.
3. Si se acaban los tokens, no hagas nada más. Cuando vuelvan, escríbeme y te digo cómo seguir.

```text
ENCARGO E17a · AVANZAR E17 EN RAMA APARTE, SIN PUBLICAR, CON PROGRESO GUARDADO

Contexto: lee el encargo E17 completo en el repositorio de memoria (Encargos-Codex/E17-orden-sia-y-comprimir-subcarpetas.md)
o en Documents\Codex\MIMI-OS\entrada_claude si Diego lo dejó allí; si no lo encuentras, trabaja con este resumen:
(a) PARA SIA ordenada por carpeta de cuenta 1, 2… 11, FINAL y dentro por contrato, cuenta numérica; (b) un solo vínculo de
ENLACES por (carpeta, contrato), hoja PARA SIA con una fila por documento y columna N.º ENLACE; (c) resumen de enlaces por
carpeta en la vista previa y hoja RESUMEN SIA; (d) COMPRIMIR con casilla «Incluir subcarpetas» marcada por defecto.
Archivos: apps\nombres\src\excel_archivo.py, panel_archivar.py, compresion_pdf.py, panel_comprimir.py.

Reglas de este encargo (para poder cortarlo en cualquier momento sin dejar nada roto):
- Trabaja SOLO en la rama nueva «e17-orden-sia» de MIMI-OS, creada desde main. No toques main, no compiles, no publiques,
  no cambies el Centro ni el exe, no toques datos de Diego.
- Haz los puntos en este orden, uno a la vez: (a) orden PARA SIA, (b) un vínculo por contrato, (c) resumen, (d) comprimir
  subcarpetas. Cada punto con su prueba nueva.
- Al terminar CADA punto: corre las pruebas de apps\nombres, haz commit en la rama («E17a: punto x») y actualiza
  C:\Users\ASUS\Documents\Codex\ecosistema-informes\E17\PROGRESO_E17.md con: punto terminado, pruebas (número y
  resultado), commit, y qué sigue. Así, si se corta, se sabe hasta dónde llegó.
- Si un punto queda a medias al acabarse los tokens, no hagas commit de ese punto (quedan cambios sin confirmar en la
  rama, que no afectan nada publicado).

Al final del chat (si llegas), en 3 líneas: puntos terminados, pruebas, último commit de la rama.
```
