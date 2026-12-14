# Evidencia 27 · Revisión del informe E14 (LIQUIDAR 1.0.0)

Fecha: 2026-12-14 · Claude. Fuente: `Codex\ecosistema-informes\E14\INFORME_E14.md` (31 capturas).

## Veredicto: OK con un ajuste (E14b)
- Tesseract 5.4.0 (UB Mannheim) con español; tarjeta LIQUIDAR en el Centro (8/8); 190 pruebas; MIMI-OS main fd4a1c1.
- 52 actas pendientes reales: lectura 148 s (1,7 s con caché); 4 LISTO, 48 CONFIRMAR; fecha leída en 15 de 52.
  Las pendientes son las más recientes, casi todas con sello: la fecha la escribe Diego en el visor.
- PEGADOR: copiar la columna G (fecha y valor alternados) → CARGAR → Ctrl+Alt+V en fecha y en valor.
- 390 huellas (388 actas + Prototipo + informe) iguales antes y después. El Prototipo cambió durante la pausa
  (22:04, antes de abrir la ventana): no lo tocó Codex; probablemente Diego trabajando.

## Hallazgo
Claude revisó los 5 saldos «0 propuestos» exportados: 132, 303, 436 dicen 0 (303 «-0-» verificado en imagen).
**437-2026: el acta dice valor ejecutado 6.300.000 y saldo pendiente 2.100.000** (contradictoria). Con la regla de
Diego daría 4.200.000, no 6.300.000. Se corrige el núcleo (0.1.1): un saldo no leído nunca queda LISTO y el visor lo
resalta (E14b). El Excel de prueba no debe usarse en SIA.

## Cierre
Etapa LIQUIDAR terminada tras E14b. Manual: `Instructivos/MANUAL_LIQUIDAR_actas.md`. Falta medir el tiempo en la
tanda real de diciembre.

## Autoanálisis de Claude (2026-12-14, pedido por Diego)
Bien: una etapa a la vez; medir con datos reales evitó errores (valor de Neyla en CRUCE, acta 437 en LIQUIDAR);
manual al cerrar cada etapa.
Fallas: (1) creé por error una carpeta vacía en el PC de Diego (Codex\_tmp_claude_no_usar), contra la regla de solo
leer; (2) medí el lector con actas viejas (fecha 73 %) y las pendientes reales, con sello, dieron 29 %: debí
muestrear las pendientes; (3) en E14 puse un paso opcional (descargar informe) como si fuera obligatorio;
(4) no exigí a Codex verificar en imagen los saldos que aceptó en la prueba; (5) mensajes a veces largos.
Correcciones: muestrear siempre lo que Diego va a procesar; marcar «opcional» lo que lo sea; en pruebas de Codex,
nada se da por bueno sin mirarlo en el documento; no escribir nada en el PC; mensajes más cortos.
