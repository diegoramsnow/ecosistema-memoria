# Mapa de procesos reales · SIA Observa y SECOP II · v0.1 · 2026-12-08

Fuente: relato de Diego (mensaje del 2026-12-08 08:13 UTC, [DICHO POR DIEGO]) y muestras que
adjuntó: export de Datos Abiertos SECOP II, `aa.xlsx` (export depurado), base de Neyla
(hojas CONTRATACION 2025, CONTRATOS 2026, PIC; 55 columnas), `BUS_02.xlsx` (export de GIDI),
`Relacionador_CDP_Contrato_v2.xlsx`, `Plantilla_CDP_con_listado_vertical.xlsx`. Las muestras
contienen datos de contratistas: NO se copian a este repositorio. Estado: pendiente de validar
por Diego.

Actores: Diego (rinde en SIA Observa y gestiona SECOP: pagos, terminación, cierre); Neyla
(jurídica: crea los contratos en SECOP, lleva su base, escanea faltantes, certificados de
liberación, carga CDP en SIA); contratistas (suben cuentas a SECOP); GIDI (sistema de pagos de
la clínica). ChatGPT se usa como transformador de texto con 4 reglas guardadas en su memoria.

## Proceso A · Crear y rendir contratos (mensual: los que INICIAN en el mes a rendir)
1. Datos Abiertos (dataset SECOP II Contratos Electrónicos): revisar fecha de última
   actualización; filtrar `Nit Entidad = 890203242`; exportar XLSX (histórico completo).
2. Depurar a mano: copiar col. K (ID Contrato) a nueva L y quitar `CO1.PCCNTR.`; ordenar
   ascendente; borrar lo anterior a 2 meses; borrar columnas sobrantes (resultado ≈ `aa.xlsx`,
   13 columnas). La col. A (ID) se conserva para el enlace interno.
3. Consultar en el Prototipo el último número de contratación directa y de cada CP (CP-TC,
   CP-SC, CP-PC) para saber desde dónde va.
4. Base de Neyla: quitar celdas combinadas, filtrar los nuevos, detectar contratos que SECOP
   oculta. Extraer: dirección o gestor, responsable (quitar encargos, dejar supervisor original),
   objeto completo (reemplaza al de SECOP, que se corta), rubro, número/valor/fecha de CDP
   (valor sin puntos, fecha dd/mm/aaaa), número y fecha de RP (valor RP = valor del contrato).
   Comparar fechas (cols. AO, AP, AQ) y valor del contrato con SECOP; resaltar diferencias
   (con ChatGPT). **CDP > RP indica liberación pendiente**: se registran ambos valores.
5. Uniformar números: `001-2026`, `011-2026`, `111-2026`, `CP-TC-001-2026` (ChatGPT).
6. Enlace SECOP interno por fórmula a partir de la col. A:
   `"https://www.secop.gov.co/CO1ContractsManagement/Tendering/ProcurementContractEdit/View?docUniqueIdentifier="&A2&"&prevCtxUrl=…&prevCtxLbl=Contratos+"`.
7. Descargas: ENLACES abre el SECOP externo por tandas; ChatGPT genera la lista de nombres
   (`001 Etapa precontractual`); PEGADOR pega cada nombre al guardar (Ctrl+Alt+V); se pasa de
   pestaña con Ctrl+Tab (también en botones del ratón). Luego contratos. Luego SECOP interno
   (con sesión) para actas de inicio y RP. Se separan directos y CP (los CP tienen invitación,
   oferta, evaluación, selección).
8. Separar PDFs (Adobe): de la etapa precontractual salen estudios previos y CDP; del contrato,
   la designación de supervisor. Pedir faltantes a Neyla.
9. Comprimir cada PDF por debajo de 4.000 KB (Adobe; si no, iLovePDF); dividir en 2 o 3 si no
   baja. La etapa precontractual completa no se sube a SIA.
10. Revisar firmas; revisar fechas de acta de inicio y valores de CDP y RP, sobre todo los
    resaltados. (Diego cree que firmas y lectura deberían ir antes de comprimir.)
11. SIA Observa, crear contrato: ENLACES abre hasta ≈20 formularios; se llenan con PEGADOR +
    Tab + clics. Datos = los de `Carga_Contratos` sin enlaces SIA. Valores ×100 (decimales);
    CDP se ingresan desde la cuenta de financiera; fecha de RP en formato aaaa-mm-dd; crear
    contratistas y rubros si falta; anexos arrastrando desde las carpetas. Validar.
    Rendir: marcar en cuenta administrativa y aprobar en cuenta de gerencia.
