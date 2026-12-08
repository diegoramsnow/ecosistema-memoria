"""Egresos de GIDI sin trabajo manual previo (encargo E03).

1. `ultimo_procesado` / `filtrar_nuevos`: deja solo los comprobantes posteriores
   al último lote ya trabajado (lo que Diego hoy borra a mano).
2. `IndiceCdpRp` + `resolver_contrato`: pone el número de contrato a partir del
   CDP ("CD 26-…") y el RP ("CP 26-…") del concepto (lo que hoy hace el
   Relacionador CDP). El "DOC:" del concepto queda como control.

La lectura de Excel (openpyxl) vive en las funciones `leer_*`; el resto es
lógica pura y se prueba sin archivos.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Sequence

from .nucleo import Config, Resultado, contrato_desde_concepto, normalizar_contrato, procesar_egresos

_COMPROBANTE = re.compile(r"\b(\d\d)-(\d{5})\b")
_LOTE = re.compile(r"(\d\d-\d{5})\s*a\s*(\d\d-\d{5})", re.I)
_CD = re.compile(r"\bCD\s*(\d\d-\d{5})\b")
_CP = re.compile(r"\bCP\s*(\d\d-\d{5})\b")


def _clave(comprobante: object) -> tuple[int, int] | None:
    m = _COMPROBANTE.search(str(comprobante or ""))
    return (int(m.group(1)), int(m.group(2))) if m else None


# ---------------------------------------------------------------------------
# 1 · Quitar lo ya procesado
# ---------------------------------------------------------------------------


def ultimo_procesado(nombres: Iterable[str]) -> str | None:
    """Mayor comprobante final entre nombres de lote «26-02411 a 26-02432…».
    Así nombra Diego hoy cada BUS ya trabajado."""
    mejor: str | None = None
    for nombre in nombres:
        m = _LOTE.search(str(nombre))
        if m and (mejor is None or _clave(m.group(2)) > _clave(mejor)):
            mejor = m.group(2)
    return mejor


def ultimo_procesado_en(carpeta: str | Path) -> str | None:
    p = Path(carpeta)
    return ultimo_procesado(x.name for x in p.iterdir()) if p.is_dir() else None


def filtrar_nuevos(filas: Sequence["FilaGidi"], ultimo: str | None) -> list["FilaGidi"]:
    """Filas con comprobante mayor que `ultimo`, en el orden de GIDI.
    Sin `ultimo` devuelve todas."""
    tope = _clave(ultimo) if ultimo else None
    if tope is None:
        return list(filas)
    return [f for f in filas if (_clave(f.comprobante) or (0, 0)) > tope]


def nombre_lote(filas: Sequence["FilaGidi"]) -> str:
    """Nombre sugerido para guardar el BUS: «26-02433 a 26-02456»."""
    claves = [f.comprobante for f in filas if _clave(f.comprobante)]
    if not claves:
        return ""
    return f"{min(claves, key=_clave)} a {max(claves, key=_clave)}"


# ---------------------------------------------------------------------------
# 2 · Contrato desde CDP / RP
# ---------------------------------------------------------------------------


@dataclass
class IndiceCdpRp:
    """CDP y RP → contratos. Un número con varios contratos es ambiguo."""

    rp: dict[str, set[str]] = field(default_factory=dict)
    cdp: dict[str, set[str]] = field(default_factory=dict)
    cdp_extra: dict[str, set[str]] = field(default_factory=dict)  # SIA Observa o Relacionador (adiciones)
    rp_extra: dict[str, set[str]] = field(default_factory=dict)  # SIA Observa (adiciones)

    def agregar(self, tabla: dict[str, set[str]], numero: object, contrato: object, vigencia: int) -> None:
        n = _COMPROBANTE.search(str(numero or ""))
        c = normalizar_contrato(str(contrato or ""), vigencia, con_vigencia=True)
        if n and c:
            tabla.setdefault(n.group(0), set()).add(c)


@dataclass
class FilaGidi:
    comprobante: str
    fecha: object
    concepto: str
    contrato_a: str = ""  # lo que Diego haya escrito en la columna A, si es un contrato
    anulado: bool = False


def resolver_contrato(fila: FilaGidi, indice: IndiceCdpRp, vigencia: int = 2026) -> tuple[str | None, str, str]:
    """(contrato, fuente, aviso). Orden: columna A escrita por Diego, RP del
    Prototipo, CDP del Prototipo, RP y CDP de SIA Observa (o Relacionador), DOC del concepto.
    Si el DOC de GIDI dice otro contrato, se avisa (GIDI tiene errores de digitación)."""
    doc = contrato_desde_concepto(fila.concepto, vigencia)
    a = normalizar_contrato(fila.contrato_a, vigencia, con_vigencia=True) if fila.contrato_a else None
    if a:
        return a, "columna A", (f"GIDI dice DOC {doc}" if doc and doc != a else "")
    cd = _CD.search(fila.concepto or "")
    cp = _CP.search(fila.concepto or "")
    candidatos = [
        ("RP del Prototipo", indice.rp.get(cp.group(1)) if cp else None),
        ("CDP del Prototipo", indice.cdp.get(cd.group(1)) if cd else None),
        ("RP de SIA Observa", indice.rp_extra.get(cp.group(1)) if cp else None),
        ("CDP de SIA Observa o Relacionador", indice.cdp_extra.get(cd.group(1)) if cd else None),
    ]
    for fuente, s in candidatos:
        if not s:
            continue
        if len(s) == 1:
            c = next(iter(s))
            return c, fuente, (f"GIDI dice DOC {doc}; {fuente} dice {c}" if doc and doc != c else "")
        if doc in s:  # varios contratos con el mismo número: el DOC desempata
            return doc, f"{fuente} + DOC", ""
    if doc:
        return doc, "DOC del concepto", ""
    return None, "", ""


def egresos_desde_gidi(
    filas: Sequence[FilaGidi],
    indice: IndiceCdpRp,
    cfg: Config | None = None,
    indice_carpetas: dict[str, str] | None = None,
) -> tuple[list[Resultado], list[str]]:
    """Nombre, rutas y cuentas para cada fila (mismo orden). Las avisos de
    contrato o de anulado pasan la fila a REVISAR."""
    cfg = cfg or Config()
    resueltos = [resolver_contrato(f, indice, cfg.vigencia) for f in filas]
    res, cuentas = procesar_egresos(
        [(c or "", f.concepto, f.fecha) for f, (c, _, _) in zip(filas, resueltos)], cfg, indice_carpetas
    )
    for r, f, (c, fuente, aviso) in zip(res, filas, resueltos):
        notas = []
        if f.anulado:
            notas.append("comprobante ANULADO en GIDI")
        if aviso:
            notas.append(aviso)
        if notas and r.nombre:
            r.estado = "REVISAR"
            r.motivo = "; ".join(([r.motivo] if r.motivo else []) + notas)
        if c and fuente:
            r.motivo = (r.motivo + "; " if r.motivo else "") + f"contrato por {fuente}"
    return res, cuentas


# ---------------------------------------------------------------------------
# Lectura de archivos (openpyxl, solo lectura)
# ---------------------------------------------------------------------------


def _norm(t: object) -> str:
    return re.sub(r"\s+", " ", str(t or "")).strip().upper()


def leer_gidi(ruta: str | Path) -> list[FilaGidi]:
    """Informe «Consulta de documentos» de GIDI: encabezado en la fila donde
    aparecen Documento, Fecha y Concepto (hoy la 7). Columnas por nombre."""
    from openpyxl import load_workbook

    libro = load_workbook(ruta, read_only=True, data_only=True)
    try:
        filas = libro.active.iter_rows(values_only=True)
        col: dict[str, int] = {}
        for fila in filas:
            nombres = [_norm(x) for x in fila]
            if "DOCUMENTO" in nombres and "CONCEPTO" in nombres and "FECHA" in nombres:
                col = {n: nombres.index(n) for n in ("DOCUMENTO", "FECHA", "CONCEPTO", "ANULADO") if n in nombres}
                break
        if not col:
            raise ValueError("No encontré los encabezados Documento, Fecha y Concepto en el Excel de GIDI.")
        salida: list[FilaGidi] = []
        for fila in filas:
            if not fila or not any(x not in (None, "") for x in fila):
                continue
            a = str(fila[0] or "").strip()
            anul = col.get("ANULADO")
            salida.append(FilaGidi(
                comprobante=str(fila[col["DOCUMENTO"]] or "").strip(),
                fecha=fila[col["FECHA"]],
                concepto=str(fila[col["CONCEPTO"]] or "").strip(),
                contrato_a=a if normalizar_contrato(a) else "",
                anulado=anul is not None and _norm(fila[anul]) in ("S", "SI"),
            ))
        return salida
    finally:
        libro.close()


def leer_prototipo(ruta: str | Path, indice: IndiceCdpRp | None = None, vigencia: int = 2026) -> IndiceCdpRp:
    """Hoja Contratos del Prototipo (solo lectura): ID CONTRATO, # CDP, # RP y,
    si existen, # CDP VF y # RP VF."""
    from openpyxl import load_workbook

    indice = indice or IndiceCdpRp()
    libro = load_workbook(ruta, read_only=True, data_only=True, keep_vba=False)
    try:
        hoja = libro["Contratos"]
        filas = hoja.iter_rows(values_only=True)
        col: dict[str, int] = {}
        for fila in filas:
            nombres = [_norm(x) for x in fila]
            if "ID CONTRATO" in nombres and "# CDP" in nombres:
                col = {n: i for i, n in enumerate(nombres) if n}
                break
        if not col:
            raise ValueError("La hoja Contratos del Prototipo no tiene ID CONTRATO y # CDP.")
        for fila in filas:
            c = fila[col["ID CONTRATO"]]
            for nombre, tabla in (("# RP", indice.rp), ("# RP VF", indice.rp), ("# CDP", indice.cdp), ("# CDP VF", indice.cdp)):
                if nombre in col:
                    indice.agregar(tabla, fila[col[nombre]], c, vigencia)
        return indice
    finally:
        libro.close()


