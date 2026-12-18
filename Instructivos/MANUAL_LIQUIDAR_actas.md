# Cómo liquidar en SIA con LIQUIDAR 1.1.0

Para Diego. Versión del 18 de diciembre de 2026.

**Qué hace LIQUIDAR:** te dice qué contratos están pendientes de liquidar en SIA y cuáles están pendientes de cerrar en SECOP. Lee el acta de liquidación de la carpeta de cada contrato y te propone la **fecha del acta** y el **valor ejecutado** (total menos saldo pendiente). Tú confirmas en un visor y él te arma el Excel para pegar con PEGADOR. Cuando ya liquidaste, escribe la fecha en tu Prototipo. También te avisa de los estados que se te pasaron.

No entra a SIA ni a SECOP, no usa IA ni internet y no toca tus actas. En el Prototipo solo escribe lo que tú apruebes, siempre con una copia de respaldo antes, y **nunca pone LIQUIDADO**: eso lo sigues poniendo tú al cerrar en SECOP.

**Cómo se lee el Prototipo ahora**

| ESTADO PLATAFORMA | FECHA APROBACION LIQUIDACION | Quiere decir |
|---|---|---|
| TERMINADO | vacía | Ya cargaste el egreso final. **Falta liquidar en SIA.** |
| TERMINADO | con fecha | Ya liquidaste en SIA. **Falta cerrar en SECOP.** |
| LIQUIDADO | cualquiera | Ya cerraste en SECOP. Sale de las listas. |

**Antes de empezar:** anota la hora. Al final anótala otra vez (antes eran unos 30 minutos por cada 10 actas).

---

## La primera vez: los 49 que ya estaban en TERMINADO

Hoy hay 49 contratos en TERMINADO sin fecha. Algunos puede que ya los hayas liquidado en SIA. Para ponerlos al día:

1. En LIQUIDAR pulsa **BUSCAR Y LEER ACTAS** y luego **REVISAR PROTOTIPO**. Se abre un Excel.
2. En la hoja **PENDIENTES SIA**, escribe **SÍ** en la columna amarilla **YA ESTA LIQUIDADO EN SIA** de los que ya liquidaste. Esos necesitan la **FECHA DEL ACTA**: si está vacía, escríbela (por ejemplo `2026/12/04`) o confírmala antes en el visor.
3. Guarda y cierra ese Excel, cierra también el Prototipo y pulsa **MARCAR LO APROBADO** (ver Parte E).

No tienes que hacerlos todos de una vez. Los que no marques siguen en la lista.

## Parte A. Preparar (3 minutos)

1. Carga en SIA los egresos finales de la carpeta `EN PROCESO\SIAO\FINAL` y pon **TERMINADO** en ESTADO PLATAFORMA, como siempre.
2. Revisa que cada contrato tenga su acta en `Contratos 2026\<contrato>\03_Ejecucion_y_Cuentas`, con «Liq» en el nombre (por ejemplo `437-ActaLiq-Final.pdf`).
3. En SIA Observa descarga el **Informe de contratos extendido** de hoy y guárdalo encima del anterior en:
   `Documentos\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Egresos en proceso\Informes SIA`
   De ahí LIQUIDAR toma el valor inicial y las adiciones de cada contrato.

## Parte B. Leer las actas

4. Abre el **Centro Documental Pixel** desde la barra de tareas y pulsa **ABRIR** en **LIQUIDAR**. El título debe decir **LIQUIDAR 1.1.0**.
5. Revisa las tres casillas: carpeta de contratos, Prototipo 2026 e Informe SIA extendido.
6. Pulsa **BUSCAR Y LEER ACTAS**. Al final verás algo como: «49 pendientes de liquidar en SIA · 0 listas · 49 para confirmar · 0 pendientes de cerrar en SECOP · 25 diferencias».

## Parte C. Confirmar en el visor (lo importante)

El visor recorre solo los pendientes de liquidar. A la izquierda ves los recortes del acta (la fila del **saldo** y las partes donde va la **fecha**). A la derecha ves los datos propuestos.

7. En cada acta mira dos cosas:
   - **Saldo pendiente por ejecutar.** Si el acta dice 0, CERO o -0-, deja 0. Si dice otro valor (terminación anticipada), escríbelo. Ese es el valor que se libera. Lo liberado del informe de SIA ya no se usa.
   - **Fecha del acta** (la del sello o la de «a los … días»). Si está vacía o no coincide, escríbela como `2026/12/04`. Muchas actas traen sello y el lector no siempre lo lee: por eso casi todas salen para confirmar.
   El **valor ejecutado** se recalcula solo.
