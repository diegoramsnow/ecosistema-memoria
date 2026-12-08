# Encargo E03b para Codex · Saber desde qué egreso buscar en GIDI ANTES de descargar

Complemento de E03 (Diego, 2026-12-08). Material: esta carpeta `MIMI-OS\entrada_claude`
(versión nueva de `reglas_documentales` con `siguiente_comprobante` y `escribir_aviso_visible`;
`test_gidi.py` con 15 pruebas; en total 90 pasan).

1. Respaldo de `apps\nombres` en `docs\archive\respaldo_nombres_antes_E03b\`. Reemplazar
   `apps\nombres\src\reglas_documentales` y la prueba copiada de `test_gidi.py`.
2. En la ventana principal de NOMBRES, cuando la regla elegida sea **Egresos** (antes de escanear o
   elegir el Excel), mostrar una línea fija y visible:
   **"Próximo egreso a buscar en GIDI: 26-02457"** (con `siguiente_comprobante` del punto de partida de E03),
   y debajo, en pequeño, de dónde sale ("anotación de NOMBRES" o "nombre del último BUS"). Botón
   **COPIAR** que lo pone en el portapapeles.
3. Después de `guardar_registro` (al ejecutar con éxito una tanda de Egresos), llamar
   `escribir_aviso_visible(carpeta de lotes uLTIMO, registro)`. Deja en esa carpeta un archivo cuyo
   nombre dice "SIGUIENTE EGRESO A BUSCAR 26-02457.txt", para verlo sin abrir NOMBRES.
   Llamarlo también una vez al iniciar si existe el registro y no hay aviso.
4. Pruebas con carpetas temporales; correr todas las pruebas del módulo y `herramientas\auditar.py`.
   Sin commit ni exe. Actualizar README de NOMBRES y la memoria de contexto.

Informe: archivos cambiados, número de pruebas, captura de la línea "Próximo egreso a buscar".
