# Encargo E16 para Codex · NOMBRES 2.4.1: finales dentro de «final\<cuenta>»

Autor: Claude · 2026-12-15 · Pedido por Diego durante su primera tanda real de informes con 2.4.0 (la pausó hasta
tener esto). Evidencias/30.

## Instrucciones para Diego
1. Descarga `entrada_E16.zip` (adjunto en el chat) y descomprímelo dentro de
   `C:\Users\ASUS\Documents\Codex\MIMI-OS\entrada_claude\`. Debe quedar la carpeta `entrada_claude\E16`.
2. Cierra el Centro, NOMBRES y Excel. **No muevas ni renombres nada en Informes ultimos**: Codex usa una copia.
3. En Codex pega el bloque que empieza con «ENCARGO E16» y envíalo.
4. Cuando termine, escribe aquí «E16 listo».

```text
ENCARGO E16 · NOMBRES 2.4.1: LOS INFORMES DENTRO DE «final\<cuenta>» SON FINALES

Contexto: Diego guarda los informes finales en Informes ultimos\informes\final\<cuenta>\ (por ejemplo final\7\) para
controlar cuántos informes van hasta el final. Hoy la pestaña RENOMBRAR (regla Informes) toma como grupo solo la carpeta
inmediata (item.ruta.parent.name = «7») y propone «392-InformeAct-07.pdf» en vez de «392-InformeAct-Final.pdf».
ARCHIVAR toma la primera carpeta bajo la elegida, y falla si Diego elige «Informes ultimos» en vez de «informes».
Claude agregó al núcleo grupo_informe_desde_ruta(ruta, raiz) con pruebas (entrada_claude\E16). Lee AGENTS.md.
Informe en C:\Users\ASUS\Documents\Codex\ecosistema-informes\E16\INFORME_E16.md con capturas.

1. RESPALDO: commit limpio; copia del exe 2.4.0 en Documents\Codex\_cuarentena\E16\.
2. NÚCLEO: copia entrada_claude\E16\reglas_documentales\nucleo.py y __init__.py sobre apps\nombres\src\reglas_documentales
   (compara antes: solo debe cambiar la función nueva y su exportación) y agrega la prueba
   test_finales_dentro_de_final_cuenta de entrada_claude\E16\pruebas\test_archivar.py.
3. RENOMBRAR (propuestas_documentales.py): para la regla Informes, el grupo de cada PDF = grupo_informe_desde_ruta(ruta
   del PDF, carpeta escaneada). Contratos y Egresos no cambian.
4. ARCHIVAR (archivo_contratos.py): para informes, el grupo = grupo_informe_desde_ruta(ruta del PDF, carpeta elegida).
   Debe funcionar igual si Diego elige «Informes ultimos» o «Informes ultimos\informes».
5. Prueba nueva con carpetas temporales: los dos casos del paso 4 y un final en final\7 que al renombrar y al archivar
   queda «…-InformeAct-Final.pdf» y su acta «…-ActaLiq-Final.pdf».
6. Versión 2.4.1 visible en la ventana; compila y publica en el Centro (misma tarjeta 03).
7. PRUEBA REAL (obligatoria) con la tanda real de Diego, SIN tocar el original:
   - Copia Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Informes ultimos completa a
     Documents\Codex\_prueba_E16\Informes ultimos (19 PDF en informes\<cuenta> y informes\final\7).
   - Abre NOMBRES desde el Centro anclado. Pestaña RENOMBRAR: escanea la copia de «informes», regla Informes, exporta y
     anota los 19 nombres propuestos. Esperado: 19 propuestos, entre ellos 392-InformeAct-Final.pdf y
     392-ActaLiq-Final.pdf, 163-InformeAct-10.pdf, CP-TC-031-InformeAct-02.pdf, CP-TC-009-InformeAct-08.pdf.
     Importa y ejecuta sobre la copia.
   - Pestaña ARCHIVAR, año 2026, raíz real Contratos 2026: ARCHIVAR INFORMES eligiendo la copia de «Informes ultimos» y
     luego la de «informes». Solo VISTA PREVIA: anota listos / revisar y los destinos. NO pulses MOVER LOS LISTOS
     (moverías copias al expediente real).
   - SHA-256 antes y después: el Informes ultimos real y Contratos 2026 no cambian. Al terminar, _prueba_E16 a la Papelera.
8. Commit en main «E16: NOMBRES 2.4.1 finales dentro de final», etiqueta nombres-v2.4.1. Actualiza README y memorias.

Prohibido: tocar el Informes ultimos real, mover nada a Contratos 2026, borrar sin Papelera, cambiar otras tarjetas.

Al final del chat, en 5 líneas: 2.4.1 visible desde el Centro anclado (sí/no), los 19 nombres propuestos (lista corta),
vista previa de archivar con cada carpeta elegida (listos/revisar), originales sin cambios (sí/no), pruebas y commit.
```
