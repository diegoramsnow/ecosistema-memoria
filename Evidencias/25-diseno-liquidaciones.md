# Evidencia 25 · Diseño v0.1 de LIQUIDAR (actas de liquidación → Excel para PEGADOR en SIA)

Fecha: 2026-12-14 · Claude · Estado: propuesta para Diego (elegida como siguiente desarrollo, tarjeta 2026-12-14 00:00 UTC).
Base: Ev/10 ronda 3 (proceso D confirmado), revisión en el PC (solo lectura).

## Hechos verificados
- Actas en las carpetas: `<contrato>\03_Ejecucion_y_Cuentas\nnn-ActaLiq-Final.pdf` (≈ 360, nombres con variantes).
  Son escaneos (HP Scan, 2 páginas), formato GJC-FR-01 v05. Página 2: «VALOR EJECUTADO», «SALDO PENDIENTE POR
  EJECUTAR» y al cierre «a los 10 de marzo del 2026». Terminaciones anticipadas: texto «SALDO POR EJECUTAR» > 0.
- Lectura automática (OCR Tesseract) de prueba en 6 actas: saldo legible en 4. Útil como ayuda, no como fuente única.
- Prototipo hoja Egresos: VALOR_EGRESO = 0 en las 1.936 filas → no sirve para calcular lo ejecutado.
- Informe SIA extendido (Egresos en proceso\Informes SIA): trae VALOR VIGENTE (inicial + adiciones − liberaciones).
- Prototipo: ≈ 50 terminados sin liquidar + ≈ 139 en ejecución que terminan a fin de año.

## Propuesta
1. Lista: contratos del Prototipo no LIQUIDADOS que ya tienen acta de liquidación en su carpeta.
2. Valor total = VALOR VIGENTE del informe SIA (si falta, VALOR ACTUAL del Prototipo).
3. Saldo por ejecutar = 0 salvo que el lector vea otro valor; ejecutado = total − saldo.
4. Fecha de liquidación = la del cierre del acta (lector); si no la lee, queda vacía para Diego.
5. Visor rápido: muestra el recorte del acta (balance y fecha) junto a los valores; Diego pulsa Enter si está bien
   o corrige. Los dudosos salen marcados.
6. Exporta el Excel en formato SIA (valores ×100, fechas aaaa-mm-dd) en el orden de PEGADOR.
No entra a SIA, no modifica el Prototipo ni las actas, sin IA. Requiere instalar Tesseract (gratis) en el PC.

## Por confirmar con Diego
a) Campos y orden exactos que pega en SIA. b) ¿El acta de su carpeta es la misma que descarga de SIA?
c) ¿La fecha de liquidación es la del cierre del acta («a los … días»)?
