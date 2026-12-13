# Evidencia 18 · Revisión del informe de Codex E10 (año de egresos, libro 2027, respaldo temporal)

Fecha: 2026-12-13 · Revisó: Claude · Fuente: `Documentos\Codex\ecosistema-informes\E10\INFORME_E10.md` (39 KB) y 30 capturas.
Codex se detuvo una vez por límite de uso y luego retomó. **Resultado de la revisión: aceptado.**

## Comprobado por Claude en el PC [V]
- El SHA-256 del original `Prototipo 2026.xlsm` es hoy `65e49632…c94a`, igual al que informa Codex después del cambio
  (951.041 bytes, guardado el 13-12 a las 12:46 hora local). Hay respaldo previo con hash en
  `Codex\prototipo-2027\respaldo_original\`.
- `Codex\prototipo-2027\entrega\Prototipo 2027.xlsm` existe (375 KB).

## Lo que informa Codex y la valoración de Claude
| Parte | Resultado | Valoración |
|---|---|---|
| A · año de egresos en el 2026 original | Solo cambió `modEgresos` (comparación de código: los demás módulos son idénticos). Compila. Los 5 casos de fecha están bien. Ambos botones validan el nombre. Los nombres inválidos quedan en una columna RESULTADO nueva (desde Q, sin pisar L:P). Los 1.936 egresos siguen intactos. Los eventos de guardado se desactivaron solo durante el trabajo | Correcto y prudente. Excel acortó 526 rutas relativas de vínculos y Codex verificó que apuntan al mismo destino. Se vigila en el uso real |
| A5 · fechas futuras | Solo las filas 82 y 315 (EFINAL, 2028-02-01), sin corregir | Correcto. Las corrige Diego |
| B · libro 2027 | Vacío, con 12 columnas retiradas y macros ajustadas. RUTA_RAIZ = `Documentos\Contratos 2027`. Aviso de RP repetido en carga y formulario (no bloquea). Prueba completa con botones reales | Correcto. El aviso de RP quedó solo en 2027 (en 2026 no se tocó nada más que modEgresos), como permitía el encargo |
| C · respaldo temporal | 7.592 de 7.593 archivos, verificado en dos días. Solo falta `desktop.ini` (132 bytes) | **Aceptable**: Google Drive no sincroniza `desktop.ini` a propósito (es un archivo de Windows para el ícono de la carpeta). La copia de los expedientes está completa |

## Pendiente
1. Diego corrige a mano las fechas de las filas 82 y 315 de Egresos, mirando el PDF (probablemente 26 de enero de 2026,
   con día y mes invertidos en el nombre) [HIPÓTESIS].
2. Primera tanda real de egresos con el libro corregido: comprobar las fechas y la columna RESULTADO.
3. En enero, poner el libro 2027 en su carpeta definitiva (va en E12).
4. El archivo `~$Prototipo 2026.xlsm` del 2 de enero de 2026 es un bloqueo viejo de Excel. No molesta y no se toca.
