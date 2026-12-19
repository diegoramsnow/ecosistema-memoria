# Encargo E19c para Codex · LIQUIDAR 1.2.1: centavos y cuadro ESTADO FINANCIERO

Autor: Claude · 2026-12-19. Pedido por Diego (2026-12-19: «sí… y si hay algo más que complementar en el E19c»).
Origen: dos casos reales de Diego el 2026-12-18 en la primera puesta al día con LIQUIDAR 1.2.0:
1. CP-TC-015-2026: el saldo trae centavos (2.007,51) y el visor solo acepta pesos enteros.
2. 270-2026: el visor no muestra el cuadro del dinero del acta.

Revisión de Claude (solo lectura, 53 actas que LIQUIDAR ya leyó en el PC de Diego, caché de MIMI-OS d827b3a):
- El formato de casi todas las actas (GJC-FR-01 v05, «terminación y liquidación por mutuo acuerdo») trae un cuadro
  ESTADO FINANCIERO con: VALOR DEL CONTRATO, VALOR EJECUTADO, VALOR DE LA PRESENTE ACTA, SALDO PENDIENTE POR EJECUTAR
  y SUMAS IGUALES. Siempre se cumple: **ejecutado + valor de esta acta + saldo = total**.
- El visor hoy recorta solo una franja de unos 2 cm alrededor del renglón del saldo. Cuando ese renglón viene en
  blanco, el OCR no lo ve y no hay recorte: pasa en **17 de 53 actas**, no solo en el 270.
- **Corrección importante:** en el 270 el saldo es **0**, no 2.500.000. Los 2.500.000 son el valor de esta acta
  (el último pago): 15.000.000 + 2.500.000 = 17.500.000. El borrador anterior decía «saldo = total − ejecutado»:
  eso estaba mal y se descarta. El valor ejecutado para SIA del 270 sería 17.500.000.
- En CP-TC-015 el cuadro empieza al final de la página 2 y termina en la página 3. El OCR deja los importes como
  `$50.654.376.67` y `$9,343,615.82`, y el lector actual convertía `$2.007,51` en 200.751.
- Revisado en Codex/MIMI-OS d827b3a: `servicio.pesos()` solo admite enteros; `nucleo._a_entero()` redondea lo de
  SIA; `formato_sia_valor()` = entero × 100; `ocr._ANCLAS` no tiene anclas del cuadro.
- Pendiente de entrega del E19b que se suma: el auditor `audit_release.ps1` marcó la falta de
  `Centro Documental Pixel.lnk` dentro de la carpeta de entrega (el anclado de la barra funciona bien).

Claude ya programó y probó el núcleo 0.4.0 (61 pruebas): `Piloto-liquidar/` de este repositorio y
`entrada_liquidar_1.2.1.zip`.

## Instrucciones para Diego
1. Descarga `entrada_liquidar_1.2.1.zip` (adjunto) y descomprímelo en
   `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Si pregunta, reemplaza la carpeta `liquidar`.
2. Cierra el Centro, LIQUIDAR, Excel y el Prototipo.
3. Abre Codex (chat nuevo o el del E19b), copia el bloque que empieza con «ENCARGO E19c» y pégalo.
4. Cuando termine, pega aquí su resumen de 8 líneas.

Cómo reconocer la versión correcta: el título de la ventana de LIQUIDAR dice **LIQUIDAR 1.2.1** y la tarjeta del
Centro dice 1.2.1.

```text
ENCARGO E19c · LIQUIDAR 1.2.1: CENTAVOS Y CUADRO ESTADO FINANCIERO

Contexto: lee entrada_claude\liquidar\README.md (núcleo 0.4.0, sección «Novedades 0.4.0»), AGENTS.md de MIMI-OS y
tu informe E19 (ecosistema-informes\E19\INFORME_E19.md). Parte de LIQUIDAR 1.2.0 (MIMI-OS main d827b3a).
El Prototipo REAL de hoy tiene las hojas Consulta (modConsulta), SIA_BASICO y ANTICIPADAS Y ADICIONES, y puede tener
ya la columna ETAPA DE CIERRE (Diego hizo la puesta al día el 18-dic). Todo eso es correcto: NO lo toques.
Informe en C:\Users\ASUS\Documents\Codex\ecosistema-informes\E19c\INFORME_E19c.md con capturas.

1. RESPALDO Y PUNTO DE PARTIDA: git status limpio y commit de respaldo si hace falta; exe de LIQUIDAR, catálogos,
   estado.json y cambios_prototipo.csv copiados a Documents\Codex\_cuarentena\E19c\. Anota el SHA-256 del Prototipo
   real, del informe de SIA y de las actas, y si el Prototipo ya tiene ETAPA DE CIERRE.

2. NÚCLEO: reemplaza liquidar\__init__.py, liquidar\lector.py, liquidar\nucleo.py y pruebas\test_liquidar.py por los
   de entrada_claude\liquidar. Todos los importes pasan a Decimal con 2 decimales (a_pesos, miles, formato_sia_valor).

