# Encargo E15 para Codex · NOMBRES 2.4.0: contratos nuevos e informes de punta a punta

Autor: Claude · 2026-12-14 · Aprobado por Diego (D-20, D-21; hilo «Aplicar NOMBRES a contratos e informes»).
Núcleo programado y medido por Claude con los expedientes reales (Evidencias/28, 102 pruebas).

## Instrucciones para Diego
1. Descarga `entrada_E15.zip` (adjunto en el chat) y descomprímelo dentro de
   `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Debe quedar la carpeta `entrada_claude\E15`.
2. Conecta el disco Diegoneitor (D:).
3. Cierra el Centro, NOMBRES y Excel. En Codex pega el bloque que empieza con «ENCARGO E15» y envíalo.
4. Cuando termine, escribe aquí «E15 listo».

```text
ENCARGO E15 · NOMBRES 2.4.0: LISTAS PARA PEGADOR, COMPRIMIR Y ARCHIVAR CONTRATOS E INFORMES

Contexto: Claude actualizó el núcleo de reglas de NOMBRES (entrada_claude\E15\reglas_documentales y
entrada_claude\E15\pruebas). Léelo entero, sobre todo archivar.py. Tu trabajo: integrarlo en NOMBRES (apps\nombres),
hacer las ventanas, probarlas de verdad desde el Centro y publicar NOMBRES 2.4.0. No cambies las reglas; si hallas un
error, corrígelo con una prueba nueva y explícalo. Lee AGENTS.md de MIMI-OS. Diego autorizó descargar herramientas
gratuitas. Sin IA y sin internet en el programa. Informe en
C:\Users\ASUS\Documents\Codex\ecosistema-informes\E15\INFORME_E15.md con capturas.

Cómo trabaja Diego (no lo cambies): CONTRATOS: descarga de SECOP y nombra cada PDF al guardarlo con PEGADOR
secuencial («001 Contrato», «001 RP»…), en una carpeta cualquiera dentro de Descargas; divide la etapa precontractual
nombrando con otra lista (CDP, luego estudios previos; en CP además invitación, oferta, evaluación, selección);
revisa firmas; comprime; carga en SIA; hace la carga masiva del Prototipo (crea las carpetas del contrato) y al final
archiva. INFORMES: descarga los aprobados a «Informes ultimos\<número de cuenta>» (FINAL aparte), NOMBRES escanea y
nombra, revisa firmas y peso, carga en SIA con ENLACES y al final archiva a 03_Ejecucion_y_Cuentas.

1. RESPALDO: commit limpio en MIMI-OS; copia de apps\nombres y del exe publicado de NOMBRES en
   Documents\Codex\_cuarentena\E15\.
2. NÚCLEO: reemplaza apps\nombres\src\reglas_documentales por el de entrada_claude\E15 conservando lo que Codex haya
   agregado antes (gidi.py, nombres_egreso.py: compara y conserva). Copia pruebas\test_archivar.py y
   pruebas\test_reglas.py. Todas las pruebas del módulo deben pasar. Cambios de regla ya aprobados por Diego:
   informes sin año («430-InformeAct-05.pdf», «_Parte1»); «Designación de supervisor» con tilde.
3. LISTAS PARA PEGADOR (pestaña o panel nuevo en NOMBRES, estilo pastel pixel actual):
   - Caja «Números de contrato» donde Diego pega una columna copiada de Excel (núcleo: leer_numeros). Muestra
     «N contratos · N no reconocidos · N repetidos» y lista los no reconocidos.
   - Un botón por lista: CONTRATO, DESIGNACIÓN, ACTA DE INICIO, RP, ETAPA PRECONTRACTUAL y DIVIDIR ETAPA (patrón
     directo PATRON_DIRECTO y CP PATRON_CP, alternando por contrato). Cada botón copia la lista al portapapeles
     (texto_para_portapapeles) y muestra «Copiada: N líneas. Cárgala en PEGADOR». Revisa el código de PEGADOR
     (apps\pegador) y confirma que carga ese texto como columna; si no, ajusta el formato y explícalo.
   - Los patrones de DIVIDIR ETAPA se pueden cambiar en la ventana (lista de tipos editable, se recuerda) sin tocar
     código: Diego aún no confirmó el orden de los CP.
4. COMPRIMIR (opcional; aviso visible en la ventana: «Úsalo después de revisar firmas»):
   - Instala Ghostscript 64 bits para Windows (Artifex, gratuito) y búscalo en su ruta normal; si falta, aviso claro.
   - Botón COMPRIMIR CARPETA: elige carpeta; toma los PDF que pasan de la meta (necesita_comprimir). Para cada uno
     prueba los PERFILES en orden sobre copias temporales (argumentos_ghostscript) y decide con decidir().
   - Muestra una tabla: archivo, KB antes, KB después, perfil, decisión (USAR / DIVIDIR / CONSERVAR) y botón APLICAR.
     USAR: el comprimido reemplaza al archivo con el mismo nombre y el original va a la Papelera de Windows (usa
     papelera_windows.py, nunca borrado permanente). DIVIDIR: parte por páginas en partes iguales
     (partes_necesarias, nombre_parte «…_Parte1.pdf»), comprime cada parte y manda el original a la Papelera; si una
     parte sigue pasando de 4.000 KB, no aplica nada a ese archivo y lo marca «hacer a mano en Adobe».
   - En segundo plano con barra de progreso; nunca toca archivos fuera de la carpeta elegida.
