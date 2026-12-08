# 06 · Medición del piloto "Nombres y rutas sin IA"

Fecha: 2026-12-08 · Claude · solo lectura en el PC de Diego.
Código: `Piloto-nombres/` (Python puro, 75 pruebas en verde). Encargo: `Encargos-Codex/E02`.

## Contratos (01_Precontractual y 02_Contractual)
- 3.282 PDF ya archivados. Pasados por la regla, 2.838 quedan idénticos (86,5 %).
- Las diferencias son variantes viejas que la regla normaliza: "CDP 1" (69), "ACTA DE INICIO"
  en mayúsculas (24), "Designación" con tilde (20), "cdp" (11), "_compressed" (4),
  número pegado "425Acta" (4), nombres largos de CP-TC ("Adjudicacion y seleccion").
- Subcarpeta correcta (01 o 02): 3.228 de 3.252 (99,3 %).
- Decisión técnica: el nombre canónico usa "Designacion de supervisor" sin tilde (así están 504 de 524).
- Sin regla todavía para CP-TC "Cotizacion" y "Comite evaluador": salen REVISAR (no se inventan).
- Nueva protección: si dos archivos terminarían con el mismo nombre en la misma carpeta, ambos pasan a REVISAR.

## Egresos (GIDI BUS_02 contra archivos 03_Ejecucion ya nombrados)
- 1.270 egresos comparables (contrato + fecha con archivo existente).
- 1.238 idénticos (97,5 %); 19 marcados REVISAR (sin número de cuenta en el concepto, o abono sin número).
- 13 (1,0 %) distintos sin aviso. Revisados uno por uno: en 12 el concepto de GIDI dice una cosa
  ("CUENTA N°1", "CUENTA FINAL") y el archivo de Diego otra (E02, E04...). La regla hace lo que dice GIDI;
  la diferencia es una corrección manual de Diego. Diego confirmó (2026-12-08) que esos archivos son de antes
  de usar ChatGPT para esta regla, y que ChatGPT no le ha fallado extrayendo números: no son errores de la regla. 1 caso ambiguo: "CUENTA N°07 DE JUNIO" (falta "DEL PERIODO").
- 772 filas sin contrato en el concepto (pagos no contractuales o contrato solo por CDP): salen sin nombre.

## Lectura
La regla iguala o supera la precisión de ChatGPT en lo que se puede medir, y lo dudoso queda
marcado en vez de inventado. Meta del piloto (98 % idénticos en lotes nuevos) se medirá con el primer
lote real en NOMBRES.

## Solo egresos desde septiembre (época ChatGPT, dato de Diego)
- 331 comparables: 320 idénticos (96,7 %), 8 REVISAR, 3 distintos.
- Los 8 REVISAR: el concepto no trae número de cuenta ("DOC: 293-2026" sin más) o trae "PN°4".
  Mejora posible: proponer E(n+1) mirando el último egreso del expediente, y aceptar "PN°".
- Los 3 distintos: GIDI dice "CUENTA FINAL" y el archivo es E04/E05/E08. Pregunta abierta a Diego.
