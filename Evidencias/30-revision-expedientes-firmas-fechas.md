# 30 · Revisión de expedientes, firmas y fecha del informe final · alcance para confirmar

Inicio: 2026-12-18 · Claude, hilo "Revisar expedientes, firmas y fechas" (hilo 4 del D-11; punto 6 de D1).
Estado: **borrador para que Diego lo confirme**. Nada se programa antes.

## Qué incluye (aprobado como etapa por Diego: 2026-12-15 firmas aparte; 2026-12-18 fecha del informe final)
1. Firmas: mirar si el espacio de cada firma tiene trazo de tinta o está vacío (no autentica). Pedido de Diego del
   15-dic: "con el sistema de los sellos" (LIQUIDAR). Diferencia: LIQUIDAR lee texto; aquí se mide tinta en una zona.
2. Documentos completos por expediente: decir "no localizado" (nunca "no existe"), con reglas de NOMBRES (Ev/09 G1).
3. Fecha del informe final: constatarla y avisar si no coincide con la terminación (terminación anticipada) y si el
   acta de liquidación no lo refleja (saldo por ejecutar > 0, formato "terminación anticipada" v04, Ev/26).

## Cómo lo hace hoy (según Ev/04, Ev/10 y hilo NOMBRES; [POR CONFIRMAR])
- Contratos nuevos: descarga de SECOP nombrando con PEGADOR, divide la etapa precontractual, abre cada PDF y revisa
  firmas, fecha del acta de inicio y valores de CDP/RP; después comprime (siempre después de firmas).
- Informes: tras renombrar, abre cada informe y revisa firmas y peso. Finales (informe + acta) en final\<cuenta>.
  Si ve terminación anticipada, corrige la fecha en el Prototipo. Antes de liquidar revisa primero esas actas.

## Relacionado en otros frentes
- E19 LIQUIDAR (su hilo): ETAPA DE CIERRE; pregunta abierta "etapa 1 requiere informe final o solo acta".
- LIQUIDAR ya lee saldo, formato y fecha del acta; DIFERENCIAS ya cruza informe final + acta con ESTADO JURIDICO.
- NOMBRES ARCHIVAR ya avisa documento faltante en la tanda de contratos; COMPRIMIR va después de firmas.
- Prototipo: hoja Novedades (8 terminaciones anticipadas), FECHA TERMINACION ACTUAL.
- G1 de ChatGPT (Ev/09): prueba con 100-200 documentos clasificados a mano; peor error = dar por firmada una zona vacía.
- Mediciones pendientes: tanda de contratos nuevos (NOMBRES), CRUCE, primera tanda LIQUIDAR 1.1.0.

## Preguntas a Diego (2026-12-18)
1. Firmas: qué documentos y qué firmas en cada uno. 2. Cuándo (en la tanda o también expedientes del año).
3. Qué hace si falta una. 4. Qué fecha del informe final mira y contra qué la compara. 5. Qué hace si no coincide.
6. Lista de documentos obligatorios por tipo (directa / CP) y en qué momento revisarla.
