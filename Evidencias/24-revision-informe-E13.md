# Evidencia 24 · Revisión del informe E13 (CRUCE 1.0.0 en el Centro)

Fecha: 2026-12-13 · Claude. Fuente: `Codex\ecosistema-informes\E13\INFORME_E13.md` (38 capturas), leído en el PC de Diego.

## Veredicto: OK
- Centro con 7 tarjetas; CRUCE 1.0.0 en «Contratación», abre desde el anclado de la barra.
- CRUZAR con las muestras: 1 nuevo (478-2026), 4 REVISAR, 8 no encontrados, igual a lo esperado (Ev/23).
- Rutas recordadas, aviso en español con año equivocado (2099) sin cerrarse, lee copias; SHA-256 de SECOP, Neyla y
  Prototipo 2026 iguales antes y después.
- Pegado de valores en Carga_Contratos A4:Y4 de una copia: 25/25 valores y fechas correctos.
- «Crear contratos» rechaza el 478 por valor 0 (Neyla tiene N/A, SECOP 0): **comportamiento correcto del Prototipo**,
  el dato real falta. Con contrato de control ficticio completo: alta correcta, 16/16 campos. Con 1 peso simulado en
  la copia del 478: alta correcta. La ventana avisa «Valor en cero» antes de pegar.
- Única corrección al núcleo: cierre explícito de los libros (WinError 32 al borrar la copia). Aceptada.
- 73 pruebas en verde (45 CRUCE + 28 Centro). MIMI-OS main 76c0451. Sin datos reales en git.

## Decisión de Claude
No se cambia la regla: un contrato sin valor no se debe crear. El manual explica qué hacer (poner el valor real en
la columna J de PARA PEGAR o dejar esa fila para otro día).

## Cierre
Etapa de construcción del CRUCE terminada. Manual: `Instructivos/MANUAL_CRUCE_contratos_nuevos.md`.
Pendiente de Diego: usarlo en su próxima tanda real y anotar el tiempo (antes 2-4 h).
