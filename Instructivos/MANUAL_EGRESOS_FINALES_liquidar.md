# Ya tengo egresos finales: cómo liquidarlos en SIA

Para Diego · LIQUIDAR 1.2.1 · 19 de diciembre de 2026

**Cuándo usar esta hoja:** cuando NOMBRES te deja egresos finales en la carpeta
`Contratos 2026\Egresos en proceso\2026\EN PROCESO\SIAO\FINAL`.

**Qué hace LIQUIDAR por ti:** busca solo el acta de liquidación de cada contrato, lee la fecha y el saldo, y te arma el Excel para pegar en SIA con la fecha, el valor y la carpeta del acta. Tú no buscas ni descargas actas.

**La columna ETAPA DE CIERRE** (la última de la hoja Contratos, después de Direccion) dice en qué va cada contrato:

1. **TERMINADO EN SIAO**: ya cargaste el egreso final. Falta liquidar en SIA.
2. **LIQUIDADO EN SIAO**: ya liquidaste en SIA. Falta cerrar en SECOP.
3. **CERRADO EN SECOP**: terminado del todo.

Siempre en ese orden. La puedes cambiar a mano con la flechita de la celda, o dejar que LIQUIDAR la cambie cuando tú le das el SÍ.

**Antes de empezar:** anota la hora.

---

## Paso 1. Cargar los egresos finales en SIA

1. Carga en SIA, como siempre, los egresos que están en la carpeta **FINAL**.
2. Abre el Prototipo. En esos contratos escribe **TERMINADO** en **ESTADO PLATAFORMA**, como siempre, y en la última columna, **ETAPA DE CIERRE**, elige **TERMINADO EN SIAO**.
3. Guarda el Prototipo y **ciérralo**.

## Paso 2. Descargar el informe de SIA

4. En SIA entra a **Informes y reportes** y descarga el **Informe de contratos extendido**.
5. Guárdalo en `Contratos 2026\Egresos en proceso\Informes SIA`, reemplazando el anterior.

Este informe le dice a LIQUIDAR el valor total de cada contrato.

## Paso 3. Abrir LIQUIDAR y leer las actas

6. Abre el **Centro Documental Pixel** desde la barra de tareas.
7. En la tarjeta **LIQUIDAR**, pulsa **ABRIR**. Arriba debe decir **LIQUIDAR 1.2.1**.
8. Pulsa **BUSCAR Y LEER ACTAS** y espera a que termine la barra.
9. Al lado del botón vas a ver cuántos contratos hay **pendientes de liquidar en SIA**. Ahí deben estar los que acabas de marcar.

> Si uno no aparece, casi siempre es porque en su carpeta `03_Ejecucion_y_Cuentas` no está el acta con «Liq» en el nombre. Guárdala ahí y vuelve a pulsar **BUSCAR Y LEER ACTAS**.

## Paso 4. Revisar cada acta en el visor

El visor te muestra un contrato a la vez. A la izquierda ves pedazos del acta y a la derecha los datos.

10. Mira el **saldo por ejecutar** en el **cuadro ESTADO FINANCIERO** (sale primero, completo):
    - si el acta dice 0 o CERO, o el renglón del saldo está en blanco, deja **0**;
    - si dice otro valor (terminación anticipada), escríbelo. Si trae centavos, escríbelos con coma: **2.007,51**.
    - Truco: valor ejecutado + valor de la presente acta + saldo siempre da el valor del contrato.
11. Mira la **fecha del acta**, que casi siempre está en el sello:
    - si la casilla está vacía o la fecha no coincide, escríbela así: **2026/12/18**.
12. El **valor ejecutado** se calcula solo.
13. Pulsa **Enter** (o el botón **ACEPTAR Y SEGUIR**) para pasar al siguiente contrato.

Ayudas: **Re Pág** vuelve al anterior. Con la rueda del ratón agrandas el pedazo del acta. **Abrir acta** te muestra el PDF completo.
Si un acta tiene datos que no cuadran, no la aceptes y revísala con jurídica.

## Paso 5. Sacar el Excel para SIA

