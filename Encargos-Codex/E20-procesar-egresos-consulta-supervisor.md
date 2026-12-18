# Encargo E20 para Codex · PROCESAR EGRESOS vuelve a mostrar supervisor con solo el número de contrato

Autor: Claude · 2026-12-18. Base: diagnóstico de solo lectura del Prototipo 2026 (hilo «Arreglar carga de contratos en egresos»).

## Qué pasó (para Diego)
Desde E10 (13-dic), el botón PROCESAR de la hoja Proc_Egresos revisa primero que el nombre traiga egreso y fecha
(«175-2026 E05 12-15»). Si no los trae, escribe «Revisar fecha del nombre» y **salta la búsqueda del contrato**,
por eso quedan vacíos UID, carpeta, SIAO, Supervisor y SECOP. Antes de E10 buscaba el contrato de todas formas.
Nada se dañó: los 29 egresos que registraste esta noche (21:02) están bien y la hoja Contratos no cambió.

## Instrucciones para Diego
1. **Cierra Excel** (el Prototipo está abierto ahora).
2. Abre Codex, copia todo el bloque que empieza con «ENCARGO E20», pégalo y envíalo.
3. Cuando Codex termine, escríbele a Claude «E20 listo».

```text
ENCARGO E20 · PROCESAR EGRESOS: BUSCAR EL CONTRATO AUNQUE EL NOMBRE NO TRAIGA EGRESO NI FECHA

Contexto: Prototipo 2026 (.xlsm con VBA):
C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Prototipo clinica\Prototipo 2026.xlsm
Diego pega en Proc_Egresos, columna A desde la fila 3, solo números de contrato (ej. 175-2026, CP-TC-005-2026)
y pulsa PROCESAR para ver el supervisor (columna J). Desde E10, modEgresos.ProcesarEgresos tiene este bloque:
    If Not parseOk Then ... GoTo SiguienteFila
que salta la búsqueda en tbContratos cuando el nombre no trae egreso y fecha. Antes de E10 sí buscaba.
Diego cerró Excel antes de pegar esto. Claude revisará tu informe.

REGLAS
1. Antes de tocar el original: copia en «Prototipo clinica\Respaldo\Prototipo 2026_antes_E20_<AAAA-MM-DD_HHMM>.xlsm»
   y anota SHA-256 de ambos.
2. Cambia SOLO el procedimiento ProcesarEgresos de modEgresos. No toques RegistrarEgresosDesdeProc, ParseNombreEgreso,
   otras hojas, datos, ni la carpeta Versiones. No borres ni muevas archivos de Diego.
3. Al guardar con COM: DisplayAlerts apagado y DefaultWebOptions.UpdateLinksOnSave = False (en E10 Excel acortó
   rutas de vínculos); restaura las opciones al final.
4. Prueba en Excel de verdad, pulsando el botón real. En el informe usa [DATO] en lugar de nombres de personas.

CAMBIO
C1. En ProcesarEgresos, cuando parseOk sea False: escribe B = contrato, C = lo leído, RESULTADO = obsParser
    (como hoy), pero NO saltes: busca el contrato en tbContratos y llena F (UID o NO ENCONTRADO), G (LINK CARPETA),
    I (Abrir SIAO), J (Supervisor) y K (Abrir SECOP). Deja H (RUTA DESTINO) y D (fecha) vacíos en esas filas.
    Si el contrato no existe, F = «NO ENCONTRADO» en rojo, como hoy.
C2. Mensaje final: además de «Encontrados» y «No encontrados», una línea «Solo consulta (sin egreso ni fecha): N».
C3. Registrar sigue igual: RegistrarEgresosDesdeProc ya rechaza esas filas («Revisar fecha del nombre»).
    Compruébalo en la prueba; no debe registrar ninguna fila sin egreso y fecha.

PRUEBA (primero en una copia de trabajo en C:\Users\ASUS\Documents\Codex\_prueba_E20\, luego en el original)
P1. Copia: pega en A3:A6  175-2026 · CP-TC-005-2026 · 999-2026 · un nombre de egreso real ya registrado
    (cópialo de la hoja Egresos). Pulsa PROCESAR. Esperado: las 2 primeras con supervisor en J y enlaces;
    999-2026 NO ENCONTRADO; el egreso real completo como siempre (con RUTA DESTINO).
P2. En la copia pulsa REGISTRAR: el número de egresos en tbEgresos no debe cambiar (el real ya existe; los otros se
    rechazan). Captura.
P3. Pasa al ORIGINAL solo el módulo modEgresos corregido (exportar/importar .bas), Depurar > Compilar, guarda y cierra.
    En el original NO pulses REGISTRAR. Deja Proc_Egresos como Diego la tenía (con sus 46 contratos en la columna A)
    y pulsa PROCESAR una vez para que vea los supervisores al abrir. Guarda y cierra.
P4. Si existe el libro 2027
    (C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2027\Prototipo clinica\Prototipo 2027.xlsm),
    aplica el mismo cambio con su respaldo propio y compila. Si no existe, anótalo.

INFORME
C:\Users\ASUS\Documents\Codex\ecosistema-informes\E20\INFORME_E20.md con: SHA-256 antes/después, el bloque de código
cambiado (antes y después), resultado de P1-P4 con capturas, y cuántos de los 46 contratos de Diego salieron con supervisor.
```

## Cómo reconocer la versión correcta
Abre el Prototipo, ve a Proc_Egresos: tus 46 contratos deben tener el supervisor en la columna J. Al pulsar PROCESAR,
el mensaje final trae la línea nueva «Solo consulta (sin egreso ni fecha)».
