# Encargo E02 para Codex · Reglas documentales en NOMBRES (sin IA)

Autor: Claude (arquitecto). Ejecutor: Codex. Aprobado por Diego el 2026-12-08 ("Sí, empecemos la prueba").

## Objetivo

Que NOMBRES (Renombrador Documental, `apps/nombres`) proponga por sí mismo los nombres
que hoy Diego pide a ChatGPT con cuatro reglas: Nombrar contratos, Nombrar informes,
Extraer números de egresos y Nombrar egresos. Todo local, sin internet y sin IA.
El flujo seguro actual no cambia: exportar a Excel, revisar, importar + validar, ejecutar, deshacer.

## Material entregado (esta carpeta: `MIMI-OS\entrada_claude`)

- `reglas_documentales/` : paquete Python puro (solo biblioteca estándar). No reescribirlo;
  si hace falta un cambio, hacerlo con prueba nueva y dejarlo anotado.
- `pruebas/test_reglas.py` : 75 pruebas que ya pasan. Deben seguir pasando.
- Medición con datos reales (hecha por Claude, solo lectura):
  - Contratos: 86,5 % de los 3.282 PDF ya archivados quedan idénticos; el resto son variantes
    viejas (mayúsculas, "CDP 1", "_compressed"), que la regla corrige.
  - Egresos (GIDI BUS_02 contra 1.270 archivos ya nombrados): 97,5 % idénticos, 1,5 % marcados
    REVISAR, 1 % donde el archivo de Diego difiere de lo que dice el concepto de GIDI.

## Pasos

0. Leer `AGENTS.md` y el contexto que exige. Antes de tocar nada, copiar `apps\nombres` completo a
   `docs\archive\respaldo_nombres_antes_E02\`. No hacer commits.
1. Copiar `entrada_claude\reglas_documentales` a `apps\nombres\src\reglas_documentales` y
   `entrada_claude\pruebas\test_reglas.py` a `apps\nombres\pruebas\test_reglas_documentales.py`
   (ajustar solo los imports). Correr `.venv\Scripts\python.exe -m pytest -q apps\nombres\pruebas`.
2. En la ventana de NOMBRES, junto a EXPORTAR FILTRO → EXCEL, agregar un selector
   **REGLA DOCUMENTAL** con: `Ninguna` (por defecto, comportamiento actual), `Contratos`,
   `Informes`, `Egresos`. Mismo estilo visual industrial del módulo.
3. Al exportar con una regla elegida, por cada fila visible que sea archivo:
   - `NOMBRE PROPUESTO` = nombre de la regla solo si el estado es `OK`. Si es `REVISAR` o vacío,
     la celda queda vacía (así nunca se renombra algo dudoso).
   - Columnas nuevas, a la derecha de `RESULTADO FINAL`, solo informativas (la importación las
     ignora): `REGLA`, `AVISO REGLA` (estado + motivo), `DESTINO 1`, `DESTINO 2`.
     Filas REVISAR con fondo ámbar suave.
   - **Contratos**: `procesar_contratos([(nombre, carpeta_padre)])`. `DESTINO 1` = subcarpeta
     (`01_Precontractual` o `02_Contractual`) que devuelve `extra`.
   - **Informes**: `procesar_informes([(nombre, carpeta_padre)])`; la carpeta padre es el grupo
     (`1`, `2`, ..., `FINAL`).
   - **Egresos**: pedir el Excel de GIDI (como BUS_02: encabezado en la fila 7, fecha en la
     columna F, concepto en la J, contrato opcional en la A). Los PDF de la carpeta se ordenan de
     forma natural (001, 002, ...) y el PDF n corresponde a la fila n de datos de GIDI. Si la
     cantidad de PDF no es igual a la de filas, no proponer nada y avisar con un mensaje claro.
     Usar `procesar_egresos([(contrato_col_A_o_vacio, concepto, fecha)], indice=indice_desde_disco(cfg.raiz_expedientes))`.
     `DESTINO 1` = `destino` (Organizar\<cuenta>), `DESTINO 2` = `extra` (carpeta 03 del expediente).
     Agregar una hoja `CUENTAS` con la lista ordenada que devuelve `procesar_egresos`
     (para el Generador de estructura).
4. Nada se mueve ni se renombra en la exportación. La importación y la ejecución siguen igual.
5. Pruebas nuevas (con carpetas temporales, nunca con datos reales):
   - exportar con cada regla y comprobar NOMBRE PROPUESTO, columnas nuevas y que las filas
     REVISAR quedan vacías;
   - egresos con distinta cantidad de PDF y de filas: no propone nada;
   - importar un Excel con columnas nuevas funciona igual que antes (0 corrimientos de fila).
6. Correr todas las pruebas del módulo y `herramientas\auditar.py`. No publicar el .exe todavía.
7. Actualizar `02_CURRENT_STATE.md`, `11_WORKING_MEMORY.md`, `10_SESSION_LOG.md` y el README de
   NOMBRES (sección corta "Reglas documentales").

## Prohibido

- Tocar carpetas reales de Diego (`PORTERO_DOCUMENTOS`, `Contratos 2026`) durante las pruebas.
- Cambiar el formato de importación (`ID` + `NOMBRE PROPUESTO`).
- Llamar a internet o a cualquier IA.

## Informe final que debe dar Codex

1. Archivos creados o cambiados. 2. Resultado de las pruebas (número). 3. Captura de la ventana
con el selector. 4. Cualquier duda o cosa que no pudo hacer.
