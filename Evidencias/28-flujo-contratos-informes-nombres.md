# 28 · Flujo actual de contratos nuevos e informes (nombrar y ubicar) · P5

Inicio: 2026-12-14 · Claude, hilo "Aplicar NOMBRES a contratos e informes". Etapa P5 del Checklist, punto 5 de D1.
Base: Evidencias/04 (A.13-15, B.6-9), Ev/10 (mapas validados), D-16 (RUTAS se usa), E02 (NOMBRES ya trae
REGLA DOCUMENTAL Contratos e Informes, sin mover archivos). Estado: **borrador para que Diego lo confirme**.
Nada se programa antes de su confirmación.

## A · Contratos nuevos (después de descargar de SECOP y de cargar en SIA)
1. PDF descargados con PEGADOR ("001 Etapa precontractual", "001 Contrato"...), ya separados, comprimidos
   y con firmas revisadas, en una carpeta de trabajo. [carpeta exacta POR CONFIRMAR]
2. Prototipo, carga masiva (Carga_Contratos): crea el contrato y sus carpetas 01, 02 y 03.
3. NOMBRES escanea la carpeta y da los nombres definitivos (antes ChatGPT «Nombrar contratos» en lotes de 50;
   hoy ¿REGLA DOCUMENTAL Contratos? POR CONFIRMAR). Renombra.
4. Vuelve a escanear y marca destino: Contrato, Acta de inicio y Designación de supervisor a 02_Contractual;
   lo demás a 01_Precontractual.
5. Prototipo Proc_Egresos calcula la carpeta del contrato.
6. RUTAS mueve (corta) cada archivo a Documentos\Contratos 2026\<contrato>\01 o 02.
7. Hoja Contratos: marca rendido y completo; limpia Proc_Egresos.

## B · Informes (días 1, 5, 10...30)
1. Descarga de SECOP los informes aprobados a Informes ultimos\<n.º de cuenta> (FINAL aparte) y marca x.
2. NOMBRES escanea y nombra («009-2026-InformeAct-01.pdf», «-Final», «-ActaLiq-Final», «-Parte1»;
   ¿ChatGPT o REGLA DOCUMENTAL Informes? POR CONFIRMAR). Revisa firmas y tamaño.
3. Filtra las x no finales, ordena por contrato y cuenta, pasa por Proc_Egresos y saca los enlaces de SIA.
4. ENLACES abre los formularios; carga en SIA dos veces (supervisor e interventor). Finales: terminación.
5. RUTAS mueve los informes a 03_Ejecucion_y_Cuentas; en Informes_Periodos quita la x, marca descargado y
   cargado, quita el amarillo; borra carpetas vacías.

## Idea a confirmar (no decidida)
Igual que en egresos (D-13): que NOMBRES haga nombre + carpeta destino + mover con un botón, y deje fuera
ChatGPT, Proc_Egresos y RUTAS. Probar con la próxima tanda real de Diego, no con archivos viejos (Ev/27).
