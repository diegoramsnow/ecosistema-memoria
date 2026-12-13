# CRUCE de contratos nuevos · núcleo 0.2.0

Cruza el export de Datos Abiertos de SECOP II (sin depurar), la base de Neyla (hoja `CONTRATOS <año>`) y el
Prototipo (solo lectura) y produce un Excel con 4 hojas: PARA PEGAR (columnas A:Y de `Carga_Contratos`),
REVISAR, NO ENCONTRADOS y RESUMEN. Sin IA, sin internet, no modifica ningún archivo de entrada.
Diseño: `Evidencias/22`. Medición: `Evidencias/23`.

## Uso
```
python -m cruce_contratos SECOP.xlsx NEYLA.xlsx PROTOTIPO.xlsm SALIDA.xlsx [--vigencia 2026] [--hoja "CONTRATOS 2026"]
```
Desde código: `from cruce_contratos import ejecutar` → `ejecutar(secop, neyla, prototipo, salida, vigencia)` devuelve
`Resultado` (`para_pegar`, `revisar`, `no_encontrados`, `avisos`, `resumen`).

## Reglas de origen de cada columna
- SECOP: ID Contrato (UID), fechas de firma/inicio/fin, tipo y documento del proveedor, proveedor, enlace externo
  (`URLProceso`). `Secop interno` se arma con el UID (enlace View, D-17).
- Neyla: objeto, valor del contrato (valor inicial), dirección o gestor, rubro, CDP, valor CDP, fecha CDP, RP,
  fecha RP, supervisor (responsable técnico; si falta, el de SECOP).
- Si SECOP repite la referencia, se usa la fila con firma y no cancelada.
- Un contrato cuyo UID ya está en el Prototipo no se vuelve a proponer aunque tenga otro número.

## Pruebas
`python -m pytest pruebas` (solo datos inventados; nunca poner datos reales en el repositorio).
Requiere `openpyxl`.
