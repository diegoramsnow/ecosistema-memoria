# Encargo E04 para Codex · Egresos de punta a punta en NOMBRES (incluye E03c)

Autor: Claude. Aprobado por Diego el 2026-12-08. Referencia del proceso: repo ecosistema-memoria,
`Evidencias/07-flujo-egresos.md`. Material: esta carpeta `MIMI-OS\entrada_claude`
(`reglas_documentales` con plan de descarga; `pruebas/test_gidi.py`; 92 pruebas en verde).

## Regla obligatoria de este encargo
Antes de informar, abrir NOMBRES de verdad con `apps\nombres\ejecutar.bat` y recorrer el flujo completo
de la sección "Prueba real en ventana" con datos ficticios, con capturas. Si algo falla en la ventana,
corregirlo antes de informar. No basta con pytest.

## Cómo trabaja Diego (confirmado)
- GIDI deja descargar PDF por persona (columna «Creado Por»: CLAUDIAM, ANGIE) y por rango de
  consecutivo (columna «Documento»), máximo 20 documentos por descarga. Cada descarga es UN PDF con
  todos los egresos del rango, normalmente una hoja por egreso.
- Se descargan todos, también anulados y pagos que no son de contratos (para no descuadrar).
  Los que no son de contratos quedan sin nombre y Diego los borra luego a mano.

## Pasos
0. Leer `AGENTS.md`. Respaldo en `docs\archive\respaldo_nombres_antes_E04\`. Seguir en la rama
   `e03-egresos-gidi`. Sin commit ni .exe.
1. **E03c (si no está hecho):** al elegir Egresos en el Combobox salía `KeyError: 'popdown'` en
   `componentes_industrial._draw` → `focus_get()`. Proteger todo `focus_get` de NOMBRES con
   `try/except (KeyError, tk.TclError)` y diferir el trace de `regla_documental_var` con `after_idle`.
2. **No reemplazar** `apps\nombres\src\reglas_documentales\gidi.py`: Codex ya lo mejoró en E03/E03b
   (registro atómico, `EncabezadoGidiInvalido`, `es_informe_sia`, etc.) y esos cambios se conservan.
   Incorporar a mano desde `entrada_claude\reglas_documentales\gidi.py` solo lo nuevo:
   el campo `FilaGidi.creado_por`, la lectura de la columna «Creado Por» en `leer_gidi`, y la sección
   completa "Plan de descarga de GIDI" (`Tramo`, `plan_descarga`, `tramo_de_archivo`, `nombres_por_pagina`,
   `comprobante_de_pdf`), más sus exportaciones en `__init__.py`. `nucleo.py` no cambia.
   Copiar las pruebas nuevas de `entrada_claude\pruebas\test_gidi.py` (`test_plan_descarga_por_persona_de_20_en_20`
   y `test_descarga_y_paginas`) a la prueba del módulo. Informar el diff aplicado.
3. **Carpeta fija del Excel de GIDI:** `...\Contratos 2026\Egresos en proceso\2026\GIDI` (crearla vacía si
   no existe). NOMBRES usa por defecto el .xlsx más reciente de ahí (misma idea que `informe_sia_mas_reciente`;
   escribir la función equivalente en `propuestas_documentales.py` o junto a la interfaz). Se puede
   cambiar en RUTAS GIDI.
4. **Botón PLAN DE DESCARGA** (visible en el recuadro de Egresos, junto a COPIAR): lee el GIDI más
   reciente, toma las filas nuevas desde el punto de partida (E03) y muestra una ventana con una fila por
   tramo de `plan_descarga(filas_nuevas)`: orden, persona, desde, hasta, cantidad y nombre de archivo.
   Cada fila con botones COPIAR DESDE, COPIAR HASTA y COPIAR NOMBRE. Además guarda
   `PLAN DE DESCARGA.txt` en la carpeta de trabajo elegida (Organizar o la que esté escaneada).
5. **Botón PARTIR DESCARGAS:** en la carpeta de trabajo busca los PDF cuyo nombre reconoce
   `tramo_de_archivo`. Para cada uno: contar hojas; `nombres_por_pagina(tramo, hojas)`; si hay aviso, no
   partir y mostrarlo; si no, escribir una hoja por archivo con el nombre «26-02433.pdf» (sin
   sobrescribir: si ya existe, aviso y no se parte ese tramo) y mover la descarga original a
   `_descargas_originales\` dentro de la misma carpeta (no borrar nada). Usar `pypdf` (licencia BSD;
   agregarlo a requirements del módulo y al .venv). Mostrar resumen: tramos partidos, hojas creadas, avisos.
6. **Exportar con Egresos:** si los PDF de la carpeta se llaman como un comprobante («26-02433.pdf»),
   emparejar cada PDF con su fila de GIDI por comprobante (ya no por orden) usando `comprobante_de_pdf`.
   Si ningún PDF tiene ese formato, mantener el modo de E02/E03 por orden natural (Diego aún puede
   hacerlo como antes, con 000001, 000002...). PDF de comprobantes que no están en el GIDI: REVISAR.
   El resto (contrato por CDP/RP, SIA, anotación, CONTROL, CUENTAS) igual que E03.
7. Pruebas automáticas nuevas con archivos temporales (incluir PDF ficticios creados con pypdf):
   plan con dos personas y más de 20; partir con hojas correctas, con hojas de más, con destino ya
   existente; exportar por comprobante; modo antiguo por orden sigue funcionando.
8. **Prueba real en ventana** (obligatoria, datos ficticios en una carpeta temporal, nunca en carpetas
   de Diego): crear un GIDI ficticio con 45 filas (CLAUDIAM y ANGIE mezcladas, algunas sin contrato),
   un Prototipo ficticio y un informe SIA ficticio; abrir `ejecutar.bat`; elegir Egresos (debe verse
   "Próximo egreso a buscar"); PLAN DE DESCARGA; crear los PDF ficticios con los nombres del plan;
   PARTIR DESCARGAS; ESCANEAR; EXPORTAR; IMPORTAR + VALIDAR; EJECUTAR; comprobar anotación y aviso TXT;
   DESHACER. Captura de cada paso.
9. Correr todas las pruebas de NOMBRES y `herramientas\auditar.py`. Actualizar README de NOMBRES
   (sección Egresos paso a paso), `02_CURRENT_STATE.md`, `11_WORKING_MEMORY.md`, `10_SESSION_LOG.md`.

## Prohibido
Escribir en carpetas reales de Diego salvo crear vacías `Egresos en proceso\2026\GIDI` e `Informes SIA`.
Cambiar el formato de importación. Internet o IA (salvo instalar pypdf).

## Informe final
1. Archivos cambiados. 2. Número de pruebas. 3. Capturas de la prueba real en ventana (paso 8).
4. Problemas encontrados en la ventana y cómo se corrigieron. 5. Dudas.
