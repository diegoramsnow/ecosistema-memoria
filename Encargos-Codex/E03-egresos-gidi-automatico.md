# Encargo E03 para Codex · Egresos sin trabajo manual previo (NOMBRES)

Autor: Claude (arquitecto). Ejecutor: Codex. Pedido por Diego el 2026-12-08. Sigue a E02 (ya integrado).

## Objetivo

En la regla **Egresos** de NOMBRES, quitar dos pasos que Diego hoy hace a mano en el Excel de GIDI:
1. Borrar los comprobantes que ya trabajó. Ahora NOMBRES anota el último egreso trabajado y arranca desde ahí.
2. Escribir el número de contrato en la columna A con el Relacionador CDP. Ahora sale del Prototipo
   (CDP y RP) y, para adiciones, del informe «Informe_Contratos_Extendido» de SIA Observa tal como se descarga.

Todo local, sin internet y sin IA. El flujo seguro de NOMBRES no cambia.

## Material entregado (esta carpeta: `MIMI-OS\entrada_claude`)

- `reglas_documentales/` : versión nueva del paquete. Cambios frente a E02: archivo nuevo `gidi.py`
  y nuevas exportaciones en `__init__.py`. `nucleo.py` no cambió.
- `pruebas/` : `test_reglas.py` (75) y `test_gidi.py` (14 nuevas). Las 89 pasan.
- Medición con datos reales (Claude, solo lectura): con el Prototipo como fuente, de 1.776 egresos
  con nombre propuesto y archivo para comparar, 1.749 son idénticos al que Diego guardó; desde
  septiembre, 464 de 464. Lo dudoso sale REVISAR. Los 504 sin nombre son pagos que no son de contratos.

## Rutas reales (solo lectura)

- Prototipo: `C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica\Prototipo 2026.xlsm`
- Lotes ya trabajados: `...\Contratos 2026\Egresos en proceso\2026\uLTIMO` (archivos «26-02411 a 26-02432.htm»)
- Informes de SIA Observa (para adiciones): carpeta fija `...\Contratos 2026\Egresos en proceso\Informes SIA`.
  Diego descarga ahí, antes de cada tanda, SIA Observa > Informes y reportes > Informe de contratos extendido.
  La herramienta usa siempre el más reciente: `informe_sia_mas_reciente(carpeta)`. Si la carpeta no existe, crearla vacía
  (es la única escritura permitida en carpetas de Diego).
- Relacionador (opcional, alternativa vieja): `...\Contratos 2026\Egresos en proceso\Relacionador_CDP_Contrato_v2.xlsx`

## Pasos

