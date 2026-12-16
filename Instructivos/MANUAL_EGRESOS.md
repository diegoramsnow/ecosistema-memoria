# Manual de egresos con NOMBRES 2.4.1

Para Diego. Versión del 16 de diciembre de 2026 (al día con NOMBRES 2.4.1; el proceso de egresos es el mismo de
2.3.0, con los ajustes de 2.3.1 y 2.3.2: lista de chequeo en el plan, aviso de PDF abierto, PARTE 2 y Papelera segura).

**Antes de empezar:** anota la hora. Al final anota la hora otra vez, para saber cuánto tardaste (con 2.3.x tardabas unos 30 minutos o menos; antes, una hora).

---

## Parte A. Preparar (5 minutos)

1. **Excel de GIDI.** Entra a GIDI, haz la consulta de egresos como siempre y descarga el Excel completo, sin tocarlo.
2. Guárdalo en esta carpeta:
   `Contratos 2026\Egresos en proceso\2026\GIDI`
   NOMBRES siempre usa el más reciente de esa carpeta, así que no hace falta borrar los anteriores.
3. **Informe de SIA (recomendado).** En SIA Observa, entra a **Informes y reportes**, descarga el **Informe de contratos extendido** y guárdalo en la carpeta **Informes SIA**. Sirve para encontrar el contrato en las adiciones. Si no lo bajas, NOMBRES avisa y deja seguir.
4. Revisa que la carpeta **Organizar** no tenga PDF sueltos de la tanda anterior. Las subcarpetas (2, 6, FINAL...) no estorban; NOMBRES solo mira los PDF sueltos.

## Parte B. Abrir NOMBRES

5. Abre el **Centro Documental Pixel** desde la barra de tareas.
6. Pulsa **ABRIR** en la tarjeta **03 NOMBRES**. Arriba debe decir **NOMBRES 2.4.1**. Quédate en la pestaña
   **RENOMBRAR Y EGRESOS** (las otras pestañas son de contratos e informes).
7. Pulsa **SELECCIONAR RAÍZ** (arriba a la izquierda) y elige la carpeta **Organizar**.
8. En **REGLA DOCUMENTAL** elige **Egresos**.
9. En el recuadro amarillo verás **«Próximo egreso a buscar en GIDI: 26-0xxxx»**. Ese es el número desde el que vas a descargar. Si no es el que esperabas, detente y avísame.

## Parte C. Descargar de GIDI (paso 1 y 2 de NOMBRES)

10. Pulsa **1 PLAN DE DESCARGA**. Se abre una **lista de chequeo** de tramos, uno por fila: número de tramo, persona
    (CLAUDIAM o ANGIE), **DESDE** y **HASTA** en letra grande, y cantidad. La fila resaltada es la **siguiente**.
11. Para **cada fila**, en orden:
    - En GIDI escribe el DESDE y el HASTA de esa fila y elige la persona.
    - Descarga el PDF. Al guardar, pulsa **COPIAR NOMBRE** y pégalo como nombre del archivo: queda `1.pdf` para el
      tramo 1, `2.pdf` para el tramo 2, y así.
    - Guárdalo directamente en **Organizar**. La casilla **Descargado** se marca sola cuando aparece el archivo
      (también puedes marcarla tú). Si cierras el plan y lo vuelves a abrir, sigue marcado.
    - Descarga todo: también los anulados y los pagos que no son de contratos.
    - Cuando todas estén marcadas, dice «Listo. Pulsa 2 PARTIR DESCARGAS».
12. Cuando tengas todas las descargas, pulsa **2 PARTIR DESCARGAS**.
13. Sale una confirmación con los archivos, el número de hojas y del comprobante al comprobante. Si todo cuadra, pulsa **Sí**.
14. **Resultado normal:** en Organizar queda un PDF por egreso, llamado por su comprobante (`26-02457.pdf`, `26-02458.pdf`...), y las descargas `1.pdf`, `2.pdf` se van a la Papelera de reciclaje.
15. **Si sale un aviso**, NOMBRES no toca nada. Lo que puede decir:
    - *Hay más hojas que egresos:* algún egreso trae 2 hojas. Si puede, te dice en qué archivo y en qué hoja está. Quita esa hoja de más (o únela a la anterior) y vuelve a pulsar PARTIR.
    - *Hay menos hojas que egresos:* falta descargar algo. Revisa los rangos.
    - *Falta un archivo:* por ejemplo, hay 1.pdf y 3.pdf pero no 2.pdf.

