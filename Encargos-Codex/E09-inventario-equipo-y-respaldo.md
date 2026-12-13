# Encargo E09 para Codex · Inventario del equipo, versiones, licencias y respaldo al día

Autor: Claude · 2026-12-13 · Cubre Checklist A5, A6, A7, A9 y C6 (respaldo). Aprobado por Diego al pegarlo en Codex.
Tipo: **solo lectura**, salvo dos escrituras permitidas: la carpeta del informe y los dos ZIP de respaldo del paso 5.

```text
ENCARGO E09 · INVENTARIO DEL EQUIPO, VERSIONES, LICENCIAS Y RESPALDO AL DÍA

Contexto: estamos cerrando el diagnóstico (etapa 1) del ecosistema de programas de Diego. Claude es el
arquitecto; tú ejecutas en el PC. No se mejora ni se arregla nada en este encargo.

REGLAS (si algo las choca, detente y anótalo en el informe)
1. Solo lectura en todo el PC. Únicas escrituras permitidas:
   a) la carpeta  C:\Users\ASUS\Documents\Codex\ecosistema-informes\E09\  (créala);
   b) los dos ZIP nuevos del paso 5, separados, en  H:\Mi unidad\Respaldos-Codex\2026-12-13\ .
2. No ejecutes los programas de Diego ni macros. No abras el Prototipo. No instales nada. Sin internet,
   salvo para leer la licencia de una dependencia si no está en el disco.
3. git solo con `git --no-optional-locks` y comandos de lectura (status, log, tag, remote -v).
4. Privacidad: no copies contenido de documentos de trabajo (PDF, Word, Excel, bases de datos). De los
   datos solo cuenta: carpeta, cantidad de archivos y tamaño total. Si un nombre parece de persona, NIT,
   cédula o contrato, escríbelo como [DATO]. Si ves claves o contraseñas, no las copies.
5. Marca cada dato como [VERIFICADO: cómo lo viste] o [DESCONOCIDO]. No inventes.

PASOS
1. EQUIPO (A6): modelo del PC, procesador, RAM, discos (tamaño y libre de C: y H:), versión exacta de
   Windows 11, Office (versión y si es 64 bits), Python instalados (rutas y versiones), .NET instalados,
   Git. Programas que arrancan con Windows (solo listar). Estado de la Papelera en C: (activa o no).
2. VERSIONES VIGENTES (A7): para cada tarjeta de
   C:\Users\ASUS\Documents\Codex\MIMI-OS\entrega\Centro Documental Pixel\catalogo_apps.json: nombre,
   versión del catálogo, ruta del .exe, fecha y tamaño del .exe, SHA-256, y si coincide con
   apps\<modulo>\app_manifest.json. Lista también cualquier OTRO .exe de estos programas fuera de esa
   carpeta (copias viejas en Escritorio, Descargas, accesos directos anclados) con su ruta y fecha: son
   los que pueden abrirse por error. Busca solo en Escritorio, Descargas, Documentos y el menú Inicio.
3. VIGÍA AVISOS (A5): dónde está instalado y dónde está su código final; ubicación de su base de datos
   y de la carpeta Entrada; versión. Copia al informe el esquema JSON de importación "vigia-avisos/1"
   (la estructura, con un ejemplo inventado) tal como está en el código o la documentación. Si existe una
   app anterior llamada solo "VIGÍA", dónde está.
4. DEPENDENCIAS Y LICENCIAS (A9): para MIMI-OS (cada apps\*\requirements.txt y el .venv), PORTERO y
   CAUCE: tabla paquete · versión instalada · licencia · programa que la usa. Marca cualquier licencia
   que no sea MIT, BSD, Apache, PSF o LGPL.
5. RESPALDO AL DÍA (C6): crea en H:\Mi unidad\Respaldos-Codex\2026-12-13\ un ZIP de MIMI-OS (sin .venv,
   dist, build, __pycache__ ni .git) y uno de la carpeta "entrega\Centro Documental Pixel" (con los .exe).
   Calcula su SHA-256, ábrelos de nuevo para comprobar que no están dañados y anota tamaño y hash.
   Si H: no está disponible, NO uses otra ruta: anótalo y sigue.
6. DATOS (para el plan de restauración): para Documentos\Contratos 2026 y PORTERO_DOCUMENTOS, solo
   cantidad de archivos, tamaño total y si están dentro de una carpeta sincronizada con Google Drive u
   otra nube (sí o no, cuál). Ubicación y tamaño de las bases de MINUTARIO (%LOCALAPPDATA%\MIMI-OS) y
   VIGÍA (%LOCALAPPDATA%\VigiaAvisos), y fecha de su última modificación (para saber si se usan).

ENTREGA
- C:\Users\ASUS\Documents\Codex\ecosistema-informes\E09\INFORME_E09.md con una sección por paso.
- Al final del chat, escribe en 5 líneas: qué hiciste, si el respaldo quedó bien (sí/no) y cualquier
  regla que no pudiste cumplir. Claude leerá el informe directamente en el PC.
```
