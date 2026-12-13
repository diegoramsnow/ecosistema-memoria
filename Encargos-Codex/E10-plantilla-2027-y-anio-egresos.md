# Encargo E10 para Codex · Año de egresos corregido, libro 2027 y respaldo temporal de expedientes

Autor: Claude · 2026-12-13 · **Aprobado por Diego** (D-14, 2026-12-13 01:30 UTC). Base: Evidencias/11, 16 y 17, D-12.
Plazo: libro 2026 corregido **antes del 1 de enero de 2027**; libro 2027 listo para la primera carga de enero.

## Instrucciones para Diego
1. **Cierra Excel** (el Prototipo no debe estar abierto mientras Codex trabaja).
2. Abre Codex, copia todo el bloque de abajo que empieza con «ENCARGO E10», pégalo y envíalo.
3. Cuando Codex termine, escríbele a Claude «E10 listo». Claude revisa el informe y te dice cómo probarlo.

```text
ENCARGO E10 · AÑO DE EGRESOS CORREGIDO, LIBRO 2027 Y RESPALDO TEMPORAL DE EXPEDIENTES

Contexto: el Prototipo 2026 es un .xlsm con VBA en
C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica\Prototipo 2026.xlsm
Diego lo usa a diario. Claude es el arquitecto y revisará tu informe. Diego cerró Excel antes de pegar esto.

REGLAS
1. Trabaja sobre COPIAS en C:\Users\ASUS\Documents\Codex\prototipo-2027\. El original solo se toca en el paso A6.
2. Antes de tocar el original: copia de respaldo con fecha y SHA-256 en prototipo-2027\respaldo_original\.
3. No borres ni muevas ningún archivo de Diego. No toques terminados.xlsm ni la carpeta Versiones.
4. No copies datos de contratos al informe: usa [DATO] para nombres, cédulas y números de contrato.
5. Prueba en Excel de verdad (abrir el libro, pulsar los botones). No basta con leer el código.
6. Si Excel muestra un cuadro inesperado, pulsa Cancelar o No y anótalo.

PARTE A · CORREGIR EL AÑO DE LOS EGRESOS (libro 2026 y plantilla 2027)
Problema: modEgresos (ParseNombreEgreso y ExtraerAnioDeId) toma el año del número de contrato (-2026). En enero un
pago de un contrato 2026 quedaría en enero de 2026. Si el nombre trae día y mes al revés, Excel corre la fecha sin
avisar (así quedaron 2 egresos EFINAL con fecha 2028-02-01).
A1. Localiza todas las líneas que arman la fecha del egreso. Anótalas en el informe.
A2. Regla nueva: del nombre del PDF se leen mes y día ("E05 12-02" = 2 de diciembre). Arma la fecha con DateSerial,
    nunca convirtiendo texto. Año = año de la fecha de proceso (Date). Si la fecha resultante queda más de 7 días
    en el futuro, usa el año anterior.
A3. Si el mes es mayor que 12 o el día no existe en ese mes: no registrar ese egreso, escribir en RESULTADO
    "Revisar fecha del nombre" y seguir con los demás.
A4. Prueba en la copia, con fecha de proceso simulada (parámetro o variable de prueba, que quede apagada al final):
    12-02 procesado 2026-12-13 -> 2026-12-02 · 12-30 procesado 2027-01-05 -> 2026-12-30 ·
    01-03 procesado 2027-01-05 -> 2027-01-03 · 26-01 -> no registra y avisa · 02-30 -> no registra y avisa.
    Luego procesa 3 egresos ficticios con el botón real de Proc_Egresos y verifica la hoja Egresos e IACT. Capturas.
A5. Lista en el informe los egresos con fecha posterior a hoy (incluye los 2 de 2028) con fila y archivo como [DATO].
    NO los corrijas: Diego decide la fecha correcta después.
A6. Pasar al ORIGINAL: con el respaldo de la regla 2 hecho, reemplaza en el original SOLO el módulo modEgresos
    (exportar e importar el .bas, o el método más seguro que conozcas). Abre el original, comprueba que compila
    (Depurar > Compilar) y que los botones de egresos responden, sin procesar nada real. Guarda y cierra.
    Anota SHA-256 antes y después.

PARTE B · LIBRO 2027 (plantilla)
B1. Copia del libro 2026 ya corregido, sin filas de datos (Contratos, Novedades, Informes, Informes_Periodos,
    Egresos, Proc_Egresos, IACT, Log), con macros, formularios, listas y parámetros intactos.
    Nombre: "Prototipo 2027.xlsm", en prototipo-2027\entrega\.
B2. Cambios de año: parámetro RUTA_RAIZ_2026 -> RUTA_RAIZ (y la línea de modCore que lo lee); carpeta de
    expedientes C:\Users\ASUS\Documents\Contratos 2027 (no la crees; solo el parámetro); carpeta de versiones en
    Drive propia de 2027 (constante de modBitacora) -> H:\Mi unidad\Prototipo clinica 2027\Versiones.
B3. Quitar columnas sin uso (decisión de Diego D-12): VALOR_EGRESO, ESTADO_EGRESO, FECHA APROBACION LIQUIDACION,
    las columnas CDP/RP DE ADICION de Novedades, RUTA_ARCHIVO y FECHA_APROBACION de Informes_Periodos. Busca y
    ajusta TODAS las líneas de macro que las nombran. Lista en el informe cada línea cambiada.
B4. Aviso de RP repetido (Diego: "no se tienen que repetir, fue error de digitación"): al crear un contrato por
    formulario o carga masiva, si el # RP ya existe en otro contrato, mostrar un aviso y dejar que Diego decida
    (no bloquear). Hacerlo también en el libro 2026 solo si no toca nada más que ese aviso; si no, solo en 2027.
    No cambiar los 4 casos que ya existen.
B5. NO uniformar dependencias (Diego: no es prioritario).
B6. Prueba completa en la copia 2027, abriendo Excel: carga masiva de 2 contratos ficticios, formulario, períodos,
    3 egresos ficticios (uno de diciembre con fecha simulada de enero), IACT, panel de filtros, abrir SECOP por
    lote (con enlaces ficticios), aviso de RP repetido. Captura de cada paso. Deja el libro 2027 vacío al final.

PARTE C · RESPALDO TEMPORAL DE EXPEDIENTES EN DRIVE (Diego: temporal, luego irá a un disco de 1 TB)
C1. Mide el espacio libre de H:. Si quedarían menos de 10 GB libres después de copiar, NO copies: anótalo y sigue.
C2. Copia (no mover) C:\Users\ASUS\Documents\Contratos 2026 (≈8,7 GB, ≈7.600 archivos) a
    H:\Mi unidad\Respaldo-temporal-expedientes\Contratos 2026\  con robocopy /E /COPY:DAT /R:1 /W:1 /XJ,
    sin /MIR ni /PURGE. Guarda el log en prototipo-2027\informe\.
C3. Verifica: misma cantidad de archivos y bytes que el origen; 20 archivos al azar con SHA-256 igual.
C4. NO copies la carpeta de PORTERO_DOCUMENTOS (≈16 GB de etapa precontractual): no cabe con margen. Queda para el
    disco de 1 TB.

ENTREGA
- C:\Users\ASUS\Documents\Codex\ecosistema-informes\E10\INFORME_E10.md con una sección por parte, capturas en la
  misma carpeta, hashes, líneas de VBA cambiadas y lo que no se pudo hacer.
- Al final del chat, en 6 líneas: original corregido (sí/no), libro 2027 listo (sí/no), respaldo temporal (sí/no),
  pruebas en Excel hechas (sí/no), cuántos egresos con fecha futura encontraste, y cualquier regla que no cumpliste.
```

## Después (no es parte de este encargo)
E11 · Limpieza del Centro (aprobado por Diego, D-15): retirar SECUENCIADOR del catálogo sin borrarlo, quitar el acceso roto
del menú Inicio y el de `Codex\2026-07-22`, y reubicar PORTERO en `Documentos\Codex\PORTERO`. Se redacta cuando E10 esté
revisado (un desarrollo a la vez).