14. Pulsa **EXPORTAR PARA SIA**. Se abre un Excel llamado **LIQUIDAR_** con la fecha de hoy.
15. En la hoja **PARA SIA**, la columna **G** trae, por cada contrato, tres datos seguidos: **fecha**, **valor** (ya multiplicado por 100) y **carpeta** del acta.
16. La celda **I2** te dice qué rango copiar (por ejemplo: «Copia G2:G7 y pulsa CARGAR»). Selecciónalo y cópialo.

## Paso 6. Pegar en SIA con PEGADOR

17. En el Centro abre **PEGADOR · Secuencial** y pulsa **CARGAR**.
18. En SIA abre la liquidación del contrato que dice la columna **E** del Excel. Luego, en este orden:
    - cursor en la **fecha de liquidación** y **Ctrl+Alt+V**;
    - cursor en el **valor ejecutado** y **Ctrl+Alt+V**;
    - pulsa el botón de SIA para **subir el soporte**. En la ventana que se abre, pon el cursor en la casilla **Nombre** (abajo), pulsa **Ctrl+Alt+V** y **Enter**. Quedas dentro de la carpeta del contrato: elige el acta (la que tiene «Liq» en el nombre) y ábrela.
19. **Solo en el primer contrato:** comprueba que SIA muestre bien la fecha, el valor y el acta.
20. Guarda la liquidación en SIA.
21. Repite los pasos 18 y 20 con el siguiente contrato, hasta terminar.

## Paso 7. Avisarle a LIQUIDAR que ya liquidaste

22. Asegúrate de que el **Prototipo esté cerrado**.
23. En LIQUIDAR pulsa **YA LIQUIDÉ EN SIA**.
24. Sale una ventana con la lista de contratos y los cambios: la fecha del acta en **FECHA APROBACION LIQUIDACION** y **LIQUIDADO EN SIAO** en **ETAPA DE CIERRE**. Revisa que sean los que liquidaste y pulsa **SÍ, ESCRIBIR**.

LIQUIDAR guarda primero una copia de respaldo del Prototipo y después escribe. Desde ese momento esos contratos quedan como **pendientes de cerrar en SECOP**.

## Paso 8. Terminar

25. Vacía la carpeta **FINAL**, como siempre. Esos egresos ya están guardados en la carpeta de cada contrato.
26. Anota la hora final.

---

## Después: cerrar en SECOP

1. Cuando quieras ver cuáles te faltan, cierra el Prototipo y pulsa **REVISAR PROTOTIPO**. Se abre un Excel **REVISION_**. Mira la hoja **PENDIENTES SECOP**.
2. Cierra en SECOP esos contratos, como siempre.
3. En esa hoja escribe **SÍ** en la columna amarilla **YA CERRADO EN SECOP** de los que cerraste. Guarda y cierra el Excel.
4. Con el Prototipo cerrado, pulsa **MARCAR LO APROBADO**, revisa la lista y pulsa **SÍ, ESCRIBIR**. LIQUIDAR pone **CERRADO EN SECOP** en ETAPA DE CIERRE y **LIQUIDADO** en ESTADO PLATAFORMA.

Si prefieres hacerlo a mano, en el Prototipo elige **CERRADO EN SECOP** en ETAPA DE CIERRE y escribe **LIQUIDADO** en ESTADO PLATAFORMA.

## Si algo sale mal

- **Dice «Cierra el Prototipo en Excel y vuelve a pulsar»:** cierra el Prototipo y vuelve a pulsar el botón. Mientras esté abierto, no se escribe nada.
- **Dice que no se puede saltar una etapa:** LIQUIDAR solo avanza un paso a la vez. Un contrato en TERMINADO EN SIAO no puede pasar directo a CERRADO EN SECOP: primero debe quedar LIQUIDADO EN SIAO.
- **Un contrato no aparece para liquidar:** revisa dos cosas. Que su ETAPA DE CIERRE diga TERMINADO EN SIAO, y que su acta esté en `03_Ejecucion_y_Cuentas` con «Liq» en el nombre.
- **El valor total no cuadra con el acta:** el informe de SIA está viejo. Repite el paso 2 y vuelve a pulsar **BUSCAR Y LEER ACTAS**.
