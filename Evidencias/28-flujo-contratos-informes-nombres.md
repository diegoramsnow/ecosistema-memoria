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

## Corrección y confirmación de Diego (2026-12-14 05:06-05:19 UTC) [DICHO POR DIEGO]
- Informes: NOMBRES escanea las carpetas por número de cuenta; los nombres se pasan a ChatGPT para uniformar y
  detectar errores de digitación; se pegan en el Excel y NOMBRES renombra. Luego Proc_Egresos y RUTAS.
- Contratos: se nombra MIENTRAS se descarga. ChatGPT arma listas desde los números de contrato del Excel de trabajo
  ("001-2026" → "001 Contrato"; luego "001 Designacion de supervisor", RP, etc.); se copian a PEGADOR secuencial.
  La designación sale del documento del contrato. Etapa precontractual: se divide con patrón (CDP, luego estudios
  previos). CP: además Oferta, Evaluacion, Adjudicacion.
- Carpeta de trabajo: una cualquiera dentro de Descargas; al final borra las carpetas vacías.
- Después: revisar firmas y luego comprimir (iLovePDF o Adobe) por debajo de 4.000 KB; si no baja, dividir en dos
  partes. La compresión va DESPUÉS de las firmas porque baja la calidad. Pesan informes y documentos del contrato;
  egresos no.
- El método fue evolucionando durante el año: en archivos viejos puede haber nombres no sistemáticos.

## Diseño aprobado en principio (D-20)
1. LISTAS PARA PEGADOR sin ChatGPT (contratos, designación, RP, CDP, estudios previos, CP).
2. COMPRIMIR local por lotes (Ghostscript, libre), opcional, después de firmas; original conservado; si no baja de
   4.000 KB, avisar y proponer dividir en partes. No se toca Adobe. Evita subir documentos a iLovePDF.
3. ARCHIVAR con un botón: revisar nombres, avisar faltantes, mover a 01/02 (contratos) o 03 (informes).
4. Informes: nombre según carpeta de cuenta, dudosos en ámbar, enlaces de SIA para ENLACES (como egresos).
Opinión de Claude pedida por Diego: nombrar al descargar es el mejor método; no se cambia.

## Medición con lo archivado (2026-12-14, solo lectura, Contratos 2026: 7.590 PDF) [VERIFICADO]
- Informes desde septiembre (689): la regla actual de NOMBRES 2.3.2 deja idénticos solo 61 (9 %), porque pone el año
  («430-2026-InformeAct-05») y «-Parte1». Diego usa «430-InformeAct-05.pdf», «_Parte1», «CP-TC-012-InformeAct-03».
  Con la regla ajustada (sin año, «_Parte»): 618/689 (90 %); el resto son variantes viejas de Diego (con «-2026»,
  « Parte1», «parte 2»). Esto explica por qué sigue usando ChatGPT para informes.
- Contratos desde octubre (303): 279 idénticos (92 %), subcarpeta 01/02 correcta 302/303. Diferencia sistemática:
  los últimos 20 contratos usan «Designación» con tilde (la regla la quita). Otras: «Oferta 1/2», «Estudos previos»,
  «Acta de inicio}» (digitación).
- CP recientes: CDP, Estudios previos, RP, Invitacion, Oferta, Evaluacion, Seleccion (= adjudicación), Contrato,
  Acta de inicio, Designación. Carpetas CP con dos formas: «CP-TC-012-2026» y «CP TC 017-2026».
- Carpetas con posible error de digitación (solo informar, no tocar): «092-2016», «CP TC 016-2016», «CP-TC-027-2027»,
  «052 - 2026», «094-2025», «146-2025» (estas dos pueden ser contratos 2025 reales).
- Peso: desde octubre, 8 PDF en 03 pasan de 4 MB; ninguno en 01/02 (ya comprimidos).
- Informes ultimos (PORTERO_DOCUMENTOS\...\Contratos 2026) está vacío hoy: la prueba de informes debe hacerse con la
  próxima tanda real, antes de renombrar.
- 2026-12-14 05:31 UTC · Diego: las carpetas con error de digitación (092-2016, CP TC 016-2016, CP-TC-027-2027) se quedan así; no van en el encargo. El botón de archivar debe encontrarlas igual (buscar por número de contrato, no por el año de la carpeta) o avisar.

## Núcleo P5 y medición (2026-12-14, Claude, solo lectura) [VERIFICADO]
Código: Piloto-nombres/reglas_documentales/archivar.py (+ ajustes en nucleo.py), 102 pruebas.
- Diego (05:33-05:34): los errores vienen del contratista («Inf Act» mal escrito, «Informe de actividades» completo,
  «2.001», ceros dobles) y se uniforman al nombre predeterminado; lo ilegible o incoherente se deja para él (REVISAR).
  El número de informe sale de la carpeta de cuenta, no del nombre; si el nombre dice otro número, REVISAR.
- Archivar contratos, simulado con los 329 PDF archivados desde septiembre como si estuvieran en Descargas:
  316 OK, 312 al mismo destino que eligió Diego; las 4 diferencias son documentos CP de CP-TC-026 que están en
  02_Contractual por error (la regla los manda a 01). 13 REVISAR: 10 de CP-TC-027 (carpeta «2027», se sugiere),
  2 nombres repetidos, 1 tipo no reconocido. Avisa documentos faltantes por contrato.
- Archivar informes, 689 desde septiembre: 687 OK y los 687 al mismo expediente; 2 REVISAR.
- Comprimir (Ghostscript 10, perfil /ebook 150 ppp): informe escaneado de 6 páginas 3.945 KB → 1.487 KB (110 ppp:
  992 KB). Firmas y sellos legibles comparando la última página antes y después. Etapa precontractual de 144
  páginas (15,2 MB, ya en 150 ppp JPX): no baja → la regla propone dividir. Copias de prueba borradas.
- Lecciones de egresos aplicadas al encargo E15: versión visible en la ventana y probar desde el Centro anclado; aviso
  de PDF abierto; nunca borrar (Papelera de Windows); deshacer; no sobrescribir; capturas de la prueba real.
