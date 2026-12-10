# 07 · Flujo de egresos: hoy, propuesto y lo que falta saber

Fecha: 2026-12-08 · Claude. Documento único de referencia para egresos. Reemplaza a las instrucciones sueltas.

## Autoanálisis (errores del 2026-12-08 y regla para no repetirlos)
1. Mandé cuatro paquetes seguidos (E03, E03 final, E03b, E03c) y pasos que cambiaban: confundió a Diego.
   Regla: un solo encargo por etapa y un solo instructivo final; los cambios intermedios no se envían.
2. Diseñé sin conocer pasos reales de la descarga en GIDI (límite de 20 documentos, descarga por persona
   CLAUDIAM / ANGIE, cómo se parte el PDF, dónde se guarda el Excel). Regla: antes de programar un paso,
   escribirlo aquí tal como Diego lo hace y confirmarlo con él.
3. Codex probó solo con datos ficticios y sin abrir la ventana real; el error de la lista desplegable
   (KeyError 'popdown') lo encontró Diego. Regla: todo encargo exige abrir la ventana real con
   `ejecutar.bat` y recorrer el flujo completo con datos de prueba, con captura, antes de informar.
4. Diego abrió el .exe viejo porque el cambio solo existía en el código. Regla: cada instructivo dice
   exactamente qué abrir y cómo reconocer la versión correcta.

## Flujo hoy (lo que Diego contó)
1. GIDI: revisa si hubo pagos (tiene 3 días hábiles). Descarga el Excel "Consulta de documentos".
2. Borra a mano las filas ya trabajadas (desde el último BUS, p. ej. 26-02433) y lo renombra «26-02411 a 26-02432».
3. Borra columnas A-D y pone el contrato en A con el Relacionador CDP.
4. Pega los conceptos (col. J) en ChatGPT: números de cuenta, nombres y rutas.
5. Descarga los PDF en GIDI: por persona (col. M «Creado Por»: CLAUDIAM o ANGIE), por rango de consecutivo
   (col. E), máximo 20 documentos por descarga. Parte cada PDF (normalmente 1 hoja por egreso).
6. Guarda en `Egresos en proceso\2026\EN PROCESO\Organizar`; crea carpetas de cuentas (Generador de estructura).
7. NOMBRES (solo para sacar rutas) → Proc_Egresos en Prototipo (links) → RUTAS: copia a Organizar\<cuenta> y
   mueve a 03_Ejecucion_y_Cuentas del expediente con el nombre final.
8. Marca pagos en SECOP; luego carga a SIA Observa y liquida (otro día).

## Flujo propuesto (E02 + E03 ya hechos; E04 por hacer)
1. NOMBRES, regla Egresos: muestra "Próximo egreso a buscar" (anotación propia; la 1.ª vez, el último BUS).
2. GIDI: descargar el Excel completo, sin tocarlo, en una carpeta fija (por confirmar: `Egresos en proceso\2026\GIDI`).
3. NOMBRES lee ese Excel y muestra el **plan de descarga**: por persona y de 20 en 20, con el rango exacto
   y el nombre con el que guardar cada descarga (p. ej. «01 CLAUDIAM 26-02433 a 26-02452.pdf»).  [E04]
4. Diego descarga cada tramo y lo guarda con ese nombre en la carpeta de trabajo.
5. NOMBRES parte cada descarga en una hoja por egreso, nombrada por su comprobante («26-02433.pdf»), solo si
   el número de hojas coincide con el tramo; si no, avisa y no la parte.  [E04, necesita confirmar punto P1]
6. NOMBRES propone nombre final + rutas por comprobante (ya no depende del orden). Contrato por CDP/RP
   (Prototipo + informe SIA). Excel para revisar; EJECUTAR; DESHACER disponible.  [E02/E03]
7. Al ejecutar, NOMBRES anota el último egreso trabajado y deja el aviso en `uLTIMO`.  [E03]
8. Pasos 7 y 8 de "hoy" siguen igual por ahora.

## Respuestas de Diego (2026-12-08)
- P1: cada descarga de rango es UN PDF con todos los egresos del rango. Hoy combina las descargas en orden
  de la columna E y luego divide; las hojas quedan 000001, 000002... (una por egreso).
- P2 y P4: se descarga todo, también anulados y pagos que no son de contratos, para no descuadrar; esos
  quedan sin nombre y los borra a mano.
- P3: acepta la carpeta fija `Egresos en proceso\2026\GIDI`.
- Encargo único resultante: `Encargos-Codex/E04` (incluye E03c).

## Preguntas que se hicieron
- P1. Cada descarga de GIDI ¿es un solo PDF con una hoja por egreso? ¿Hay egresos de 2 hojas?
- P2. Los comprobantes anulados (col. A = S) ¿salen en la descarga?
- P3. ¿Dónde guarda hoy el Excel de GIDI? ¿Sirve la carpeta fija `Egresos en proceso\2026\GIDI`?
- P4. Los pagos que no son de contratos (servicios públicos, etc.) ¿también los descarga o solo los de contratos?

## Estado del código
- E02 y E03 integrados por Codex en rama `e03-egresos-gidi` (sin commit, sin exe).
- E03c (arreglo lista desplegable) entregado como texto a Diego; pendiente su informe.
- Funciones del plan de descarga ya escritas y probadas en `Piloto-nombres/` (92 pruebas). E04 se arma cuando Diego responda P1-P4.

## Flujo definitivo acordado (2026-12-10, encargo E06)
1. NOMBRES (Centro Documental), regla Egresos: «Próximo egreso a buscar» y **1 PLAN DE DESCARGA**.
2. GIDI: bajar cada tramo y guardarlo como `1.pdf`, `2.pdf`... en Organizar. **2 PARTIR DESCARGAS**: una hoja por
   egreso («26-02457.pdf»); descargas a la Papelera. Si sobran hojas (egreso de 2 hojas), aviso y no parte.
3. **3 ESCANEAR y EXPORTAR**: Excel en orden de GIDI + hoja PARA SECOP (por cuenta E01..EFINAL y luego contrato,
   con LINK SECOP y LINK SIAO tomados de la hoja Contratos del Prototipo, solo lectura).
4. **4 IMPORTAR + VALIDAR y EJECUTAR** (anota el último egreso).
5. **ABRIR SECOP EN ENLACES**: ENLACES se abre con el lote cargado (`--archivo`).
6. **5 ORGANIZAR Y ARCHIVAR**: crea Organizar\<cuenta>, copia ahí cada PDF y mueve el original a
   `Documentos\Contratos 2026\<contrato>\03_Ejecucion_y_Cuentas` (misma ruta que Proc_Egresos col. O).
DESHACER revierte primero el paso 6 y luego el renombrado.
Primera tanda real (26-02433 a 26-02456, 2026-12-10): 24/24 correctos con 2.3.0-prueba.
