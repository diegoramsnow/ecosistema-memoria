"""Identifica el contrato y la cuenta de un nombre de Egresos."""

from __future__ import annotations

import re


_NOMBRE = re.compile(
    r"^((?:CP-(?:TC|SC|PC)-)?[0-9]{3}-[0-9]{4})"
    r"(?:\s+(E[0-9]{2}|EFINAL|NA))?(?=\s|\.pdf$|$)",
    re.IGNORECASE,
)
_PARTE = re.compile(r"\s+PARTE\s+([2-9]|[1-9][0-9]+)$", re.IGNORECASE)


def separar_parte_egreso(nombre_sin_extension: str) -> tuple[str, str | None]:
    """Separa un sufijo PARTE n de un nombre sin extensión o una cuenta."""
    parte = _PARTE.search(nombre_sin_extension)
    if parte is None:
        return nombre_sin_extension, None
    return nombre_sin_extension[:parte.start()], parte[1]


def contrato_y_cuenta_egreso(nombre: str) -> tuple[str | None, str | None]:
    """Identifica contrato y cuenta, incluidos los nombres con ABONO o PARTE n."""
    entrada = _NOMBRE.match(nombre.strip().upper())
    if entrada is None:
        return None, None
    contrato, cuenta = entrada.groups()
    return contrato, cuenta if cuenta != "NA" else None
