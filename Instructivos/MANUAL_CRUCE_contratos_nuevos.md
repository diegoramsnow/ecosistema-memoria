# Cómo cargar contratos nuevos con CRUCE 1.0.0

Para Diego. Versión del 13 de diciembre de 2026.

**Qué hace CRUCE:** junta el export de SECOP y la base de Neyla, saca solo los contratos que todavía no están en tu Prototipo, te los deja listos para pegar en `Carga_Contratos` y te dice qué datos no cuadran. No abre SECOP ni SIA, no usa IA y **nunca modifica** tus archivos: lee copias.

**Antes de empezar:** anota la hora. Al final anótala otra vez, para saber cuánto tardaste (antes eran 2 a 4 horas por tanda).

---

## Parte A. Conseguir los dos archivos (5 minutos)

1. **Export de SECOP.** Descarga de Datos Abiertos el Excel de contratos de la Clínica, como siempre. **No lo depures**: CRUCE lo usa tal como baja. Guárdalo donde quieras (por ejemplo, Descargas).
2. **Base de Neyla.** Pídele a Neyla la base **más reciente** (la que tenga la hoja `CONTRATOS 2026`). Guárdala donde quieras.
   - Si la base es vieja, los contratos nuevos saldrán como «no encontrados». No pasa nada malo, solo te faltarán datos.

No hace falta copiar estos archivos a ninguna carpeta especial. La carpeta `muestras` fue solo para la prueba de Codex.

## Parte B. Cruzar (1 minuto)

3. Abre el **Centro Documental Pixel** desde la barra de tareas.
4. Pulsa **ABRIR** en la tarjeta **CRUCE · Contratos nuevos**. En el título debe decir **CRUCE 1.0.0**.
5. Revisa las tres casillas. La ventana recuerda las rutas de la última vez, así que normalmente solo cambias las dos primeras:
   - **01 Export de SECOP:** pulsa **Elegir…** y escoge el archivo del paso 1.
   - **02 Base de Neyla:** pulsa **Elegir…** y escoge el archivo del paso 2.
   - **03 Prototipo:** tu `Prototipo 2026.xlsm` de siempre. No hace falta cerrarlo, porque CRUCE lee una copia.
6. **Año:** deja `2026`. En 2027, para contratos de 2027, pon `2027` y elige el Prototipo 2027.
7. Pulsa **CRUZAR**. En unos segundos verás tres recuadros:
   - **verde:** cuántos contratos nuevos hay para pegar;
   - **naranja:** cuántas cosas hay que revisar;
   - **lila:** cuántos no se encontraron.

   Debajo salen los avisos. El Excel de resultado se abre solo y queda guardado en `MIMI-OS\salidas\cruce`. Si lo cierras, el botón **Abrir carpeta de resultados** te lleva a él.

## Parte C. Revisar el Excel (lo importante)

El Excel tiene 4 hojas. Míralas en este orden:

8. **REVISAR.** Cada línea es algo que decides tú. Mira las columnas SECOP y NEYLA y escribe tu decisión en **DECISIÓN DE DIEGO**. Si hay que cambiar un dato, **cámbialo en la hoja PARA PEGAR** (no en el Prototipo).
   - *Fecha distinta:* SECOP y Neyla no coinciden. CRUCE dejó la de SECOP.
   - *Valor distinto:* CRUCE dejó el valor de Neyla (el inicial). SECOP a veces trae el valor con adiciones.
   - *Dato que no se pudo leer:* Neyla tiene «N/A» o algo raro. **Si es el valor del contrato, el Prototipo no deja crear el contrato con valor 0.** Consigue el valor real (SECOP o Neyla) y escríbelo en la columna J de PARA PEGAR, o borra esa fila y cárgalo otro día.
   - *CDP mayor que el contrato:* solo informativo (liberación pendiente). No es error.
   - *RP repetido:* el mismo RP aparece en otro contrato. Verifícalo con presupuesto.
   - *Dependencia fuera de la lista:* la dirección de Neyla no es igual a ninguna del Prototipo (por ejemplo, «GERENTE» en vez de «GERENCIA»). Corrígela en la columna N.
   - *Supervisor con encargo o distinto:* CRUCE dejó el de Neyla. Cámbialo si no es el titular.
   - *Referencia repetida en SECOP:* SECOP tiene dos filas con el mismo número. CRUCE usó la firmada y no cancelada.
9. **NO ENCONTRADOS.** Contratos que están en un solo lado:
   - *Solo SECOP:* falta en la base de Neyla. Pídele los datos.
   - *Solo base de Neyla:* SECOP aún no lo publica en Datos Abiertos. Espera a la próxima descarga.

   Estos **no** van en PARA PEGAR. Saldrán solos en un próximo cruce, cuando estén en los dos lados.
10. **RESUMEN.** Los números y los avisos (por ejemplo, filas de SECOP sin número de contrato reconocible, que no se usan).

## Parte D. Pegar en el Prototipo (como siempre)

11. En el Excel de CRUCE, hoja **PARA PEGAR**, selecciona desde **A2** hasta la última fila, en la columna **Y**. No selecciones la fila 1 de títulos.
12. Copia (Ctrl+C).
13. En tu Prototipo, hoja **Carga_Contratos**, haz clic en **A4** y usa **Pegado especial → Valores** (clic derecho → el ícono «123»).
14. Pulsa **Crear contratos**.
15. Mira la columna **Z (RESULTADO)** de Carga_Contratos:
    - Si dice que se creó, listo.
    - Si dice **ERROR: Valor invalido**, ese contrato tiene valor 0. Vuelve al paso 8, escribe el valor real y repite.
16. Revisa en la hoja **Contratos** 2 o 3 de los contratos creados: fechas, valor, CDP, RP y enlaces.
17. Anota la hora final.

---

## Si algo sale mal

- **«Falta la hoja CONTRATOS 2026»:** elegiste otro archivo como base de Neyla, o la hoja tiene otro nombre. Revisa el archivo o el año.
- **El archivo está abierto o bloqueado:** ciérralo en Excel y pulsa CRUZAR otra vez.
- **0 contratos nuevos:** todo lo de SECOP y Neyla ya está en tu Prototipo. Es normal si cargaste hace poco.
- **Algo no cuadra y no sabes por qué:** no pegues nada. Mándame el Excel de resultado y te digo.

## Lo que CRUCE no hace

No entra a SECOP ni a SIA, no modifica el Prototipo ni la base de Neyla, y no decide qué dato vale cuando SECOP y Neyla no coinciden. Eso lo decides tú en REVISAR.