12. Prototipo: carga masiva (`Carga_Contratos` → crea contrato, carpetas 01/02/03 y períodos).
13. NOMBRES escanea la carpeta → ChatGPT «Nombrar contratos» en lotes de 50 → renombrar.
    Re-escanear y marcar destino: solo Contrato, Acta de inicio y Designación de supervisor van a
    `02_Contractual`; lo demás a `01_Precontractual`.
14. Prototipo `Proc_Egresos` (usado como calculadora de rutas) → RUTAS mueve (corta) cada
    archivo a la carpeta del contrato en `C:\Users\ASUS\Documents\Contratos 2026\…`.
15. En `Contratos`: marcar rendido, completo, etc.; limpiar `Proc_Egresos`.

## Proceso B · Informes de actividades (días 1, 5, 10, 15, 20, 25, 30)
Parte 1, identificar (el mismo día):
1. `Informes_Periodos` → Actualizar pendientes; filtrar pendientes no finales.
2. Por cada período: abrir SECOP (ENLACES/por lotes), ver si la cuenta está aprobada (puede
   estar rechazada); si sí, descargar el informe a `Informes ultimos\<n.º de cuenta>` y marcar
   `x` en ESTADO_DESCARGA. Si se ve terminación anticipada, corregir fecha en el Prototipo.
3. Finales: informe + acta de liquidación en carpeta `Final`; en `Contratos`, estado jurídico
   = terminado.
4. Filtrar las `x`: estado SECOP pendiente → aprobado; pintar amarillo.
5. Informe de contratistas con cuentas pendientes → Google Drive para los directores.
Parte 2, cargar (acumulando varias tandas):
6. NOMBRES + ChatGPT «Nombrar informes» (`009-2026-InformeAct-01.pdf`, `…-Final`,
   `…-ActaLiq-Final`, `-Parte1`). Revisar firmas y tamaño.
7. Filtrar `x` no finales, ordenar por contrato y cuenta → `Proc_Egresos` → enlaces de SIA.
8. ENLACES abre N enlaces por grupo; cargar en SIA dos veces (informe de supervisor e
   interventor, mismo archivo). Finales: además terminación en SIA; revisar actas por
   terminación anticipada (carpeta aparte, primero).
9. Mover a `03_Ejecucion_y_Cuentas`; en `Informes_Periodos` quitar `x`, poner descargado y
   cargado, quitar amarillo; borrar carpetas vacías.

## Proceso C · Egresos (dentro de 3 días hábiles desde el pago)
1. GIDI: revisar pagos; descargar listado (≈`BUS_02.xlsx`), recortar desde el último
   comprobante procesado (col. E, p. ej. 26-02433) y renombrar el archivo como referencia.
2. Identificar el contrato: col. D (CDP) → `Relacionador_CDP_Contrato_v2`, alimentado con un
   informe de SIA y `Plantilla_CDP_con_listado_vertical` (las adiciones no siempre tienen su CDP
   registrado en el Prototipo).
3. ChatGPT «Extraer números de egresos» sobre los conceptos (col. J) → col. B.
4. ChatGPT «Nombrar egresos» → nombre + ruta intermedia + lista de cuentas únicas.
5. GENERADOR crea las carpetas intermedias (`Egresos en proceso\2026\EN PROCESO\Organizar\<cuenta>`).
6. Prototipo «Procesar egresos» → enlaces y ruta destino interno.
7. Descargar de GIDI los PDF en un solo archivo y dividirlo (1 hoja por egreso); borrar a mano
   los no contractuales.
8. RUTAS: copiar con el nombre nuevo a la carpeta intermedia; luego mover (cortar) a
   `03_Ejecucion_y_Cuentas` del contrato.
9. SECOP: marcar pagos (ENLACES por lotes), en finales marcar terminado.
10. Mover las carpetas a `…\EN PROCESO\SIAO`; registrar egresos en el Prototipo.
11. Más tarde, SIA: NOMBRES escanea → `Proc_Egresos` → enlaces SIA → cargar con Tab.
12. Liquidar en SIA: fecha de liquidación (distinta de terminación), valor ejecutado y saldo
    por ejecutar (solo si hubo terminación anticipada), anotados a mano en otro Excel; actas de
    liquidación descargadas de nuevo desde SIA.
13. Liberaciones CDP > RP: desde la cuenta de financiera, con certificado de liberación de Neyla.
14. Borrar carpetas de trabajo. (Hoy hay egresos acumulados en `SIAO` esperando a que cierre
    contratos pendientes.)

