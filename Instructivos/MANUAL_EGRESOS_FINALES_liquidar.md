# Ya tengo egresos finales: cómo liquidarlos en SIA

Para Diego · LIQUIDAR 1.1.0 · 18 de diciembre de 2026

**Cuándo usar esta hoja:** cuando NOMBRES te deja egresos finales en la carpeta
`Contratos 2026\Egresos en proceso\2026\EN PROCESO\SIAO\FINAL`.

**Qué hace LIQUIDAR por ti:** busca solo el acta de liquidación de cada contrato, lee la fecha y el saldo, y te arma el Excel para pegar en SIA. Tú no buscas ni descargas actas.

**Antes de empezar:** anota la hora.

---

## Paso 1. Cargar los egresos finales en SIA

1. Carga en SIA, como siempre, los egresos que están en la carpeta **FINAL**.
2. Abre el Prototipo y escribe **TERMINADO** en la columna **ESTADO PLATAFORMA** de esos contratos.
3. Guarda el Prototipo y **ciérralo**.

## Paso 2. Descargar el informe de SIA

4. En SIA entra a **Informes y reportes** y descarga el **Informe de contratos extendido**.
5. Guárdalo en `Contratos 2026\Egresos en proceso\Informes SIA`, reemplazando el anterior.

Este informe le dice a LIQUIDAR el valor total de cada contrato.

## Paso 3. Abrir LIQUIDAR y leer las actas

6. Abre el **Centro Documental Pixel** desde la barra de tareas.
7. En la tarjeta **LIQUIDAR**, pulsa **ABRIR**. Arriba debe decir **LIQUIDAR 1.1.0 · Pendientes de SIA y SECOP**.
8. Pulsa **BUSCAR Y LEER ACTAS** y espera a que termine la barra.
9. Debajo vas a ver cuántos contratos hay **pendientes de liquidar en SIA**. Ahí deben estar los que acabas de marcar en TERMINADO.

> Si uno no aparece, casi siempre es porque en su carpeta `03_Ejecucion_y_Cuentas` no está el acta con «Liq» en el nombre. Guárdala ahí y vuelve a pulsar **BUSCAR Y LEER ACTAS**.

## Paso 4. Revisar cada acta en el visor

El visor te muestra un contrato a la vez. A la izquierda ves un pedazo del acta y a la derecha los datos.

10. Mira el **saldo pendiente por ejecutar** en el pedazo del acta:
    - si el acta dice 0 o CERO, deja **0**;
    - si dice otro valor (terminación anticipada), escríbelo.
11. Mira la **fecha del acta**, que casi siempre está en el sello:
    - si la casilla está vacía o la fecha no coincide, escríbela así: **2026/12/18**.
12. El **valor ejecutado** se calcula solo.
13. Pulsa **Enter** (o el botón **ACEPTAR Y SEGUIR**) para pasar al siguiente contrato.

Ayudas: **Re Pág** vuelve al anterior. Con la rueda del ratón agrandas el pedazo del acta. **Abrir acta** te muestra el PDF completo.
Si un acta tiene datos que no cuadran, no la aceptes y revísala con jurídica.

## Paso 5. Sacar el Excel para SIA

14. Pulsa **EXPORTAR PARA SIA**. Se abre un Excel llamado **LIQUIDAR_** con la fecha de hoy.
15. Ve a la hoja **PARA SIA**. La celda **I2** te dice qué copiar (por ejemplo: «Copia G2:G7 y pulsa CARGAR»).
16. Selecciona y copia ese rango de la columna **G**.

## Paso 6. Pegar en SIA con PEGADOR

17. En el Centro abre **PEGADOR · Secuencial** y pulsa **CARGAR**.
18. En SIA abre la liquidación del contrato que dice la columna **E** del Excel. Luego:
    - pon el cursor en la **fecha de liquidación** y pulsa **Ctrl+Alt+V**;
    - pon el cursor en el **valor ejecutado** y pulsa **Ctrl+Alt+V**.
19. **Solo en el primer contrato:** comprueba que SIA muestre bien la fecha y el valor.
20. Sube el acta como soporte y guarda la liquidación en SIA.
21. Repite los pasos 18 y 20 con el siguiente contrato, hasta terminar.

## Paso 7. Avisarle a LIQUIDAR que ya liquidaste

22. Asegúrate de que el **Prototipo esté cerrado**.
23. En LIQUIDAR pulsa **YA LIQUIDÉ EN SIA**.
24. Sale una ventana: «Se pondrá la fecha de liquidación a … contratos en el Prototipo», con la lista. Revisa que sean los que liquidaste y pulsa **SÍ, ESCRIBIR**.

LIQUIDAR guarda primero una copia de respaldo del Prototipo y después escribe la fecha del acta en la columna **FECHA APROBACION LIQUIDACION**. Desde ese momento esos contratos quedan como **pendientes de cerrar en SECOP**.

## Paso 8. Terminar

25. Vacía la carpeta **FINAL**, como siempre. Esos egresos ya están guardados en la carpeta de cada contrato.
26. Anota la hora final.

---

## Después: cerrar en SECOP

Cuando cierres esos contratos en SECOP, escribe tú **LIQUIDADO** en **ESTADO PLATAFORMA**. LIQUIDAR nunca escribe LIQUIDADO.
Para ver cuáles te faltan por cerrar, pulsa **REVISAR PROTOTIPO** y mira la hoja **PENDIENTES SECOP**.

## Si algo sale mal

- **Dice «Cierra el Prototipo en Excel y vuelve a pulsar»:** cierra el Prototipo y vuelve a pulsar el botón. Mientras esté abierto, no se escribe nada.
- **Un contrato no aparece para liquidar:** revisa tres cosas. Que diga TERMINADO en ESTADO PLATAFORMA, que no tenga ya fecha en FECHA APROBACION LIQUIDACION y que su acta esté en `03_Ejecucion_y_Cuentas` con «Liq» en el nombre.
- **El valor total no cuadra con el acta:** el informe de SIA está viejo. Repite el paso 2 y vuelve a pulsar **BUSCAR Y LEER ACTAS**.
