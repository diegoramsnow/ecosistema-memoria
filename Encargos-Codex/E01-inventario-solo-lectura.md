# Encargo E01 · Inventario de programas (solo lectura)

> **Estado: sin usar.** Claude hizo el inventario directamente (Decisiones D-07). Se conserva como modelo de encargo.

Versión 1 · 2026-12-08 · Redactado por Claude · Ejecuta: Codex en el PC de Diego

## Instrucciones para Diego (antes de pegar)
1. Crea una carpeta vacía: `Documentos\Diagnostico-Ecosistema`.
2. Abre Codex **en esa carpeta** (es su espacio de trabajo: solo ahí podrá escribir).
3. Deja los permisos en el modo normal de Codex (el que escribe solo en la carpeta de trabajo y no
   usa internet). No elijas "acceso total".
4. Rellena las tres líneas marcadas con ✏️ y pega todo el bloque de abajo en Codex.

---

```text
ENCARGO E01 · INVENTARIO DE PROGRAMAS · SOLO LECTURA

✏️ RAÍCES AUTORIZADAS (una por línea, rutas completas):
   - ...
✏️ EXCLUIR (carpetas dentro de esas raíces que NO debes abrir; puede quedar vacío):
   - ...
✏️ CARPETA DE INFORMES (tu espacio de trabajo): C:\Users\...\Documents\Diagnostico-Ecosistema

## Contexto
Soy Diego, abogado; no programo. Varios programas propios los hice contigo (Codex) u otras IA:
renombradores, copiadores, organizadores documentales, VIGÍA Avisos (recordatorios, .NET 10 +
Avalonia, SQLite en %LOCALAPPDATA%\VigiaAvisos, importa JSON "vigia-avisos/1" desde una carpeta
Entrada), y otros que pueden llamarse VIGÍA, PORTERO, MIMI-OS o Centro Documental Pixel.
Estamos en una etapa de DIAGNÓSTICO dirigida por Claude (arquitecto). Tú haces el inventario.
Nada se mejora ni se arregla ahora.

## Objetivo
Inventario fiel, con evidencia, de cada programa o script propio dentro de las raíces autorizadas,
para decidir después qué conservar, coordinar, integrar o archivar.

## Reglas obligatorias (si una tarea las choca, detente y pregunta)
1. SOLO LECTURA fuera de la CARPETA DE INFORMES. No crear, mover, renombrar, borrar ni editar nada
   en las raíces. No cambiar permisos, registro de Windows, tareas programadas ni variables.
2. NO EJECUTAR programas, .exe, .bat, .ps1, .py, .vbs, macros ni instaladores de las raíces, ni
   siquiera con --help. No compilar ni correr pruebas. No abrir Excel/Word con macros.
3. Comandos permitidos: lectura de PowerShell (Get-ChildItem, Get-Content, Select-String,
   Get-FileHash, Get-Item y .VersionInfo), y git SOLO de lectura con
   `git --no-optional-locks` (status, log -n 20, remote -v, branch -a). Nada de pull/fetch/checkout.
4. Sin red. No instalar nada para este encargo (no hace falta).
5. Privacidad: NO copies al informe el contenido de documentos de trabajo (PDF, Word, Excel,
   correos, bases de datos). De esos archivos de DATOS solo reporta: tipo, cantidad, tamaño total y
   carpeta. Si un nombre de archivo o carpeta parece contener el nombre de una persona, entidad,
   NIT, cédula o número de contrato, reemplázalo por [DATO] en el informe.
6. Secretos: si encuentras claves, tokens, contraseñas o cadenas de conexión, NO las copies.
   Reporta solo "posible secreto en archivo X, línea N".
7. No recorras todo el disco: solo las raíces. Profundidad máxima 6 niveles. Omite node_modules,
   .venv, venv, bin, obj, dist, build, .git (salvo los comandos git de la regla 3) y __pycache__;
   cuenta su tamaño, no los abras.
8. Etiqueta cada afirmación: [VERIFICADO: archivo:línea] o [INFERIDO: motivo] o [DESCONOCIDO].
   No inventes. Si no sabes para qué sirve algo, dilo.

## Qué identificar
A. Un "programa" = carpeta con código fuente (sln/csproj, package.json, pyproject/requirements,
   *.py, *.ps1, *.ahk, *.bat, *.vbs, *.html con JS), o un ejecutable suelto propio, o un libro con
   macros que actúe como herramienta. Agrupa copias y versiones del mismo programa.
B. Por cada programa:
   1. Nombre e ID corto (P01, P02…), ruta (con [DATO] si aplica), última modificación.
   2. Propósito según README/AGENTS.md/comentarios/nombres. [VERIFICADO] o [INFERIDO].
   3. ¿Hay código fuente, solo binario, o ambos? Versión (VersionInfo, csproj, package.json, tags).
   4. Tecnologías y dependencias declaradas (con versión).
   5. Entradas y salidas: qué carpetas/archivos lee y escribe, formatos (busca rutas en el código).
   6. Interfaz: ventana, consola, menú contextual, tarea programada, bandeja, web local.
   7. Persistencia: SQLite/JSON/CSV/Excel/registro de Windows; dónde.
   8. Rutas fijas (C:\…, D:\…, usuario concreto) con archivo:línea.
   9. Configuración: archivos de ajustes, variables de entorno.
   10. Riesgos visibles: borrado o sobrescritura de archivos, renombrados masivos sin deshacer,
       red, ejecución de comandos, permisos elevados, secretos (regla 6).
   11. Pruebas existentes (carpeta tests, cantidad de archivos). No las ejecutes.
   12. Empaquetado: instalador, exe portable, acceso directo.
   13. Git: ¿es repositorio? rama, último commit (fecha y mensaje), remoto (solo el host, sin
       usuario ni token), cambios sin guardar (sí/no).
   14. Relación con otros programas: comparte formatos, carpetas, nombres de archivo, código copiado.
   15. Estado aparente: activo / versión vieja / abandonado / duplicado / desconocido, con motivo.
C. Duplicados: mismos archivos (hash) o mismas carpetas en varias rutas; cuál parece la más reciente.
D. Excel con macros o relacionados con "Prototipo": SOLO lista ruta ([DATO] si aplica), tamaño,
   fecha, extensión y hash. No los abras. Los audita otro encargo.
E. VIGÍA Avisos: localiza su repo final y anota versión, número de pruebas declaradas, y si existe
   docs/04-formato-importacion.md (cópialo íntegro al anexo, no tiene datos personales).

## Entregables (en la CARPETA DE INFORMES)
1. `E01-informe.md` en español:
   - Resumen en 10 líneas para una persona que no programa.
   - Tabla maestra: ID | nombre | propósito (1 línea) | tecnología | código/binario | estado | ruta.
   - Ficha por programa (puntos B1 a B15).
   - Matriz de relaciones: qué programa lee/escribe lo que otro produce.
   - Duplicados y versiones.
   - Clasificación PROVISIONAL por programa: conservar / coordinar / integrar / fusionar /
     refactorizar / sustituir / archivar / pendiente, con motivo de una línea. No borres nada.
   - Incertidumbres y preguntas para Diego (máx. 10, en lenguaje sencillo).
   - Registro de actividad: comandos usados (resumidos), raíces recorridas, lo que NO se pudo leer.
2. `E01-inventario.csv` (UTF-8, una fila por programa, columnas = puntos B1 a B15).
3. `E01-anexo-vigia-formato.md` (punto E).

## Criterios de aceptación
- Cada programa tiene ficha con etiquetas de evidencia; ningún campo inventado.
- Ningún archivo fuera de la CARPETA DE INFORMES fue creado ni modificado (decláralo y explica
  cómo lo comprobaste).
- Ningún dato personal, de cliente o secreto en los entregables.
- El informe dice qué quedó sin revisar y por qué.

## Condición de parada
Detente y pregunta si: una raíz tiene más de 20.000 archivos fuera de las exclusiones; necesitas
ejecutar algo; necesitas red o instalar algo; encuentras datos sensibles en algo que parecía
código; o una regla te impide terminar. Al final responde en el chat con el resumen de 10 líneas y
la lista de archivos creados.
```

---

## Qué hace Diego al terminar
Sube a Claude **solo** `E01-informe.md`, `E01-inventario.csv` y `E01-anexo-vigia-formato.md`
(antes ábrelos y mira por encima que no aparezcan nombres de clientes). Claude valida la evidencia
y prepara E02 (Prototipo 2026, sobre una copia).