8. Pulsa **Enter** para aceptar y pasar a la siguiente. **Re Pág** vuelve a la anterior. Con la rueda del ratón haces zoom. Si dudas, pulsa **Abrir acta**.
9. Todo se guarda solo. Si te interrumpes, cierra y vuelve a abrir: sigue donde ibas.
10. Si un acta no cuadra (como la del 437-2026, que dice ejecutado completo y a la vez saldo de 2.100.000), no la aceptes y revísala con jurídica.

## Parte D. Exportar, pegar en SIA y marcar

11. Pulsa **EXPORTAR PARA SIA**. Se abre `LIQUIDAR_<fecha>.xlsx` (en `MIMI-OS\salidas\liquidar`), solo con las actas confirmadas.
12. Mira la hoja **CONTROL**. En la hoja **PARA SIA**, copia el rango de la columna **G** que dice la celda **I2** (sin el título).
13. Abre **PEGADOR · Secuencial** y pulsa **CARGAR**. En SIA, en cada contrato que dice la columna E: cursor en la **fecha de liquidación**, **Ctrl+Alt+V**; cursor en el **valor ejecutado**, **Ctrl+Alt+V**. En el primero comprueba que SIA muestre bien la fecha y el valor. Sube el acta como soporte.
14. **Cuando termines de liquidar en SIA**, cierra el Prototipo y pulsa **YA LIQUIDÉ EN SIA**. Te muestra la lista de contratos y fechas de la última exportación. Si está bien, acepta. El programa guarda primero una copia en `Prototipo clinica\Respaldo` y escribe la fecha del acta en FECHA APROBACION LIQUIDACION. Esos contratos pasan solos a **pendientes de cerrar en SECOP**.
    Si el Prototipo está abierto, te dirá «Cierra el Prototipo en Excel y vuelve a pulsar». No escribe nada hasta que lo cierres.
15. Anota la hora final.

## Parte E. Revisar el Prototipo y corregir lo que se pasó

16. Pulsa **REVISAR PROTOTIPO**. Se abre `REVISION_<fecha>.xlsx` con tres hojas:
    - **PENDIENTES SIA**: los TERMINADO sin fecha.
    - **PENDIENTES SECOP**: los ya liquidados en SIA que te falta cerrar en SECOP. Es tu lista para cerrar contratos.
    - **DIFERENCIAS**: lo que parece no cuadrar. Por ejemplo, contratos con informe final y acta que aún no dicen TERMINADO en ESTADO JURIDICO, o con egreso final en su carpeta que aún dicen RENDIDO. Los renglones que dicen «(aviso)» son solo para que los mires y no se pueden marcar.
17. Escribe **SÍ** en la columna amarilla de lo que apruebes. En ESTADO PLATAFORMA apruébalo solo si ya cargaste el egreso final en SIA.
18. Guarda y cierra el Excel de revisión y el Prototipo. Pulsa **MARCAR LO APROBADO**: te propone el REVISION más reciente (o **Elegir…** otro), te muestra los cambios y los avisos, y si aceptas los escribe, con copia de respaldo antes.
19. **Cuando cierres en SECOP**, pon tú LIQUIDADO en ESTADO PLATAFORMA, como siempre.

---

## Si algo sale mal

- **«Cierra el Prototipo en Excel»:** ciérralo y vuelve a pulsar. El archivo `~$Prototipo 2026.xlsm` viejo no cuenta.
- **Quiero deshacer un marcado:** en `Prototipo clinica\Respaldo` está la copia de antes, con fecha y hora en el nombre (`Prototipo 2026_antes_LIQUIDAR_…`). Avísame y te digo cómo volver a ella. El registro de cada cambio está en `MIMI-OS\salidas\liquidar\cambios_prototipo.csv`. Las 4 primeras filas son de la prueba de Codex sobre una copia: no tocaron tu Prototipo.
- **Un contrato no aparece para liquidar:** no está en TERMINADO, ya tiene fecha o no tiene acta con «Liq» en su carpeta (en ese caso sale como aviso en DIFERENCIAS).
- **El total no cuadra con el acta:** el informe de SIA está viejo. Descárgalo de nuevo (paso 3) y vuelve a pulsar BUSCAR Y LEER ACTAS.
- **«Falta Tesseract» o no lee nada:** avísame y se lo pido a Codex.

## Lo que LIQUIDAR no hace

No entra a SIA ni a SECOP, no sube el acta, no pone LIQUIDADO y no decide cuando el acta tiene datos contradictorios. Eso lo haces tú.
