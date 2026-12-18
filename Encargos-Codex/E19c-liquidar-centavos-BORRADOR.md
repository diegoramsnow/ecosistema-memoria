# E19c · LIQUIDAR 1.2.1: valores con centavos (BORRADOR, no entregado)

Origen: Diego, 2026-12-18 20:28 UTC. En el visor, el saldo por ejecutar del CP-TC-015 tenía decimales y el campo no lo
aceptó; escribió 2007 redondeado. Sin efecto en los 49 ya liquidados (solo se escribe fecha y etapa).
Entregar solo cuando Diego lo pida.

## Causa (revisada por Claude en MIMI-OS d827b3a)
- `apps/liquidar/src/servicio.py` `pesos()`: regex solo enteros con puntos de miles → «Escribe pesos enteros».
- `liquidar/nucleo.py` `_a_entero()`: redondea los valores de SIA (float) y corta «,dd» en texto.
- `Propuesta.valor_total/saldo/ejecutado` son `int`; `formato_sia_valor()` = `str(int(v) * 100)` → siempre termina en 00.
- `miles()` en la ventana muestra enteros.

## Cambio pedido
1. Importes en centavos exactos (Decimal con 2 decimales, o entero de centavos) en núcleo, servicio, estado.json y Excel.
2. Visor: aceptar `1.234.567,89`, `1234567,89`, `1234567` (coma decimal; punto solo de miles). Mostrar con `,dd` cuando no sea ,00.
3. Informe SIA: leer el total con sus centavos (sin redondear).
4. PARA SIA: valor = centavos exactos (`1.234.567,89` → `123456789`). CONTROL con 2 decimales.
5. Compatibilidad: estado.json y caché viejos con enteros siguen valiendo.
6. Pruebas: CP-TC-015-2026 con saldo decimal (pedir el acta real), ida y vuelta del estado, exportación.
7. Probar en la ventana real con una copia; no escribir en el Prototipo real; 8 líneas de resumen.

## Punto 2 (Diego, 2026-12-18 20:30 UTC): el visor no muestra el cuadro en actas de terminación anticipada
- Caso: 270-2026 (`270-ActaLiq-Final.pdf`, 2 págs., escaneo). Formato «ACTA DE TERMINACIÓN Y LIQUIDACIÓN POR MUTUO ACUERDO» (GJC-FR-01 v05).
- El cuadro está en la pág. 2, título «ESTADO FINANCIERO», renglones: VALOR DEL CONTRATO 17.500.000 · VALOR EJECUTADO 15.000.000 ·
  VALOR DE LA PRESENTE ACTA DE TERMINACIÓN Y LIQUIDACIÓN 2.500.000 · SALDO PENDIENTE POR EJECUTAR (vacío) · SUMAS IGUALES.
- Cambio: reconocer este formato; recortar siempre el cuadro ESTADO FINANCIERO (de «ESTADO FINANCIERO» a «SUMAS IGUALES»);
  si el saldo viene vacío, proponer saldo = total − «VALOR EJECUTADO» y dejarlo en CONFIRMAR con nota «terminación anticipada».
- Prueba con el 270 y con un acta normal (sin cambio en las demás).