0. Leer `AGENTS.md`. Respaldar `apps\nombres` en `docs\archive\respaldo_nombres_antes_E03\`.
   Trabajar en una rama nueva de git `e03-egresos-gidi`. No hacer commit sin que Diego lo pida.
1. Reemplazar `apps\nombres\src\reglas_documentales` por la versión de `entrada_claude` y copiar
   `test_gidi.py` a `apps\nombres\pruebas\test_gidi_documental.py` (ajustar imports). Las 75 de E02 siguen.
2. Configuración guardada del módulo (donde NOMBRES ya guarda sus preferencias) con tres rutas:
   Prototipo, carpeta de lotes trabajados, carpeta de informes SIA y Relacionador (opcional, vacío por defecto). Valores por defecto: las rutas de arriba.
   Un botón pequeño **RUTAS GIDI** permite cambiarlas.
3. Al exportar con la regla Egresos, en el diálogo donde hoy se elige el Excel de GIDI:
   - Punto de partida: `punto_de_partida(leer_registro(R), carpeta de lotes)`, donde
     R = `...\Egresos en proceso\2026\registro_egresos_trabajados.json` (anotación propia de NOMBRES).
     La primera vez no existe y se toma del nombre del último BUS en uLTIMO. Mostrar
     **"Desde el comprobante"** con el siguiente número y de dónde salió; Diego lo puede corregir.
   - Leer filas con `leer_gidi(ruta)` (ya no exige la columna A; si Diego escribió un contrato ahí, manda).
   - Quedarse con `filtrar_nuevos(filas, ultimo)`.
   - Índice: copiar el Prototipo a un archivo temporal (puede estar abierto en Excel) y leerlo con
     `leer_prototipo`; sumar el informe SIA más reciente con `leer_sia(ruta, indice)` y mostrar en el diálogo su nombre y fecha;
     si no es de hoy, aviso suave "El informe de SIA es del <fecha>: descarga uno nuevo si hubo adiciones"; si hay Relacionador, con
     `leer_relacionador(ruta, indice)`. Si alguno falla, avisar y seguir sin él.
     Si el Prototipo no se puede leer, avisar claro y seguir solo con el DOC del concepto (aviso en pantalla).
   - Comparar cantidad de PDF con cantidad de filas nuevas (igual que E02: si difieren, mostrar ambos
     números y no proponer nada).
   - Resultados con `egresos_desde_gidi(filas_nuevas, indice, cfg, indice_desde_disco(cfg.raiz_expedientes))`.
     `AVISO REGLA` ya muestra de dónde salió el contrato ("contrato por RP del Prototipo", etc.).
   - Control de seguridad: `verificar_frontera(filas_todas, resultados_todas, ultimo, existentes)`, con
     `existentes` = nombres de PDF en las carpetas `03_Ejecucion_y_Cuentas` de los expedientes y en
     `Egresos en proceso\2026\EN PROCESO` (Organizar y SIAO, recursivo). Para eso calcular también los
     resultados de todas las filas. Si hay "olvidados" (egresos de contrato antes del punto de partida sin
     PDF) o "ya hechos" (después del punto, pero con PDF), mostrarlos en una ventana de aviso y en una hoja
     `CONTROL` del Excel. Es solo aviso: no bloquea.
   - Agregar al Excel exportado una columna informativa `COMPROBANTE GIDI` y, en la hoja CUENTAS,
     una celda con el nombre sugerido del lote: `nombre_lote(filas_nuevas)` (p. ej. "26-02433 a 26-02456"),
     para que Diego guarde su BUS con ese nombre como hace hoy.
3b. Al terminar con éxito **EJECUTAR EXCEL VALIDADO** de una tanda de Egresos, llamar
   `guardar_registro(R, filas_nuevas_de_esa_tanda, fecha_de_hoy)` (nunca retrocede). Guardar las filas de la
   tanda junto al plan exportado para poder hacerlo. **DESHACER ÚLTIMO LOTE** no toca la anotación, pero
   avisa que "Desde el comprobante" se puede corregir a mano.
4. Nunca escribir en el Prototipo, en el informe de SIA, en el Relacionador ni en el Excel de GIDI. La única escritura nueva es la anotación R (y crear la carpeta Informes SIA).
5. Pruebas nuevas con archivos temporales: filtro por último comprobante, Prototipo abierto/ilegible,
   con y sin informe de SIA, anotación inexistente/dañada/actualizada tras ejecutar, aviso de olvidados, conteo distinto de PDF, columna COMPROBANTE GIDI y nombre de lote en CUENTAS.
6. Correr todas las pruebas del módulo y `herramientas\auditar.py`. No compilar el .exe todavía.
7. Actualizar README de NOMBRES (sección Reglas documentales → Egresos), `02_CURRENT_STATE.md`,
   `11_WORKING_MEMORY.md` y `10_SESSION_LOG.md`.

## Prohibido

- Modificar archivos reales de Diego. Pruebas solo con datos ficticios en carpetas temporales.
- Cambiar el formato de importación (`ID` + `NOMBRE PROPUESTO`).
- Internet o IA.

## Informe final de Codex

1. Archivos creados o cambiados. 2. Número de pruebas. 3. Captura del diálogo de Egresos.
4. Dudas o cosas que no pudo hacer.
