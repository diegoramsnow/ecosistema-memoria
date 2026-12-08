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
