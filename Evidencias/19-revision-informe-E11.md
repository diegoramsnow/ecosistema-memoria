# Evidencia 19 · Revisión del informe de Codex E11 (respaldo en disco de 1 TB)

Fecha: 2026-12-13 · Revisó: Claude · Fuente: `Documentos\Codex\ecosistema-informes\E11\INFORME_E11.md`. **Aceptado.**

- Disco: **D: "Diegoneitor 10.000"**, Toshiba USB 3.0, NTFS, 1 TB, con unos 600 GB libres tras la copia. Diego confirmó la unidad.
- Copia hecha desde los originales de C: a `D:\Respaldo-Diego\`:
  - Contratos 2026: 7.593 archivos, 8,72 GB.
  - PORTERO_DOCUMENTOS: 2.073 archivos, 17,17 GB. Solo quedaron fuera 2 bloqueos `~$`.
  - **Total: 9.666 archivos, 25,9 GB.**
- **Verificación completa**: se calculó el SHA-256 de los 9.666 archivos en C: y en D:, y todos coinciden. No falta ni sobra ningún archivo y no hubo errores.
- El temporal `H:\Mi unidad\Respaldo-temporal-expedientes` se envió a la Papelera de Drive. No había en él nada que no estuviera
  también en C:. `Respaldos-Codex` y `Prototipo clinica` siguen en H:. **El espacio en Drive no se libera hasta que Diego vacíe la Papelera.**
- `D:\Respaldo-Diego\ACTUALIZAR RESPALDO.bat` y `LEEME.txt`: el .bat encuentra el disco por su etiqueta aunque cambie la
  letra. Nunca borra nada del disco (no usa /MIR). Se probó una vez: terminó sin errores y con 0 archivos copiados.
- Riesgo pendiente: el disco solo protege lo que tiene la última vez que se actualizó. Conviene actualizarlo cada semana,
  por ejemplo con un recordatorio en VIGÍA Avisos [PROPUESTA]. Si el disco queda siempre conectado, no protege contra
  ransomware ni contra un robo del PC: mejor desconectarlo después de actualizar [PROPUESTA].