3. SERVICIO, VENTANA Y EXCEL (centavos de punta a punta):
   - servicio.pesos(): usa a_pesos del núcleo. Acepta «1.234.567,89», «1234567,89», «1234567», «2007,51» y
     «2007.51». Rechaza texto sin cifras con el mensaje «Escribe el valor en pesos; los centavos van con coma.»
   - Ficha y visor: muestran los importes con miles() (punto de miles, «,dd» solo si hay centavos), no con str().
   - estado.json: guarda los importes como texto. Lo viejo (enteros, «2007») debe seguir abriendo igual.
   - Excel PARA SIA: el valor sale de formato_sia_valor (59.997.992,49 → 5999799249). CONTROL con «#,##0.00».
   - Busca en src y ui cualquier otro int(), round() o «pesos enteros» sobre importes y cámbialo.

4. RECORTE DEL CUADRO EN EL VISOR (liquidar\ocr.py):
   - Nuevas anclas de inicio: «ESTADO FINANCIERO» y «BALANCE FINANCIERO»; ancla de fin: «SUMAS IGUALES» (tolera los
     mismos errores de OCR que las anclas actuales: O/0, I/1/L, letras pegadas).
   - Recorta el cuadro completo, de la línea de inicio (un poco antes) a la de SUMAS IGUALES (un poco después),
     con el título «Cuadro estado financiero». Si el cuadro sigue en la página siguiente (pasa en CP-TC-015),
     haz dos franjas: «(1 de 2)» hasta el final de la página y «(2 de 2)» desde arriba hasta SUMAS IGUALES.
   - Si no encuentra el inicio pero sí VALOR EJECUTADO o SUMAS IGUALES, recorta alrededor de esos renglones.
     Si no encuentra nada del cuadro, muestra completa la página donde aparezca «FINANCIERO» (si no, la página 2).
   - El cuadro va primero en el visor; las franjas de la fecha siguen igual.
   - Sube _VERSION de la caché para que se rehagan las franjas. Si hay que repetir el OCR, que sea una sola vez y
     anota cuánto tarda con las actas reales.

5. ACCESO INTERNO: si audit_release.ps1 sigue marcando la falta de «Centro Documental Pixel.lnk» en la carpeta de
   entrega, créalo apuntando al mismo exe publicado que abre el anclado de la barra de tareas. No cambies el anclado
   ni otras tarjetas. Vuelve a correr el auditor y anota el resultado.

6. PRUEBA REAL (obligatoria), desde el anclado del Centro, título «LIQUIDAR 1.2.1 · Pendientes de SIA y SECOP»:
   - Con el Prototipo real SOLO LECTURA: BUSCAR Y LEER ACTAS y REVISAR PROTOTIPO. Anota los números y compáralos con
     los de antes de cambiar nada.
   - Abre en el visor (son actas reales ya liquidadas; si ya no salen en pendientes, usa una copia del Prototipo en
     Documents\Codex\_tmp_claude_no_usar\E19c\ donde vuelvan a estar pendientes):
     a) 270-2026: se ve el cuadro completo; saldo propuesto 0 con la nota «Saldo en blanco…»; ejecutado 17.500.000.
     b) CP-TC-015-2026: se ven las dos partes del cuadro; saldo 2.007,51; ejecutado 59.997.992,49; escribir
        «2.007,51» a mano también funciona.
     c) 366-2026 (saldo 10.000.000) y un acta normal con «CERO ($0)»: igual que antes, con el cuadro visible.
     d) Cuenta en cuántas de las actas leídas aparece ahora el recorte del cuadro (antes: faltaba en 17 de 53).
   - EXPORTAR PARA SIA solo en la copia, con CP-TC-015 y 270: el valor de G debe ser 5999799249 y 1750000000.
   - Toda escritura (YA LIQUIDÉ EN SIA, MARCAR LO APROBADO) solo en la copia. Comprueba también en la copia que
     Consulta (CONSULTAR y LIMPIAR con 3 contratos), SIA_BASICO y ANTICIPADAS Y ADICIONES siguen funcionando.
   - SHA-256 del Prototipo real, informe de SIA y actas antes y después: iguales (si Diego usó el Prototipo mientras
     trabajabas, dilo). Al final: casilla Prototipo con la ruta real, estado.json y CSV reales sin datos de prueba.

7. Pruebas automáticas: todas deben pasar. Recompila, publica la tarjeta 1.2.1 en el Centro y haz commit en MIMI-OS
   main «E19c: LIQUIDAR 1.2.1», sin cachés, textos de actas, copias del Prototipo ni resultados. Actualiza README del
   módulo, 02_CURRENT_STATE.md, 11_WORKING_MEMORY.md y 10_SESSION_LOG.md.

Prohibido: modificar el Prototipo real, el informe de SIA o las actas; borrar archivos de Diego; cambiar otras
tarjetas o el anclado; subir datos a internet o a git.

Al final del chat, en 8 líneas: LIQUIDAR 1.2.1 visible (sí/no); 270 con cuadro y saldo 0 (sí/no); CP-TC-015 con
2.007,51 y PARA SIA 5999799249 (sí/no); actas con recorte del cuadro (N de N); números reales antes y después;
Consulta, SIA_BASICO y ANTICIPADAS intactas (sí/no); acceso .lnk y auditor; SHA real igual, pruebas y commit.
```