## Proceso D · SECOP: cierre
Marcar pagos (C.9), terminar y finalizar contratos, cerrar expedientes. En el Prototipo,
estado plataforma «terminado» cuando hay egreso final y «liquidado» al cerrar en SECOP
(control que Diego llama «medio improvisado»).

## Uso de programas (dicho por Diego)
Muy usados: ENLACES (apertura por tandas), PEGADOR, NOMBRES, RUTAS, GENERADOR, Prototipo.
Poco o nada: MINUTARIO y SECUENCIADOR [DICHO POR DIEGO 08:20], VIGÍA Avisos (nuevo), CAUCE (sin terminar).
Fuera de casa: Adobe Acrobat (dividir y comprimir), iLovePDF (web), ChatGPT.

## Primeras lecturas de Claude [HIPÓTESIS, sin decidir]
1. Las 4 reglas de ChatGPT son transformaciones **deterministas** (formatos de nombre, extraer
   número de cuenta, rutas). Se pueden hacer sin IA, sin copiar y pegar y sin errores de
   desplazamiento de filas. Encaja con §4.8 del encargo (lo determinista, sin IA).
2. La depuración del export de Datos Abiertos y el cruce SECOP ↔ base de Neyla son repetibles
   y comparables por reglas (con tolerancias y fuente que prevalece, §4.5).
3. El ciclo NOMBRES → ChatGPT → NOMBRES → Proc_Egresos → RUTAS se repite en A, B y C: es el
   mayor consumo de pasos.
4. Lo que NO conviene automatizar por ahora: el llenado en SIA Observa y SECOP (portales
   transaccionales con sesión; riesgo y términos de uso), la revisión de firmas y la decisión
   jurídica sobre diferencias.
5. El export de Datos Abiertos trae `Valor Pagado`, `Valor Facturado`, `Saldo CDP`: posible
   apoyo para egresos y liberaciones [por verificar cobertura y actualización].

## Anexo · Plantillas de Excel y export de GIDI (pregunta de Diego, 08:14 UTC)
- `BUS_02.xlsx` (GIDI, "Informe Consulta"): 6 filas de encabezado institucional y luego tabla
  con Anulado, Clase, Formato, Documento (26-xxxxx), Fecha, Valor, Débito, Crédito, Concepto,
  Nit/Tercero, Nombre, Creado por, Naturaleza. 2.438 conceptos. [V]
- Prueba rápida (regex ingenua, sin validar exactitud): 1.595 conceptos con "CUENTA N…", 413 con
  "FINAL", 430 sin patrón (incluye egresos no contractuales). [V conteo, exactitud PENDIENTE]
- `Relacionador_CDP_Contrato_v2` (CDP → contrato) y `Plantilla_CDP_con_listado_vertical`
  (contrato con hasta 8 CDP → listado vertical) son tablas de cruce reproducibles. [V estructura]
- Lectura: la cadena C.1 a C.6 (export GIDI → contrato por CDP → número de cuenta → nombre →
  rutas → carpetas) es determinista y candidata fuerte a piloto: entrada = archivos que Diego ya
  descarga, salida = la misma tabla que hoy arma a mano, revisada por él antes de mover nada.
  [HIPÓTESIS, no decidido]

## Respuestas de Diego (2026-12-08 08:20 UTC)
- Volumen: 20 a 30 contratos nuevos al mes; una vez fueron 300.
- Minutas: hoy las hace Neyla; Diego las hará después y se está preparando → más peso a §4.4.
- La "forma puntual de copiar y pegar" es con PEGADOR.
- Horas por proceso: sin dato todavía.
- Firmas: pregunta si se podrán revisar. Respuesta dada: se puede detectar si el espacio de firma
  tiene trazo en el escaneo; no autenticar la firma.
- Tiempo de una tanda de egresos: ≈1 hora (antes, todo manual, mucho más). [DICHO POR DIEGO 08:22]
- Tiempos (08:27, mensaje algo ambiguo, lectura de Claude): tanda mensual de crear y rendir
  3 a 5 h (lo más largo, 1 vez/mes); "contratos" en sí ≈1 h; carga en SIA (informes/egresos)
  2 a 4 h por el renombrado; liquidar en SIA es lento por extraer a mano valor ejecutado, saldo
  y fechas. Evita Codex para tareas repetitivas por consumo de tokens → la solución debe
  funcionar sin IA. [DICHO POR DIEGO]
