# Encargo E12 para Codex · Limpieza del Centro, PORTERO a su carpeta y libro 2027 en su sitio

Autor: Claude · 2026-12-13 · Aprobado por Diego (D-15; D-18 "sí, para seguir… en etapas simples"). Encargo corto.

## Instrucciones para Diego
1. Cierra el Centro Documental, PORTERO y Excel.
2. En Codex, pega el bloque que empieza con «ENCARGO E12» y envíalo.
3. Cuando termine, escribe «E12 listo».

```text
ENCARGO E12 · LIMPIEZA DEL CENTRO, PORTERO A SU CARPETA Y LIBRO 2027 EN SU SITIO

Contexto: Diego aprobó estos cambios pequeños. Claude revisará tu informe. No borres nada: lo que sobra se MUEVE a
C:\Users\ASUS\Documents\Codex\_cuarentena\E12\ (créala). Antes de cada cambio, copia de lo que vas a tocar en esa
cuarentena. Prueba abriendo las ventanas de verdad. Informe en
C:\Users\ASUS\Documents\Codex\ecosistema-informes\E12\INFORME_E12.md con capturas.

1. SECUENCIADOR FUERA DEL CENTRO: quita su tarjeta de los dos catálogos (apps\centro\catalogo_apps.json y
   entrega\Centro Documental Pixel\catalogo_apps.json, y el predeterminado si aplica). Sus archivos se quedan donde
   están. Abre el Centro desde el anclado de la barra de tareas: deben verse 6 tarjetas y NOMBRES abrir 2.3.2.
   Commit en MIMI-OS (git local) con mensaje claro.
2. ACCESOS VIEJOS: mueve a la cuarentena el acceso roto del menú Inicio
   (%APPDATA%\Microsoft\Windows\Start Menu\Programs\Centro Documental Pixel.lnk) y el acceso
   Documents\Codex\2026-07-22\files-mentioned-by-the-user-quiero\outputs\Centro Documental Pixel\Centro Documental Pixel.lnk.
   Crea un acceso nuevo en el menú Inicio que abra
   Documents\Codex\MIMI-OS\entrega\Centro Documental Pixel\Centro Documental Pixel.exe. Pruébalo.
3. PORTERO A SU CARPETA: copia (no muevas todavía)
   Documents\Codex\2026-09-12\files-pasted-by-the-user-prompt\outputs\PORTERO  ->  Documents\Codex\PORTERO
   (con .git y portero.db; sin .venv). Crea un .venv nuevo allí con su requirements.txt. Revisa portero.yaml y
   cualquier ruta que apunte a la carpeta vieja y ajústala. Actualiza los accesos directos de PORTERO (Escritorio,
   Inicio, inicio automático si existe) para que abran la carpeta nueva. Abre PORTERO desde el acceso, verifica que
   muestra sus datos y que vigila Descargas. Solo si todo funciona, renombra la carpeta vieja a PORTERO_VIEJO_E12
   (no la borres). Si algo falla, deja todo como estaba y explica.
4. LIBRO 2027: copia Documents\Codex\prototipo-2027\entrega\Prototipo 2027.xlsm a
   Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2027\Prototipo clinica\Prototipo 2027.xlsm
   (crea esas carpetas). No lo abras para trabajar; solo comprueba el SHA-256.
5. RESPALDO: en D:\Respaldo-Diego\ACTUALIZAR RESPALDO.bat agrega una tercera copia,
   Documents\Contratos 2027 -> D:\Respaldo-Diego\Contratos 2027, solo si esa carpeta existe (mismas opciones, sin
   /MIR ni /PURGE). Si el disco D: no está conectado, salta este paso y anótalo.

Al final del chat, en 5 líneas: Centro con 6 tarjetas (sí/no), accesos viejos fuera (sí/no), PORTERO abre desde su
carpeta nueva (sí/no), libro 2027 en su sitio (sí/no), .bat actualizado (sí/no).
```
