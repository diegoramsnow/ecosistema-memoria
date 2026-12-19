# 31 · Autoanálisis del proyecto (2026-12-19)

Pedido por Diego el 2026-12-19: revisar todo lo que llevamos, todos los hilos, qué falta, cómo vamos y qué sigue.
Fuentes: Checklist.md, Estado.md, memoria del proyecto y los 10 hilos. Autor: Claude.

## Hecho (con su resultado)
| Frente | Resultado | Medición |
|---|---|---|
| Etapa 1 (diagnóstico) | Cerrada 2026-12-13 (D-18), D1 v1.2 | 11/11 criterios |
| Egresos (NOMBRES 2.3.2) | Piloto cerrado 2026-12-13 | ≈1 h → ≈30 min |
| Contratos nuevos (CRUCE 1.0.0) | En el Centro (E13) | Falta medir en tanda real (antes 2-4 h) |
| Informes (NOMBRES 2.4.2) | Publicado (E15-E17) | 1.ª tanda real (19 informes): la mitad del tiempo |
| Liquidaciones (LIQUIDAR 1.2.0) | E14-E19b; puesta al día del Prototipo hecha 2026-12-18 | Falta tanda real (antes 30 min/10 actas) |
| Prototipo 2026 | Hojas Consulta, SIA_BASICO, ANTICIPADAS Y ADICIONES; libro 2027 listo (E10) | — |
| Respaldo | Expedientes en disco 1 TB con .bat de un clic (E11) | Verificado SHA-256 |
| VIGÍA Avisos v1 | Terminada | Falta oír sonido y arranque tras reinicio |

## Lo que falta, en orden
1. **E19c** (LIQUIDAR 1.2.1): centavos y cuadro ESTADO FINANCIERO en el visor (+ acceso .lnk interno). Entregado hoy.
2. **Primera tanda real de LIQUIDAR** con 1.2.1 y su tiempo.
3. **Mediciones pendientes**: CRUCE y NOMBRES en la próxima tanda de contratos nuevos.
4. **Arranque de 2027** (antes del primer contrato de enero): pasar a usar el libro 2027, comprobar NOMBRES/CRUCE/LIQUIDAR
   con números 2027, .bat de respaldo con Contratos 2027 (cuando se conecte D:), filas 82 y 315 de Egresos.
5. **E22** (Codex): fecha HASTA del informe final + expediente completo (Ev/30). Se entrega cuando Diego lo pida.
6. **E23**: firmas por trazo de tinta (después de E22 y de medir).
7. Más adelante (checklist): minutas y contratación ESE (hilo 6, C2), mapa de fuentes por dato (C3), prueba de
   restauración en PC limpio (hilo 7, C6), Reanudar.md (3.2), diccionario del Prototipo (A8), D2.

## Observaciones del autoanálisis
- El hilo «Ajustar LIQUIDAR con la carpeta FINAL» terminó con un error de acceso de la cuenta (2026-12-19 04:10);
  este hilo retoma sus pendientes.
- Error corregido: el 2026-12-18 se le dijo a Diego que el 270 tenía saldo 2.500.000. Es 0: el cuadro cumple
  ejecutado + valor de esta acta + saldo = total (15.000.000 + 2.500.000 + 0). Sin efecto: los 49 ya estaban liquidados.
- Hallazgo: el recorte del saldo faltaba en 17 de 53 actas, no solo en el 270 (renglón en blanco que el OCR no ve).
- Mejora candidata para después (no va en E19c): el visor leyó solo 14 de 49 fechas (sellos); Diego escribe el resto.
- Tres hilos (NOMBRES, firmas, Consulta) están hechos pero sin cerrar: esperan medición o respuesta de Diego.