## Parte D. Revisar los nombres (paso 3 y 4 de NOMBRES)

16. Pulsa **ESCANEAR**.
17. Pulsa **EXPORTAR FILTRO → EXCEL**. En la ventana que sale:
    - Revisa que esté elegido el Excel de GIDI de hoy.
    - En **Desde el comprobante** debe estar el próximo egreso (el del paso 9). Déjalo así.
    - Acepta. Se abre el Excel.
18. Revisa el Excel:
    - Hoja **OPERACIONES** (en orden de GIDI): mira la columna **NOMBRE PROPUESTO**. Abre 3 o 4 PDF al azar y compara.
    - Filas en **ámbar** (REVISAR): tienen el nombre vacío. Escríbelo tú a mano o déjalo vacío para no renombrar ese PDF.
    - Pagos que no son de contratos: quedan sin nombre. Es normal.
    - Hoja **CONTROL**: si dice OLVIDADO o YA HECHO, revísalo, pero puedes seguir.
19. **Guarda** el Excel (Ctrl+G) y ciérralo.
20. En NOMBRES pulsa **IMPORTAR + VALIDAR** y elige ese Excel. Revisa que diga cuántos quedan listos.
21. Pulsa **EJECUTAR EXCEL VALIDADO** (abajo) y confirma. Los PDF quedan con su nombre final y NOMBRES anota el último egreso para la próxima vez.

## Parte E. SECOP

22. Pulsa **ABRIR SECOP EN ENLACES** (después de importar y validar). Se abre ENLACES con los enlaces ya cargados, con
    los nombres finales (también los que escribiste a mano), en el orden de la hoja PARA SECOP (por cuenta y luego por
    contrato).
23. En ENLACES, valida y abre por tandas, como siempre. Nada se abre solo.
24. Si necesitas ver la lista con rutas, en el Excel está la hoja **PARA SECOP**.

**Si un PDF está abierto** (en Adobe o el visor), NOMBRES no empieza y te dice cuál cerrar, en PARTIR, EJECUTAR y
ARCHIVAR. Ciérralo y vuelve a pulsar. No se cambia nada.

## Parte F. Archivar (paso 5 de NOMBRES)

25. Pulsa **5 ORGANIZAR Y ARCHIVAR** (se activa solo después de ejecutar).
26. Sale un resumen: cuántas carpetas de cuenta se crean, cuántos PDF se copian y cuántos se mueven, y los avisos. Si está bien, acepta.
27. Resultado:
    - En **Organizar\2**, **Organizar\6**, **Organizar\FINAL**, etc., queda una **copia** de cada PDF, para armar el BUS.
    - El **original** queda en `Documentos\Contratos 2026\<contrato>\03_Ejecucion_y_Cuentas`.
    - Si un contrato no tiene carpeta 03_Ejecucion_y_Cuentas, su PDF se queda en Organizar y te avisa. Crea esa carpeta y muévelo a mano.
    - **Si ya existe un PDF con el mismo nombre en el expediente**, NOMBRES pregunta uno por uno «¿Es una parte 2?».
      **Sí:** queda como `… PARTE 2.pdf` (o PARTE 3 si ya hay 2). **No:** ese PDF no se mueve y queda en Organizar.
28. El nombre del lote para el BUS está en la hoja **CUENTAS** del Excel (por ejemplo «26-02457 a 26-02480»).

## Si algo sale mal

- **DESHACER ÚLTIMO LOTE** (abajo):
  - La primera vez deshace el archivar: los PDF vuelven a Organizar.
  - La segunda vez deshace el renombrado: vuelven a llamarse 26-02457.pdf, etc.
- Si repites una tanda después de deshacer, en el paso 17 escribe a mano el primer comprobante de la tanda en **Desde el comprobante**.
- No borres archivos a mano dentro de la tanda. Pregúntame primero.

## Al terminar

Anota la hora y mándame:
1. Cuánto tardaste en total.
2. Qué paso te costó o te confundió.
3. Captura de cualquier aviso que no entendiste.
