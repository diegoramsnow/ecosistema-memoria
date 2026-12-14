# Cómo nombrar, comprimir y archivar contratos nuevos e informes con NOMBRES 2.4.0

Para Diego. Versión del 14 de diciembre de 2026.

**Qué cambia:** ya no necesitas ChatGPT para las listas ni para nombrar informes, ni Proc_Egresos ni RUTAS para pasar los
archivos a sus carpetas. Tu forma de trabajar sigue igual: descargas y nombras con PEGADOR, revisas firmas y cargas en SIA
como siempre. NOMBRES nunca borra: lo que quita va a la Papelera de Windows, y el archivo se puede deshacer.

**Cómo saber que es la versión correcta:** abre el **Centro Documental Pixel** desde la barra de tareas y pulsa **ABRIR** en la
tarjeta **03 NOMBRES**. Arriba debe decir **NOMBRES 2.4.0**. Tiene cuatro pestañas: RENOMBRAR Y EGRESOS, LISTAS PARA
PEGADOR, COMPRIMIR y ARCHIVAR.

**Antes de empezar:** anota la hora. Al final anótala otra vez, para comparar.

---

## Parte 1. Contratos nuevos

### A. Listas para PEGADOR (en vez de pedirlas a ChatGPT)
1. En tu Excel de trabajo (por ejemplo, la hoja PARA PEGAR de CRUCE) copia la columna de números de contrato
   (`001-2026`, `CP-TC-033-2026`…).
2. En NOMBRES, pestaña **LISTAS PARA PEGADOR**, pega la columna en la caja **01 Números de contrato** (Ctrl+V).
   Debajo dice cuántos reconoció. Si alguno sale en **No reconocidos**, corrígelo en la caja.
3. Pulsa el botón de la lista que vas a usar: **CONTRATO**, **DESIGNACIÓN**, **ACTA DE INICIO**, **RP**, **ETAPA
   PRECONTRACTUAL** o **DIVIDIR ETAPA**. Abajo dice «Copiada: N líneas».
4. En PEGADOR pulsa **CARGAR** y descarga o divide como siempre, pegando cada nombre con el atajo.
   - **DIVIDIR ETAPA** alterna por contrato: «001 CDP», «001 Estudios previos», «002 CDP»… y en los CP agrega Invitacion,
     Oferta, Evaluacion y Seleccion. Si tu orden es otro, pulsa **EDITAR PATRONES** y cámbialo; NOMBRES lo recuerda.

### B. Revisar firmas (como siempre, tú)

### C. Comprimir (opcional, solo después de revisar firmas)
5. Pestaña **COMPRIMIR** → **COMPRIMIR CARPETA** → elige tu carpeta de trabajo.
6. NOMBRES toma solo los PDF que pasan de unos 3.800 KB y prueba a bajarlos. Verás una tabla con KB antes y después y la
   decisión:
   - **USAR:** quedó por debajo del límite de SIA.
   - **DIVIDIR:** no baja; se parte en `…_Parte1.pdf`, `…_Parte2.pdf`.
   - **Hacer a mano en Adobe:** ni dividiendo baja. NOMBRES no lo toca.
7. Pulsa **APLICAR**. El archivo comprimido queda con el mismo nombre y el original va a la Papelera (por si lo necesitas).
   Abre uno o dos y mira que las firmas se lean bien.

### D. Cargar en SIA (como siempre)

### E. Archivar (en vez de Proc_Egresos y RUTAS)
8. Haz primero la **carga masiva** en el Prototipo, para que existan las carpetas de los contratos.
9. En NOMBRES, pestaña **ARCHIVAR**: año **2026** (en 2027, pon 2027) → **ARCHIVAR CONTRATOS** → elige tu carpeta de
   trabajo en Descargas.
10. Mira la **VISTA PREVIA**: «N listos · N para revisar · N omitidos». En **OK** va el nombre final y la carpeta 01 o 02.
    - **REVISAR** (ámbar): NOMBRES no lo mueve; dice por qué (no encuentra la carpeta, nombre repetido, ya existe en el
      expediente, tipo no reconocido). Esos los haces a mano.
    - **OMITIR:** la etapa precontractual completa y lo que no es PDF se quedan donde están.
    - **AVISOS:** documentos que faltan en algún contrato (por ejemplo, «001-2026: falta RP»).
    - **VER EXCEL** abre la misma lista en Excel, si te queda más cómodo.
11. Pulsa **MOVER LOS LISTOS**. Si algo salió mal, **DESHACER ÚLTIMO ARCHIVO** lo devuelve todo.
12. Al final NOMBRES ofrece mandar a la Papelera las carpetas vacías. Luego marca en la hoja Contratos lo de siempre
    (rendido, completo).

## Parte 2. Informes

### A. Nombrar (en vez de ChatGPT)
1. Descarga los informes aprobados a `Informes ultimos\<número de cuenta>` y los finales a `FINAL`, como siempre.
2. Pestaña **RENOMBRAR Y EGRESOS**, como hacías antes: escanea `Informes ultimos`, en **REGLA DOCUMENTAL** elige
   **Informes**, exporta, revisa el Excel, importa y ejecuta. El número de informe sale de la carpeta de cuenta y el
   nombre queda como `430-InformeAct-05.pdf`, `430-InformeAct-Final.pdf`, `430-ActaLiq-Final.pdf` o `…_Parte1.pdf`.
   - Los nombres mal puestos por el contratista («2.001», «Inf Act», ceros de más) se arreglan solos.
   - Lo dudoso queda **vacío y en ámbar** (por ejemplo, el archivo dice informe 04 y está en la carpeta 5, o no trae
     número de contrato). Ese lo nombras tú.

### B. Revisar firmas y, si hace falta, comprimir (Parte 1, pasos 5 a 7)

### C. Cargar en SIA
3. Pestaña **ARCHIVAR** → **ARCHIVAR INFORMES** → elige `Informes ultimos`. La vista previa trae la hoja **PARA SIA**
   (ordenada por contrato y cuenta, con el enlace de SIA de tu Prototipo).
4. Pulsa **ABRIR SIA EN ENLACES** y carga en SIA como siempre (supervisor e interventor), arrastrando desde
   `Informes ultimos`.

### D. Archivar
5. Cuando termines en SIA, vuelve a la vista previa y pulsa **MOVER LOS LISTOS**. Cada informe va al
   `03_Ejecucion_y_Cuentas` de su contrato. Los REVISAR se quedan para ti. **DESHACER ÚLTIMO ARCHIVO** si hace falta.
6. En Informes_Periodos quita la x y marca descargado y cargado, como siempre.

---

## Si algo no sale
- **«El PDF está abierto»:** cierra el PDF o Adobe y vuelve a pulsar.
- **«No encuentro la carpeta de 092-2026 (¿será 092-2016?)»:** es una carpeta con el año mal escrito; ese archivo lo mueves tú.
- **Contrato de 2027 con el año en 2026:** cambia el año arriba en ARCHIVAR.
- **Excel no abre:** la vista previa en la ventana sirve igual.

**Al terminar la primera tanda real:** dime cuánto tardaste y qué te estorbó, y lo ajusto.
