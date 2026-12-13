# Evidencia 23 · Núcleo del CRUCE 0.2.0: prueba con las muestras de Diego

Fecha: 2026-12-13 · Claude. Datos usados (no se guardan en el repo): export de Datos Abiertos, base de Neyla y
hoja Contratos del Prototipo 2026 real (lectura de una copia).

## Prueba de exactitud
Se quitaron del Prototipo los contratos directos 470 a 499 y se le pidió al CRUCE que los propusiera, para comparar
campo por campo con lo que Diego cargó a mano.
- Propuso 30 contratos: los 29 que Diego tiene y 478-2026, que de verdad falta en el Prototipo.
- 15 campos × 29 contratos = 435 datos; **430 iguales (98,9 %)**.
- Las 5 diferencias: 474 fecha de firma (SECOP 02/10, Neyla y Prototipo 01/10; sale en REVISAR); 470 dirección
  «GERENTE» en Neyla (sale en REVISAR como dependencia fuera de la lista); 477 y 480 fecha de fin (el Prototipo
  guarda la terminación **actual**, con modificaciones; la carga lleva la inicial: no es error); 484 supervisor
  (Diego escribió solo el nombre; el CRUCE trae el completo).
- Ajustes hechos por la prueba: el valor del contrato se toma de Neyla (SECOP traía 6 M en 470 por adiciones;
  Diego tiene 4 M); nueva revisión «Dependencia fuera de la lista» contra la columna Direccion del Prototipo (D-16).

## Con el Prototipo completo
1 contrato para pegar (478-2026), 4 líneas en REVISAR (todas de 478: Neyla tiene N/A en valor, CDP y RP),
8 no encontrados (500-2026 solo en SECOP; CP-TC-007, 013, 024, 030, 034, 035 y 038 solo en Neyla, ausentes del
Prototipo), 13 filas de SECOP sin número reconocible (avisadas, no usadas). Hallazgo real para Diego: RP 26-00889
aparece en 492-2026 y en CP-TC-036-2026.

## Pruebas automáticas
27 pruebas con datos inventados (`Piloto-cruce/pruebas`), todas en verde.

## Siguiente
Encargo E13: Codex lo pone como tarjeta CRUCE en el Centro y lo prueba en la ventana real. Luego Diego lo usa en su
próxima tanda y se mide el tiempo (hoy 2-4 h por tanda).
