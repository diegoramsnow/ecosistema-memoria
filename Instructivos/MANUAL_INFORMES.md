# Manual de informes de actividades, de principio a fin (NOMBRES 2.4.2)

Para Diego. Versión del 17 de diciembre de 2026. Para los días 1, 5, 10, 15, 20, 25 y 30.

**Qué cambió:** ya no usas ChatGPT para nombrar, ni Proc_Egresos para los enlaces de SIA, ni RUTAS para mover. Todo lo
demás sigue como lo haces. NOMBRES nunca borra: lo que quita va a la Papelera de Windows, y el archivo se puede deshacer.

**Versión correcta:** abre el **Centro Documental Pixel** desde la barra de tareas y pulsa **ABRIR** en la tarjeta **03
NOMBRES**. Arriba debe decir **NOMBRES 2.4.2**.

**Antes de empezar:** anota la hora.

---

## Parte 1. Identificar y descargar (como siempre)

1. En el Prototipo, hoja **Informes_Periodos**: **Actualizar pendientes** y filtra los pendientes.
2. Abre en SECOP las cuentas con ENLACES, por lotes. Si la cuenta está **aprobada**, descarga el informe; si está
   rechazada, la dejas.
3. Guarda cada informe en su carpeta, así:

   ```
   Informes ultimos\informes\2\        ← informes de la cuenta 2
   Informes ultimos\informes\7\        ← informes de la cuenta 7
   Informes ultimos\informes\final\7\  ← informe final y acta de liquidación (el 7 es solo para tu control)
   ```
   - El número de la carpeta es el número de cuenta. Ese número es el que NOMBRES le pone al informe.
   - Todo lo que esté dentro de **final** sale como final, sin importar la subcarpeta. Si el archivo dice «acta» o
     «liquidación», queda como acta de liquidación; si no, como informe final.
   - No importa cómo lo haya nombrado el contratista: NOMBRES lo arregla.
4. Marca **x** en ESTADO_DESCARGA. Si ves una terminación anticipada, corrige la fecha en el Prototipo. En los finales,
   pon en Contratos el estado jurídico **terminado**.
5. Filtra las **x**: estado SECOP de pendiente a aprobado y pinta de amarillo. Si toca, saca el informe de cuentas
   pendientes para los directores (Google Drive).

## Parte 2. Nombrar con NOMBRES (antes: ChatGPT)

6. En NOMBRES, pestaña **RENOMBRAR Y EGRESOS**:
   - Elige la carpeta `Informes ultimos\informes` y escanea.
   - En **REGLA DOCUMENTAL** elige **Informes**. No hace falta marcar nada más.
   - Pulsa **EXPORTAR** y mira el Excel. En **NOMBRE PROPUESTO** queda el nombre final, por ejemplo:
     `430-InformeAct-05.pdf`, `CP-TC-031-InformeAct-02.pdf`, `430-InformeAct-Final.pdf`, `430-ActaLiq-Final.pdf`,
     `430-InformeAct-05_Parte1.pdf`.
   - Las filas en **ámbar** quedan vacías: NOMBRES no estuvo seguro (por ejemplo, el archivo dice informe 04 y está en la
     carpeta 5, o no trae número de contrato). Escribe tú el nombre en esas filas, o déjalas vacías para no tocarlas.
   - Guarda el Excel, **IMPORTA**, revisa que la validación no tenga errores y pulsa **EJECUTAR**. Los que ya tenían el
     nombre bien no cambian.

## Parte 3. Firmas y peso

7. Revisa las firmas como siempre.
8. **Comprimir (opcional, solo después de revisar las firmas):** pestaña **COMPRIMIR** → **COMPRIMIR CARPETA** → elige
   `Informes ultimos\informes`. La casilla **Incluir subcarpetas** ya viene marcada, así que revisa de una vez todas
   las cuentas (2, 7, final\7…). NOMBRES solo toma los PDF de más de unos 3.800 KB; la columna **Carpeta** dice de qué
   cuenta es cada uno. En la tabla:
   - **USAR:** quedó por debajo del límite de SIA.
   - **DIVIDIR:** no baja, así que se parte en `…_Parte1.pdf` y `…_Parte2.pdf`, en la misma carpeta del original.
   - **Hacer a mano en Adobe:** ni dividiendo baja, y NOMBRES no lo toca.

   Pulsa **APLICAR**. El original va a la Papelera. Abre uno y mira que las firmas se lean.

## Parte 4. Cargar en SIA Observa (antes: Proc_Egresos)

9. Pestaña **ARCHIVAR** → año **2026** → **ARCHIVAR INFORMES** → elige `Informes ultimos\informes`.
10. Sale la **VISTA PREVIA** («N listos · N para revisar») con una línea **Enlaces SIA** que dice cuántos vínculos hay
    por carpeta (por ejemplo «Carpeta 2: 2 · Carpeta 7: 3 · FINAL: 1 · Total: 9»). Pulsa **VER EXCEL** si quieres:
    - La hoja **PARA SIA** va en el mismo orden de tus carpetas: primero la cuenta (1, 2, 7, 10, 11 y al final FINAL) y
      dentro de cada una por contrato. El filtro **CUENTA** ya sale en ese orden.
    - Hay una fila por documento, para saber qué subir, y la columna **N.º ENLACE** dice a qué vínculo pertenece. Un
      contrato con informe final y acta, o con Parte1 y Parte2, comparte un solo vínculo.
    - La hoja **RESUMEN SIA** da por carpeta cuántos enlaces y cuántos documentos hay.
11. Pulsa **ABRIR SIA EN ENLACES**. Eso solo carga la lista en ENLACES; no abre nada. En ENLACES abres por tandas, como
    siempre, y ya sabes cuántos abrir por carpeta con el resumen del paso 10. Cada vínculo es un contrato: carga ahí
    todos sus documentos de esa carpeta, dos veces cada informe (supervisor e interventor), arrastrando desde
    `Informes ultimos\informes`. En los finales, informe final, acta y terminación en el mismo vínculo. Las actas de
    terminación anticipada, primero y aparte.
    **No cierres NOMBRES mientras cargas**, para no tener que repetir la vista previa. Si lo cerraste, repite el paso 9.

## Parte 5. Archivar (antes: RUTAS)

12. Cuando termines en SIA, pulsa **MOVER LOS LISTOS**. Cada informe va a `03_Ejecucion_y_Cuentas` de su contrato.
    - Los **REVISAR** no se mueven y dicen por qué (no encuentra la carpeta del contrato, ya existe un archivo con ese
      nombre, nombre repetido). Esos los pasas tú.
    - Si algo salió mal, **DESHACER ÚLTIMO ARCHIVO** lo devuelve todo a `Informes ultimos`.
13. NOMBRES ofrece mandar a la Papelera las carpetas vacías (2, 7, final…). Acepta si ya no las necesitas.
14. En **Informes_Periodos**: quita la x, marca descargado y cargado y quita el amarillo, como siempre.

---

## Si algo no sale
- **«El PDF está abierto»:** cierra Adobe o el visor y vuelve a pulsar.
- **«No encuentro la carpeta de 092-2026 (¿será 092-2016?)»:** la carpeta del contrato tiene el año mal escrito. Ese
  archivo lo pasas tú.
- **Un contrato de 2027:** cambia el año arriba en ARCHIVAR. Los informes de contratos 2026 siguen con 2026 aunque
  estemos en 2027.
- **Excel no abre:** la vista previa en la ventana sirve igual.

**Al terminar:** anota la hora y dime cuánto tardaste y qué te estorbó.
