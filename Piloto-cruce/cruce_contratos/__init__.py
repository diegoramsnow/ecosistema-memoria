"""CRUCE de contratos nuevos: SECOP (Datos Abiertos) + base de Neyla -> Carga_Contratos del Prototipo.

Determinista, sin IA, sin red. Solo lee los archivos de entrada y escribe un Excel nuevo.
"""
from .nucleo import (  # noqa: F401
    VERSION, CABECERA_CARGA, normalizar_referencia, normalizar_presupuestal, leer_fecha, leer_valor,
    leer_secop, leer_neyla, leer_prototipo, leer_dependencias, cruzar, exportar, ejecutar,
)
