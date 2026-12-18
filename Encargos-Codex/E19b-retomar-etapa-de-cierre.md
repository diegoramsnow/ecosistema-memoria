# Encargo E19b para Codex · Terminar LIQUIDAR 1.2.0 (retomar el E19 cortado)

Autor: Claude · 2026-12-18. Motivo: Codex se quedó sin tokens a mitad del E19 (registro pegado por Diego). Iba en:
arreglo del separador de la lista desplegable (en este Excel las opciones se separan con punto y coma) y en recuperar
las dos confirmaciones reales de la sesión aislada. LIQUIDAR 1.2.0 ya estaba publicado en el Centro con ese defecto.
Actualizado 2026-12-18 18:30 UTC: ese día, a pedido de Diego, se agregaron al Prototipo real las hojas «Consulta»
(módulo modConsulta), «SIA_BASICO» y «ANTICIPADAS Y ADICIONES» (fórmulas que leen tbContratos, enlaces en O-R).

## Instrucciones para Diego
1. Mientras tanto, **no uses YA LIQUIDÉ EN SIA ni MARCAR LO APROBADO** en LIQUIDAR. Puedes usar BUSCAR Y LEER ACTAS,
   el visor y EXPORTAR PARA SIA.
2. Cuando Codex tenga tokens, cierra el Centro, Excel y el Prototipo.
3. Abre en Codex **el mismo chat donde iba el E19** (si no se puede, uno nuevo) y pega el bloque «ENCARGO E19b».
4. Cuando termine, pégame aquí su resumen.

```text
ENCARGO E19b · TERMINAR LIQUIDAR 1.2.0 (RETOMAR EL E19)

Te quedaste sin tokens a mitad del ENCARGO E19 (entrada_claude\liquidar\ENCARGO_E19.md). No empieces de cero:
1. ESTADO: revisa git status y git log de MIMI-OS (respaldo cf26403), salidas\liquidar, _cuarentena\E19 y
   _tmp_claude_no_usar\E19. Escribe en el informe qué quedó hecho, qué quedó a medias y qué está sin commit.
   OJO: el Prototipo REAL cambió desde tu respaldo de esta mañana. Por pedido de Diego se le agregaron las hojas
   «Consulta» (módulo modConsulta), «SIA_BASICO» y «ANTICIPADAS Y ADICIONES» (fórmulas que leen tbContratos,
   enlaces en las columnas O a R); sus respaldos están en Prototipo clinica\Respaldo (antes_CONSULTA, antes_E21b,
   antes_E21c, antes_E21d). Esos cambios son correctos: NO los deshagas ni los toques.
   - Parte del Prototipo ACTUAL: haz una copia nueva para todas las pruebas (no uses tus copias de esta mañana).
   - Comprueba que el Prototipo real no tenga la columna ETAPA DE CIERRE y anota su SHA-256 de ahora como punto de
     partida (Diego lo puede seguir usando; si cambia durante tu trabajo por uso de Diego, dilo en el informe).
2. LISTA DESPLEGABLE: termina el arreglo del separador. Toma el separador de listas de Excel
   (Application.International) en vez de suponerlo, crea la validación con los 3 valores y comprueba AL REABRIR el
   libro, en la ventana real de Excel, que el desplegable muestra 3 opciones separadas y en orden: TERMINADO EN SIAO ·
   LIQUIDADO EN SIAO · CERRADO EN SECOP. Captura. Prueba con tabla y sin tabla.
3. REPITE DESDE UNA COPIA LIMPIA del Prototipo actual los puntos a) a f) del paso 6 del E19 (columna nueva, PARA SIA
   con 3 datos y ruta que abre la carpeta, YA LIQUIDÉ EN SIA, CERRADO EN SECOP con PLATAFORMA LIQUIDADO, salto
   prohibido, etapa cambiada a mano, editor VBA y formulario de edición de Contratos sin guardar).
   Además, en esa copia, antes y después de crear la columna AL:
   - revisa las fórmulas de SIA_BASICO y ANTICIPADAS Y ADICIONES (que no usen número de columna fijo de tbContratos
     que se corra) y compara todos sus valores y enlaces: deben ser iguales;
   - abre la hoja Consulta, pulsa CONSULTAR con 3 contratos y LIMPIAR: debe funcionar (es normal que aparezca la
     casilla de la columna nueva);
   - lee el VBA de modConsulta y de esas hojas por si dependen del ancho de la tabla.
   Si algo de eso se rompería, DETENTE sin crear la columna y explícalo en el informe.
4. ESTADO REAL DE DIEGO: deja estado.json con sus confirmaciones reales (las dos que estabas recuperando), y
   cambios_prototipo.csv solo con sus filas reales (las de prueba van a _cuarentena\E19). Casilla Prototipo con la
   ruta real.
5. Recompila, publica en el Centro (tarjeta 1.2.0) y ábrelo desde el anclado: BUSCAR Y LEER ACTAS y REVISAR PROTOTIPO
   con el Prototipo real (solo lectura). Anota los números (antes: 49 SIA · 2 SECOP · 33 diferencias · 388 PONER AL
   DIA) y explica cualquier cambio.
6. SHA-256 del Prototipo real (desde el punto de partida del paso 1), actas e informe antes y después: iguales. Commit en main «E19: LIQUIDAR 1.2.0». Informe
   en ecosistema-informes\E19\INFORME_E19.md con capturas (incluye lo que ya hiciste antes del corte: revisión del
   VBA, los dos arreglos del verificador y los números).

Prohibido: modificar el Prototipo real, el informe de SIA o las actas; borrar archivos de Diego; subir datos a
internet o a git.

Al final del chat, en 8 líneas: lo que estaba a medias y cómo quedó; desplegable con 3 opciones al reabrir (sí/no);
Consulta, SIA_BASICO y ANTICIPADAS Y ADICIONES intactas con la columna nueva (sí/no);
pruebas a-f en copia limpia (sí/no); estado.json y CSV reales restaurados (sí/no); números reales; SHA real igual;
pruebas y commit.
```
