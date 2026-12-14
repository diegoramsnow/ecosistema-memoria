# Cómo liquidar en SIA con LIQUIDAR 1.0.1

Para Diego. Versión del 14 de diciembre de 2026.

**Qué hace LIQUIDAR:** busca los contratos que tienen acta de liquidación en su carpeta y que en tu Prototipo todavía no están LIQUIDADOS. Lee cada acta y te propone la **fecha del acta** y el **valor ejecutado** (total menos saldo pendiente). Tú confirmas en un visor y él te arma el Excel para pegar con PEGADOR. No entra a SIA, no usa IA ni internet, y **no modifica** tus actas, el Prototipo ni el informe.

**Antes de empezar:** anota la hora. Al final anótala otra vez (antes eran unos 30 minutos por cada 10 actas).

---

## Parte A. Preparar (3 minutos)

1. Revisa que cada contrato a liquidar tenga su acta en `Contratos 2026\<contrato>\03_Ejecucion_y_Cuentas`, con «Liq» en el nombre (por ejemplo `437-ActaLiq-Final.pdf`). Las que no estén ahí no aparecen.
2. En SIA Observa entra a **Informes y reportes** y descarga el **Informe de contratos extendido** de hoy. Guárdalo, encima del anterior, en:
   `Documentos\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Egresos en proceso\Informes SIA`
   Así LIQUIDAR conoce el valor inicial, las adiciones y lo liberado de cada contrato.

## Parte B. Leer las actas (2-3 minutos la primera vez)

3. Abre el **Centro Documental Pixel** desde la barra de tareas y pulsa **ABRIR** en **LIQUIDAR · Actas de liquidación**. El título debe decir **LIQUIDAR 1.0.1**.
4. Revisa las tres casillas (la ventana recuerda las de la última vez): carpeta de contratos, Prototipo 2026 e Informe SIA extendido.
5. Pulsa **BUSCAR Y LEER ACTAS**. Espera la barra (unos 3 segundos por acta la primera vez; las ya leídas salen al instante). Al final verás: «N actas pendientes · N listas · N para confirmar».

## Parte C. Confirmar en el visor (lo importante)

El visor te muestra un acta a la vez: a la izquierda, los recortes del acta (la fila del **saldo** y las partes donde va la **fecha**); a la derecha, los datos propuestos.

6. En cada acta mira dos cosas en el recorte:
   - **Saldo pendiente por ejecutar.** Si en el acta dice 0, CERO o -0-, deja 0. Si dice otro valor, escríbelo. Cuando la casilla está en **ámbar** es porque el lector no lo pudo leer: míralo siempre.
   - **Fecha del acta** (la de expedición, la del sello o la de «a los … días»). Si está vacía o no coincide, escríbela como `2026/12/04`.
   El **valor ejecutado** se recalcula solo: total menos saldo.
7. Pulsa **Enter** para aceptar y pasar a la siguiente. **Re Pág** vuelve a la anterior. Con la rueda del ratón haces zoom en el recorte. Si dudas, pulsa **Abrir acta** para ver el PDF completo.
8. La casilla **Solo los que hay que confirmar** te salta las que ya están en verde (LISTO).
9. Todo se guarda solo. Si te interrumpes, cierra y vuelve a abrir: sigue donde ibas.
10. **Ojo con las actas que no cuadran.** Ejemplo real: el acta del 437-2026 dice valor ejecutado 6.300.000 y a la vez saldo pendiente 2.100.000. Esas no las aceptes: déjalas sin confirmar y revísalas con jurídica antes de liquidar en SIA.

## Parte D. Exportar y pegar en SIA con PEGADOR

11. Pulsa **EXPORTAR PARA SIA**. Se abre el Excel `LIQUIDAR_<fecha>.xlsx` (queda en `MIMI-OS\salidas\liquidar`). Solo trae las actas confirmadas.
12. Mira la hoja **CONTROL**: contrato, fecha, total, saldo, ejecutado y notas. Si algo no te cuadra, vuelve al visor.
13. En la hoja **PARA SIA**, la columna **G** tiene los datos en el orden de pegado: fecha y valor del primer contrato, fecha y valor del segundo, y así. Las columnas **E** y **F** te dicen a qué contrato y campo corresponde cada celda. En **I2** está el rango que debes copiar (por ejemplo `G2:G11`).
14. Copia ese rango de G (sin el título).
15. Abre **PEGADOR · Secuencial** desde el Centro y pulsa **CARGAR**. Debe decir el doble de elementos que contratos.
16. En SIA abre la liquidación del contrato que dice la columna E:
    - pon el cursor en la **fecha de liquidación** y pulsa **Ctrl+Alt+V**;
    - pon el cursor en el **valor ejecutado** y pulsa **Ctrl+Alt+V** otra vez.
    El valor va con los dos decimales de SIA: 2.000.000 se pega como `200000000` y SIA lo muestra 2.000.000,00. **En el primer contrato comprueba que SIA muestre bien la fecha y el valor** antes de seguir.
17. Sigue con el siguiente contrato. Si un dato no entró y PEGADOR avanzó, pulsa **ANTERIOR** en PEGADOR y repite.
18. Sube el acta como soporte en SIA y actualiza tu Prototipo como siempre. Mientras un contrato no esté LIQUIDADO en el Prototipo, LIQUIDAR lo seguirá mostrando (las ya confirmadas aparecen en verde).
19. Anota la hora final.

---

## Si algo sale mal

- **«Falta Tesseract» o no lee nada:** el lector de texto no está instalado o se movió. Avísame y se lo pido a Codex.
- **Un contrato no aparece:** no tiene acta con «Liq» en el nombre dentro de `03_Ejecucion_y_Cuentas`, o ya está LIQUIDADO en el Prototipo.
- **El total no cuadra con el acta:** el informe de SIA está viejo (falta una adición). Descárgalo de nuevo (paso 2) y vuelve a pulsar BUSCAR Y LEER ACTAS.
- **Terminación anticipada:** LIQUIDAR compara el saldo del acta con lo liberado en SIA. Si no coinciden, te lo marca: revisa cuál vale.

## Lo que LIQUIDAR no hace

No entra a SIA, no sube el acta, no marca LIQUIDADO en el Prototipo y no decide cuando el acta tiene datos contradictorios. Eso lo haces tú.