def leer_relacionador(ruta: str | Path, indice: IndiceCdpRp | None = None, vigencia: int = 2026) -> IndiceCdpRp:
    """Hoja «BASE CDP-CONTRATO» del Relacionador (columnas CDP y N.º DE CONTRATO)."""
    from openpyxl import load_workbook

    indice = indice or IndiceCdpRp()
    libro = load_workbook(ruta, read_only=True, data_only=True)
    try:
        hoja = libro["BASE CDP-CONTRATO"]
        for fila in hoja.iter_rows(values_only=True):
            if fila and len(fila) >= 2:
                indice.agregar(indice.cdp_extra, fila[0], fila[1], vigencia)
        return indice
    finally:
        libro.close()


def leer_sia(ruta: str | Path, indice: IndiceCdpRp | None = None, vigencia: int = 2026) -> IndiceCdpRp:
    """«Informe_Contratos_Extendido» de SIA Observa, tal como se descarga:
    columnas CÓDIGO CONTRATO, CDPS y RPS (varios números separados por espacio)."""
    from openpyxl import load_workbook

    indice = indice or IndiceCdpRp()
    libro = load_workbook(ruta, read_only=True, data_only=True)
    try:
        filas = libro.worksheets[0].iter_rows(values_only=True)
        col: dict[str, int] = {}
        for fila in filas:
            nombres = [_norm(x).replace(" ", "") for x in fila]
            if "CÓDIGOCONTRATO" in nombres and "CDPS" in nombres:
                col = {n: nombres.index(n) for n in ("CÓDIGOCONTRATO", "CDPS", "RPS") if n in nombres}
                break
        if not col:
            raise ValueError("El informe de SIA Observa no tiene las columnas CÓDIGO CONTRATO y CDPS.")
        for fila in filas:
            if not fila:
                continue
            contrato = fila[col["CÓDIGOCONTRATO"]]
            for nombre, tabla in (("CDPS", indice.cdp_extra), ("RPS", indice.rp_extra)):
                if nombre in col:
                    for numero in _COMPROBANTE.findall(str(fila[col[nombre]] or "")):
                        indice.agregar(tabla, "-".join(numero), contrato, vigencia)
        return indice
    finally:
        libro.close()


def informe_sia_mas_reciente(carpeta: str | Path) -> Path | None:
    """El «Informe_Contratos_Extendido*.xlsx» más nuevo (por fecha de modificación)
    de la carpeta fija donde Diego los guarda. Ignora temporales de Excel (~$)."""
    p = Path(carpeta)
    if not p.is_dir():
        return None
    candidatos = [x for x in p.glob("*.xlsx") if not x.name.startswith("~$") and "extendido" in x.name.casefold()]
    return max(candidatos, key=lambda x: x.stat().st_mtime, default=None)
