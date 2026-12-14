"""Reglas documentales de la Clínica Girón: nombres y rutas sin IA.

Traduce a código las reglas «Nombrar contratos», «Nombrar informes»,
«Extraer números de egresos» y «Nombrar egresos» que Diego usaba en ChatGPT.
Todas las funciones son puras (no tocan disco) salvo `indice_desde_disco`.
Regla de oro: una fila de entrada produce exactamente una fila de salida;
lo que no se reconoce con certeza queda vacío y marcado, nunca inventado.
"""

from .nucleo import (  # noqa: F401
    marcar_repetidos,
    Config,
    Resultado,
    extraer_cuenta,
    contrato_desde_concepto,
    indice_expedientes,
    indice_desde_disco,
    nombrar_contrato,
    nombrar_egreso,
    nombrar_informe,
    normalizar_contrato,
    procesar_contratos,
    procesar_egresos,
    procesar_informes,
    tipo_documento,
)
from .gidi import (  # noqa: F401,E402
    FilaGidi,
    IndiceCdpRp,
    egresos_desde_gidi,
    filtrar_nuevos,
    leer_gidi,
    leer_prototipo,
    leer_relacionador,
    leer_sia,
    informe_sia_mas_reciente,
    leer_registro,
    guardar_registro,
    siguiente_comprobante,
    escribir_aviso_visible,
    punto_de_partida,
    verificar_frontera,
    Tramo,
    plan_descarga,
    tramo_de_archivo,
    nombres_por_pagina,
    comprobante_de_pdf,
    nombre_lote,
    resolver_contrato,
    ultimo_procesado,
    ultimo_procesado_en,
)
from .archivar import (  # noqa: F401,E402  (etapa P5, Ev/28)
    leer_numeros,
    lista_pegador,
    texto_para_portapapeles,
    LISTAS_DESCARGA,
    PATRON_DIRECTO,
    PATRON_CP,
    indice_varios,
    plan_archivar_contratos,
    plan_archivar_informes,
    PERFILES,
    argumentos_ghostscript,
    necesita_comprimir,
    decidir,
    partes_necesarias,
    nombre_parte,
)
