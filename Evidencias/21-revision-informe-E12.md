# Evidencia 21 · Revisión del informe de Codex E12 (limpieza del Centro, PORTERO, libro 2027)

Fecha: 2026-12-13 · Revisó: Claude · Fuente: `Codex\ecosistema-informes\E12\INFORME_E12.md` (10 KB, 6 capturas). **Aceptado.**
- Centro: SECUENCIADOR fuera de los 3 catálogos. Sus archivos se conservan. El Centro 1.5.0 se recompiló porque el exe
  lleva un catálogo de reserva. 28/28 pruebas pasan. Desde el anclado se ven 6/6 tarjetas y NOMBRES abre en 2.3.2.
  MIMI-OS main `d132c36`.
- Accesos: el acceso roto de Inicio y el de julio están en `Codex\_cuarentena\E12\movidos\`. Hay un acceso nuevo de
  Inicio a la entrega vigente, probado.
- PORTERO: ahora está en `Codex\PORTERO`, con .venv nuevo y `pip check` OK. Se copiaron 388 archivos verificados con
  SHA-256 y la base está íntegra (139 movimientos). El acceso del Escritorio está actualizado y PORTERO arrancó antes y
  después de renombrar la carpeta vieja a `PORTERO_VIEJO_E12`. No tenía arranque automático. Dos cachés de pruebas
  quedaron en la carpeta vieja (Windows negó leerlas), lo cual no tiene importancia.
- Libro 2027: está en `PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2027\Prototipo clinica\` con el mismo SHA-256.
- Respaldo: el .bat no se cambió porque D: estaba desconectado. No urge: `Documentos\Contratos 2027` todavía no existe.
  Queda para la próxima vez que se conecte el disco.