5. ARCHIVAR (reemplaza Proc_Egresos + RUTAS para contratos e informes; reutiliza la mecánica de ORGANIZAR Y ARCHIVAR
   de egresos: diario, deshacer, movimiento exclusivo, sin sobrescribir):
   - Selector «Año de los contratos: 2026 / 2027» con raíces C:\Users\ASUS\Documents\Contratos 2026 y
     C:\Users\ASUS\Documents\Contratos 2027 (si no existe, aviso). Índice con indice_varios.
   - ARCHIVAR CONTRATOS: elige la carpeta de trabajo (recorre subcarpetas); plan con plan_archivar_contratos
     (existentes = nombres de archivos ya en la carpeta destino). ARCHIVAR INFORMES: elige la carpeta (Informes
     ultimos); cada PDF lleva como grupo el nombre de su carpeta de cuenta (1, 2…, FINAL); plan con
     plan_archivar_informes. Un PDF suelto en la raíz, sin carpeta de cuenta, queda REVISAR.
   - Antes de mover, VISTA PREVIA en la ventana y en Excel (salidas\nombres\ARCHIVAR_<fecha>.xlsx): origen, nombre
     final, destino, estado y motivo; REVISAR en ámbar; hoja AVISOS con los documentos que faltan por contrato.
     Contador «N listos · N para revisar · N omitidos». Botón MOVER LOS LISTOS: renombra y mueve solo los OK; los
     REVISAR y OMITIR no se tocan (Diego los hace a mano). Botón DESHACER el último archivo.
   - INFORMES · ENLACES SIA: en la vista previa de informes agrega hoja PARA SIA ordenada por contrato y cuenta con el
     enlace LINK SIAO del Prototipo (como hace egresos con leer_enlaces_prototipo) y el botón ABRIR SIA EN ENLACES.
   - Aviso de PDF abierto (pdf_bloqueado.py) antes de comprimir o mover. Si el Excel no abre, avisar sin fallar.
   - Al terminar, ofrece borrar carpetas vacías de la carpeta de trabajo (solo vacías, a la Papelera).
6. VERSIÓN VISIBLE: título «NOMBRES 2.4.0». Compila el exe, publícalo en el Centro (misma tarjeta) y comprueba que el
   Centro anclado en la barra abre la 2.4.0.
7. RESPALDO EN D:: en D:\Respaldo-Diego\ACTUALIZAR RESPALDO.bat agrega la copia Documents\Contratos 2027 ->
   D:\Respaldo-Diego\Contratos 2027 solo si la carpeta existe (mismas opciones, sin /MIR, nunca borra). Ejecútalo una
   vez y anota el resultado.
8. PRUEBA REAL (obligatoria), abriendo NOMBRES desde el Centro anclado, sin mover nada de los expedientes:
   a) LISTAS: pega 001-2026, 002-2026, CP-TC-033-2026 y copia cada lista; pégala en el Bloc de notas (captura).
   b) COMPRIMIR: copia a Documents\Codex\_prueba_E15\comprimir 3 PDF de Contratos 2026 de más de 3.500 KB (por
      ejemplo de 03_Ejecucion_y_Cuentas); comprime la copia; abre antes y después la página de firmas y deja captura
      de ambas (las firmas deben verse igual de claras). Anota KB antes y después.
   c) ARCHIVAR: arma Documents\Codex\_prueba_E15\raiz_contratos con 3 carpetas falsas de expediente (01, 02, 03) y una
      carpeta de trabajo con copias de PDF reales renombradas a nombres de contrato e informe, incluidos casos raros:
      «2.001 INFORME DE ACTIVIDADES.pdf» en la carpeta «5», un informe con otro número en el nombre, un PDF sin
      número, dos que darían el mismo nombre y uno que ya existe en el destino. Elige esa raíz (solo en la prueba),
      mira la vista previa, mueve, deshaz y vuelve a mover. Capturas de cada paso.
   d) Comprueba con SHA-256 antes y después que no cambió nada en Contratos 2026 ni en Informes ultimos.
   Al terminar borra Documents\Codex\_prueba_E15 enviándola a la Papelera.
9. Commit en MIMI-OS main «E15: NOMBRES 2.4.0 contratos e informes», etiqueta nombres-v2.4.0, sin resultados ni
   copias de PDF. Actualiza README de NOMBRES, 02_CURRENT_STATE.md, 11_WORKING_MEMORY.md y 10_SESSION_LOG.md.

Prohibido: mover, renombrar o comprimir archivos reales de Diego (solo copias en _prueba_E15); borrar sin Papelera;
modificar el Prototipo; cambiar otras tarjetas del Centro; subir PDF o datos a internet o a git.

Al final del chat, en 7 líneas: NOMBRES 2.4.0 visible desde el Centro anclado (sí/no), listas copiadas y cargables en
PEGADOR (sí/no), Ghostscript instalado y KB antes/después de las 3 copias, firmas legibles tras comprimir (sí/no),
archivar con vista previa, mover y deshacer probado (sí/no), .bat con Contratos 2027 (sí/no), pruebas (número y
resultado) y commit (sí/no).
```
