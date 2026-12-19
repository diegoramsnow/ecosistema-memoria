# Cómo liquidar en SIA con LIQUIDAR 1.2.1

Para Diego. Versión del 19 de diciembre de 2026.

**Qué hace LIQUIDAR:** te dice qué contratos están pendientes de liquidar en SIA y cuáles están pendientes de cerrar en SECOP. Lee el acta de liquidación de la carpeta de cada contrato y te propone la **fecha del acta** y el **valor ejecutado** (total menos saldo pendiente). Tú confirmas en un visor y él te arma el Excel para pegar con PEGADOR: fecha, valor y carpeta del acta. Cuando ya liquidaste o cerraste, lo anota en tu Prototipo, solo con tu SÍ.

No entra a SIA ni a SECOP, no usa IA ni internet y no toca tus actas. En el Prototipo solo escribe lo que tú apruebes, siempre con una copia de respaldo antes.

**La columna ETAPA DE CIERRE**

Es la última columna de la hoja Contratos, después de Direccion. Tiene una flechita con tres opciones, siempre en este orden:

| ETAPA DE CIERRE | Quiere decir | ESTADO PLATAFORMA |
|---|---|---|
| TERMINADO EN SIAO | Ya cargaste el egreso final. **Falta liquidar en SIA.** | TERMINADO |
| LIQUIDADO EN SIAO | Ya liquidaste en SIA. **Falta cerrar en SECOP.** | TERMINADO |
| CERRADO EN SECOP | Ya cerraste en SECOP. Sale de las listas. | LIQUIDADO |

Lo que tú escribas a mano en esa columna manda. LIQUIDAR solo avanza un paso a la vez y nunca la devuelve.

**Antes de empezar:** anota la hora. Al final anótala otra vez (antes eran unos 30 minutos por cada 10 actas).

---

## La primera vez: poner al día la columna (una sola vez)

Tu Prototipo todavía no tiene la columna ETAPA DE CIERRE. Se crea sola la primera vez que apruebes algo. LIQUIDAR ya calculó la etapa de 388 contratos según lo que hoy dicen ESTADO PLATAFORMA y la fecha de liquidación: 337 CERRADO EN SECOP, 49 TERMINADO EN SIAO y 2 LIQUIDADO EN SIAO.

1. Cierra el Prototipo. Abre LIQUIDAR desde el Centro (el título debe decir **LIQUIDAR 1.2.1**).
2. Pulsa **BUSCAR Y LEER ACTAS** y luego **REVISAR PROTOTIPO**. Se abre un Excel **REVISION_** con la fecha de hoy.
3. Ve a la hoja **PONER AL DIA**. Revisa por encima la columna **PROPUESTO**.
4. Para aprobarlas todas de una vez: haz clic en **F2**, escribe **SÍ** y pulsa Enter. Vuelve a hacer clic en F2 y haz **doble clic en el cuadrito** de la esquina de abajo a la derecha de la celda. El SÍ se copia hasta la última fila.
   Si alguna no te convence, borra su SÍ.
   **Si las que proponen TERMINADO EN SIAO ya están liquidadas en SIA**, borra su SÍ (filtra PROPUESTO por TERMINADO EN SIAO, selecciona la columna F y pulsa Supr). Esas se marcan después desde la hoja PENDIENTES SIA, con su fecha (ver Parte E, paso 17), sin exportar ni pegar en SIA.
5. Guarda y cierra ese Excel.
6. Pulsa **MARCAR LO APROBADO**. Te muestra «388 cambios». Pulsa **SÍ, ESCRIBIR** y espera unos minutos.
7. Abre el Prototipo y comprueba que al final, después de Direccion, está **ETAPA DE CIERRE** con los valores puestos. Ciérralo.

La hoja **Consulta** también te mostrará la nueva columna como una casilla más para elegir.

## Parte A. Preparar (3 minutos)

1. Carga en SIA los egresos finales de la carpeta `EN PROCESO\SIAO\FINAL`. En el Prototipo pon **TERMINADO** en ESTADO PLATAFORMA y elige **TERMINADO EN SIAO** en ETAPA DE CIERRE.
2. Revisa que cada contrato tenga su acta en `Contratos 2026\<contrato>\03_Ejecucion_y_Cuentas`, con «Liq» en el nombre (por ejemplo `437-ActaLiq-Final.pdf`).
3. En SIA Observa descarga el **Informe de contratos extendido** de hoy y guárdalo encima del anterior en:
   `Documentos\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Egresos en proceso\Informes SIA`
   De ahí LIQUIDAR toma el valor inicial y las adiciones de cada contrato.
4. Cierra el Prototipo.

## Parte B. Leer las actas

5. Abre el **Centro Documental Pixel** desde la barra de tareas y pulsa **ABRIR** en **LIQUIDAR**. El título debe decir **LIQUIDAR 1.2.1**.
6. Revisa las tres casillas: carpeta de contratos, Prototipo e Informe SIA extendido.
7. Pulsa **BUSCAR Y LEER ACTAS**. Al lado verás algo como: «49 pendientes de liquidar en SIA · 0 listas · 49 para confirmar · 2 pendientes de cerrar en SECOP · 33 diferencias».

## Parte C. Confirmar en el visor (lo importante)

