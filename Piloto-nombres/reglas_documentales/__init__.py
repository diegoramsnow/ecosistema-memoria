"""Reglas documentales de la Clínica Girón: nombres y rutas sin IA.

Traduce a código las reglas «Nombrar contratos», «Nombrar informes»,
«Extraer números de egresos» y «Nombrar egresos» que Diego usaba en ChatGPT.
Las funciones de lectura consultan fuentes locales. NOMBRES guarda su anotación
de Egresos y publica un aviso con el siguiente comprobante.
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
    grupo_informe_desde_ruta,
    normalizar_contrato,
    procesar_contratos,
    procesar_egresos,
    procesar_informes,
    tipo_documento,
)
from .gidi import (  # noqa: F401,E402
    ARCHIVO_REGISTRO,
    FilaGidi,
    IndiceCdpRp,
    Tramo,
    comprobante_de_pdf,
    egresos_desde_gidi,
    escribir_aviso_visible,
    filtrar_nuevos,
    guardar_registro,
    leer_gidi,
    leer_prototipo,
    leer_registro,
    leer_relacionador,
    leer_sia,
    informe_sia_mas_reciente,
    nombre_lote,
    nombres_por_pagina,
    plan_descarga,
    punto_de_partida,
    resolver_contrato,
    siguiente_comprobante,
    tramo_de_archivo,
    ultimo_procesado,
    ultimo_procesado_en,
    verificar_frontera,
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
