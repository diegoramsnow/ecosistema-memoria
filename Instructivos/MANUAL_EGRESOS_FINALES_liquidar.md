# Cuando ya tienes egresos finales: de cargar a liquidar en SIA

Para Diego. LIQUIDAR 1.1.0. Versión del 18 de diciembre de 2026.

Úsalo cada vez que NOMBRES te deja egresos finales en
`Contratos 2026\Egresos en proceso\2026\EN PROCESO\SIAO\FINAL`.

**Anota la hora al empezar y al terminar.**

---

## 1. Cargar los egresos finales en SIA (como siempre)

1. Carga en SIA cada egreso de la carpeta **FINAL**.
2. En el Prototipo, pon **TERMINADO** en **ESTADO PLATAFORMA** de esos contratos.
3. **Guarda y cierra el Prototipo.**

## 2. Tener el acta y el informe de SIA

4. No tienes que buscar las actas: LIQUIDAR las encuentra solo en la carpeta de cada contrato (`03_Ejecucion_y_Cuentas`, con «Liq» en el nombre, como ya las guardas). Si a un contrato le falta el acta, no aparece en la lista para liquidar.
5. En SIA, en **Informes y reportes**, descarga el **Informe de contratos extendido** de hoy y guárdalo encima del anterior en `Contratos 2026\Egresos en proceso\Informes SIA`.

## 3. Leer las actas con LIQUIDAR

6. Abre el **Centro Documental Pixel** y pulsa **ABRIR** en **LIQUIDAR**. El título debe decir **LIQUIDAR 1.1.0**.
7. Pulsa **BUSCAR Y LEER ACTAS**. Tus contratos nuevos aparecen como **pendientes de liquidar en SIA**.

## 4. Confirmar en el visor

8. En cada acta mira el recorte y revisa:
   - **Saldo pendiente por ejecutar:** si dice 0 o CERO, deja 0. Si dice otro valor (terminación anticipada), escríbelo.
   - **Fecha del acta:** la del sello. Si está vacía o no coincide, escríbela así: `2026/12/18`.
9. Pulsa **Enter** para aceptar y pasar a la siguiente. Si el acta no cuadra, no la aceptes y revísala con jurídica.

## 5. Exportar y pegar en SIA

10. Pulsa **EXPORTAR PARA SIA**. Se abre el Excel `LIQUIDAR_<fecha>.xlsx`.
11. En la hoja **PARA SIA**, copia el rango de la columna **G** que dice la celda **I2**.
12. Abre **PEGADOR · Secuencial** y pulsa **CARGAR**.
13. En SIA abre la liquidación de cada contrato que dice la columna **E**:
    - cursor en **fecha de liquidación** y **Ctrl+Alt+V**;
    - cursor en **valor ejecutado** y **Ctrl+Alt+V**.
    En el primer contrato comprueba que la fecha y el valor se vean bien.
14. Sube el acta como soporte.

## 6. Marcar que ya liquidaste

15. Comprueba que el **Prototipo esté cerrado**.
16. En LIQUIDAR pulsa **YA LIQUIDÉ EN SIA**. Revisa la lista de contratos y fechas, y acepta.
    El programa guarda una copia de respaldo y escribe la fecha del acta en el Prototipo. Esos contratos pasan a **pendientes de cerrar en SECOP**.
17. Vacía la carpeta **FINAL**, como siempre (esos egresos ya están en el expediente de cada contrato).
18. Anota la hora final.

---

**Después, cuando cierres en SECOP:** pon tú **LIQUIDADO** en ESTADO PLATAFORMA. Para ver la lista de los que te faltan por cerrar, pulsa **REVISAR PROTOTIPO** y mira la hoja **PENDIENTES SECOP**.

**Si te dice «Cierra el Prototipo en Excel»:** ciérralo y vuelve a pulsar. No se escribe nada mientras esté abierto.

**Si un contrato no aparece:** revisa que diga TERMINADO en ESTADO PLATAFORMA, que no tenga ya fecha de liquidación y que su acta tenga «Liq» en el nombre.