El visor recorre solo los pendientes de liquidar. A la izquierda ves pedazos del acta (la fila del **saldo** y las partes donde va la **fecha**). A la derecha ves los datos propuestos.

8. En cada acta mira dos cosas:
   - **Saldo por ejecutar.** Si el acta dice 0, CERO o -0-, deja 0. Si dice otro valor (terminación anticipada), escríbelo.
   - **Fecha del acta** (la del sello o la de «a los … días»). Si está vacía o no coincide, escríbela como `2026/12/04`. El lector no siempre lee los sellos: por eso casi todas salen para confirmar.
   El **valor ejecutado** se recalcula solo.
9. Pulsa **Enter** para aceptar y pasar a la siguiente. **Re Pág** vuelve a la anterior. Con la rueda del ratón haces zoom. Si dudas, pulsa **Abrir acta**.
10. Todo se guarda solo. Si te interrumpes, cierra y vuelve a abrir: sigue donde ibas.
11. Si un acta no cuadra (por ejemplo, dice ejecutado completo y a la vez un saldo), no la aceptes y revísala con jurídica.

## Parte D. Exportar, pegar en SIA y avisar

12. Pulsa **EXPORTAR PARA SIA**. Se abre `LIQUIDAR_<fecha>.xlsx`, solo con las actas confirmadas.
13. En la hoja **PARA SIA**, la columna **G** trae por cada contrato tres datos: **fecha**, **valor** (ya multiplicado por 100) y **carpeta** del acta. Copia el rango que dice la celda **I2**.
14. Abre **PEGADOR · Secuencial** y pulsa **CARGAR**. En SIA, en cada contrato que dice la columna E:
    - cursor en la **fecha de liquidación** y **Ctrl+Alt+V**;
    - cursor en el **valor ejecutado** y **Ctrl+Alt+V**;
    - abre la ventana de **subir soporte**, cursor en la casilla **Nombre**, **Ctrl+Alt+V** y **Enter**. Quedas en la carpeta del contrato: elige el acta y ábrela.
    En el primero comprueba que SIA muestre bien la fecha, el valor y el acta. Guarda la liquidación.
15. **Cuando termines de liquidar en SIA**, cierra el Prototipo y pulsa **YA LIQUIDÉ EN SIA**. Te muestra los contratos con su fecha y el cambio a **LIQUIDADO EN SIAO**. Si está bien, pulsa **SÍ, ESCRIBIR**. Esos contratos pasan a **pendientes de cerrar en SECOP**.
16. Anota la hora final.

## Parte E. Cerrar en SECOP y revisar lo que se pasó

17. Pulsa **REVISAR PROTOTIPO**. Se abre `REVISION_<fecha>.xlsx` con estas hojas:
    - **PENDIENTES SIA**: los que faltan por liquidar. Si alguno ya lo liquidaste antes, escribe **SÍ** en **YA ESTA LIQUIDADO EN SIA** y pon la **FECHA DEL ACTA** si está vacía (sin fecha no se marca).
    - **PENDIENTES SECOP**: tu lista para cerrar en SECOP. Cuando cierres uno, escribe **SÍ** en **YA CERRADO EN SECOP**.
    - **DIFERENCIAS**: lo que parece no cuadrar. Por ejemplo, contratos con informe final y acta que aún no dicen TERMINADO en ESTADO JURIDICO. Los renglones que dicen «(aviso)» son solo para que los mires y no se marcan.
    - **PONER AL DIA**: solo aparece si hay contratos con la ETAPA DE CIERRE vacía.
18. Escribe **SÍ** en la columna amarilla de lo que apruebes. Guarda y cierra el Excel y el Prototipo.
19. Pulsa **MARCAR LO APROBADO**. Te muestra los cambios. Si aceptas, los escribe con copia de respaldo antes. Al aprobar un cierre en SECOP pone **CERRADO EN SECOP** y **LIQUIDADO** en ESTADO PLATAFORMA.

---

## Si algo sale mal

- **«Cierra el Prototipo en Excel»:** ciérralo y vuelve a pulsar. El archivo `~$Prototipo 2026.xlsm` viejo no cuenta.
- **«No se puede saltar»:** LIQUIDAR solo avanza un paso. Primero LIQUIDADO EN SIAO y después CERRADO EN SECOP.
- **Quiero deshacer un marcado:** en `Prototipo clinica\Respaldo` está la copia de antes, con fecha y hora en el nombre (`Prototipo 2026_antes_LIQUIDAR_…`). Avísame y te digo cómo volver a ella. Cada cambio queda anotado en `MIMI-OS\salidas\liquidar\cambios_prototipo.csv`.
- **Un contrato no aparece para liquidar:** su ETAPA DE CIERRE no dice TERMINADO EN SIAO o no tiene acta con «Liq» en su carpeta.
- **El total no cuadra con el acta:** el informe de SIA está viejo. Descárgalo de nuevo (paso 3) y vuelve a pulsar BUSCAR Y LEER ACTAS.
- **«Falta Tesseract» o no lee nada:** avísame y se lo pido a Codex.

## Lo que LIQUIDAR no hace

No entra a SIA ni a SECOP, no sube el acta por ti y no decide cuando el acta tiene datos contradictorios. Eso lo haces tú.
