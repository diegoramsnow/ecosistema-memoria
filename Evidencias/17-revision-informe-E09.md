# Evidencia 17 · Revisión del informe de Codex E09 (equipo, versiones, VIGÍA, licencias, respaldo)

Fecha: 2026-12-13 · Revisó: Claude · Fuente: `Documentos\Codex\ecosistema-informes\E09\INFORME_E09.md` (61 KB, leído
completo en el PC). Codex trabajó el 12-12 hora de Bogotá. Cumplió las reglas: solo lectura y dos ZIP en H:.
**Resultado de la revisión: aceptado.** Quedan anotados los puntos parciales.

## Hallazgos por paso
1. **Equipo (A6) ✅**: ASUS Vivobook Go 15 (E1504FA), Ryzen 5 7520U, 16 GB de RAM, Windows 11 Pro 25H2 (26200),
   Microsoft 365 de 64 bits (16.0.20625). C: 476 GB con 256 GB libres. H: (Google Drive) 100 GB con 27,8 GB libres,
   formato FAT32 (no admite archivos de más de 4 GB). Papelera de C: activa. Python 3.14.4 instalado para el usuario y
   3.12.14 dentro de Codex. Los entornos de MIMI-OS y PORTERO usan 3.12; el de CAUCE, 3.14. Git 2.55. Al iniciar Windows
   arrancan 10 programas, entre ellos Google Drive, OneDrive, Teams, Steam y LGHUB. Hay dos entradas rotas (Riot, Roblox).
2. **Versiones (A7) ✅**: las 7 tarjetas del Centro coinciden con sus manifiestos y con `publicacion.json` (NOMBRES
   2.3.2, 40,6 MB, 2026-12-11). El **anclado de la barra de tareas abre la versión vigente**. Hay riesgo de abrir una
   versión vieja por dos caminos:
   - el acceso del **menú Inicio** apunta a un Centro que ya no existe (destino ausente);
   - un acceso en `Documentos\Codex\2026-07-22\...` abre un **Centro de julio** con módulos viejos.
   Hay 52 .exe con nombres de la suite fuera de la entrega: 14 idénticos, 26 distintos (viejos o de pruebas) y 12 vacíos.
   Ninguno está en el Escritorio.
3. **VIGÍA Avisos (A5) ✅**: el exe portátil 0.1.0 está en el Escritorio (`VigiaAvisos.exe`, 57 MB, 2026-12-05). El
   código está en `Documentos\ChatGPT\Notificaciones vigia\src`. La base es `%LOCALAPPDATA%\VigiaAvisos\avisos.db`
   (con actividad el 10 de diciembre) y la carpeta de importación es `...\VigiaAvisos\Entrada\`. Esquema
   `vigia-avisos/1`: campos `formato`, `origen`, `avisos[]` con `id`, `titulo` y `fecha_hora` obligatorios, y
   `destino`, `nota`, `repetir` (ninguna, diaria o semanal) y `dias` opcionales; máximo 500 avisos. Coincide con lo
   diseñado en el hilo VIGÍA. No se encontró ninguna app anterior llamada solo "VIGÍA".
4. **Licencias (A9) ✅**: todo es software libre (MIT, BSD, Apache, LGPL). Solo hay avisos normales:
   - PyInstaller es GPL con excepción para los ejecutables, así que no afecta a los programas de Diego;
   - PySide6 (PORTERO, CAUCE) es LGPL;
   - certifi es MPL.
   Para uso propio no se paga nada ni se incumple nada. Hay dos desajustes menores de versión: pytest 9 donde se pide
   menos de 9 (solo afecta a las pruebas) y Pillow 13 donde MINUTARIO pide menos de 13 (el exe ya está compilado; se
   revisa si algún día se recompila MINUTARIO). El núcleo `mimi-os-core` no declara licencia, lo que es normal en
   código propio.
5. **Respaldo (C6) ✅**: hay dos ZIP verificados en `H:\Mi unidad\Respaldos-Codex\2026-12-13\`:
   - MIMI-OS, 496 MB y 773 archivos, con NOMBRES 2.3.2;
   - Centro Documental Pixel, 114 MB con los exe.
   Para ambos se revisaron el CRC, el SHA-256 por archivo y la lista de rutas. Por privacidad quedaron fuera las
   carpetas de pruebas y cuarentena. No se comprobó que Drive haya terminado de subirlos a la nube.
6. **Datos (parcial)**:
   - `Documentos\Contratos 2026`: 7.593 archivos, 8,7 GB, **no está en ninguna carpeta sincronizada**.
   - `PORTERO_DOCUMENTOS`: al menos 2.061 archivos y 17,2 GB, **tampoco sincronizado**. El conteo es mínimo porque se
     omitió a propósito la subcarpeta del Prototipo y 4 enlaces internos.
   - Bases locales: MINUTARIO tuvo actividad por última vez el **20 de noviembre** (o sea que se ha usado) y VIGÍA el
     10 de diciembre. Ninguna de las dos está respaldada.

## Consecuencias para el diagnóstico
- **Hallazgo nuevo, de prioridad alta:** los expedientes de contratos (≈26 GB en total) no tienen copia en la nube.
  Falta saber si Diego tiene otra copia (disco externo, servidor de la clínica). Además, H: solo tiene 27,8 GB libres,
  así que no cabe una copia completa en Drive sin más espacio. Pregunta indispensable para Diego.
- El riesgo de abrir versiones viejas se resuelve sin programar: quitar el acceso roto del menú Inicio y el acceso de
  julio. Lo haría Codex en fase 2, con aprobación.
- MINUTARIO sí se ha usado (actividad en noviembre): su clasificación pasa a "Conservar, evaluar a fondo en el hilo 6".
- Los puntos A5, A6, A7 y A9 quedan cerrados.
