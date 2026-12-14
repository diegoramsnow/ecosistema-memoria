"""Lee el texto (OCR) de un acta de liquidación y propone fecha del acta, saldo por ejecutar y valor total.

No decide nada: cada propuesta lleva cómo se obtuvo, para que Diego la confirme en el visor.
"""
from __future__ import annotations

import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from datetime import date

MESES = {
    "ENE": 1, "FEB": 2, "MAR": 3, "ABR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AGO": 8,
    "SEP": 9, "SET": 9, "OCT": 10, "NOV": 11, "DIC": 12,
}
_MES_RE = r"(ENE\w*|FEB\w*|MAR\w*|ABR\w*|MAY\w*|JUN\w*|JUL\w*|AGO\w*|SEP\w*|SET\w*|OCT\w*|NOV\w*|DIC\w*)"
NUMEROS = {
    "UNO": 1, "UN": 1, "PRIMERO": 1, "DOS": 2, "TRES": 3, "CUATRO": 4, "CINCO": 5, "SEIS": 6, "SIETE": 7,
    "OCHO": 8, "NUEVE": 9, "DIEZ": 10, "ONCE": 11, "DOCE": 12, "TRECE": 13, "CATORCE": 14, "QUINCE": 15,
    "DIECISEIS": 16, "DIECISIETE": 17, "DIECIOCHO": 18, "DIECINUEVE": 19, "VEINTE": 20, "VEINTIUNO": 21,
    "VEINTIUN": 21, "VEINTIDOS": 22, "VEINTITRES": 23, "VEINTICUATRO": 24, "VEINTICINCO": 25,
    "VEINTISEIS": 26, "VEINTISIETE": 27, "VEINTIOCHO": 28, "VEINTINUEVE": 29, "TREINTA": 30,
}

# Frases del acta donde va la fecha de expedición (texto o sello).
_ANCLAS_FECHA = (
    r"EN GIR\w*N[^\n]{0,15}?(?:A LOS|EL D\wA)",       # «En Girón, Santander, a los … / el día …»
    r"PRESENTADA EL D\w{1,2}A",                      # «Acta Final presentada el día …»
    r"NUMERAL ANTERIOR(?: A LOS| EL D\wA)?",          # «… del que trata el numeral anterior a los …»
    r"SE FIRMA EN EL MUNICIPIO[^\n]{0,40}?A LOS",     # terminación anticipada
)


def _plano(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().upper()
    return s


def _fecha(a: int, m: int, d: int) -> date | None:
    try:
        return date(a, m, d)
    except ValueError:
        return None


def _anio(txt: str) -> int | None:
    m = re.search(r"(20\d{2})", txt)
    if m:
        return int(m.group(1))
    m = re.search(r"(?<!\d)(\d{2})(?!\d)", txt)
    return 2000 + int(m.group(1)) if m else None


def fechas_en(fragmento: str) -> list[date]:
    """Fechas que se pueden leer en un trozo corto de texto (después de una ancla)."""
    t = _plano(fragmento)
    t_comp = re.sub(r"(?<=\d)[ ]+(?=\d)", "", t)          # «0 4 DIC» -> «04 DIC», «2 3 / 1 0» -> «23 / 10»
    out: list[date] = []
    # 1) «10 de marzo del 2026», «cinco (5) días del mes de marzo del 2026», «24 NOV 2026»
    for m in re.finditer(r"(?:(\d{1,2})|([A-Z]+))?\s*(?:\(\s*(\d{1,2})\s*\))?[^0-9]{0,30}?" + _MES_RE +
                         r"[^0-9]{0,12}(20\d{2}|\d{2})?", t_comp):
        dia = m.group(3) or m.group(1)
        if not dia and m.group(2):
            dia = NUMEROS.get(m.group(2))
        if not dia:
            continue
        mes = MESES.get(m.group(4)[:3])
        anio = int(m.group(5)) if m.group(5) and len(m.group(5)) == 4 else (2000 + int(m.group(5)) if m.group(5) else None)
        if mes and anio:
            f = _fecha(anio, mes, int(dia))
            if f:
                out.append(f)
    # 2) sellos numéricos «05/11/26», «23 / 10 / 2026»
    for m in re.finditer(r"(\d{1,2})\s*[/\-\.]\s*(\d{1,2})\s*[/\-\.]\s*(20\d{2}|\d{2})(?!\d)", t_comp):
        a = int(m.group(3)) if len(m.group(3)) == 4 else 2000 + int(m.group(3))
        f = _fecha(a, int(m.group(2)), int(m.group(1)))
        if f:
            out.append(f)
    return out


def candidatos_fecha(texto: str) -> list[date]:
    t = _plano(texto)
    cands: list[date] = []
    for ancla in _ANCLAS_FECHA:
        for m in re.finditer(ancla, t):
            cands += fechas_en(t[m.end(): m.end() + 70])[:1]
    return cands


def _montos(s: str) -> list[int]:
    vals = []
    for m in re.finditer(r"\$\s*([\d][\d\.\,\s]{2,16}\d)", s):
        digitos = re.sub(r"[^\d]", "", re.split(r",\d{2}(?!\d)", m.group(1))[0])
        if digitos:
            vals.append(int(digitos))
    return vals


@dataclass
class Lectura:
    formato: str = ""                 # «MUTUO ACUERDO» o «TERMINACION ANTICIPADA»
    fecha: date | None = None
    fecha_votos: int = 0
    fechas_vistas: list[date] = field(default_factory=list)
    saldo: int | None = None
    saldo_como: str = ""              # «leído», «leído (saldo a favor)», «cero leído», «no leído»
    valor_total: int | None = None


def leer_acta(texto: str, terminacion: date | None = None, hoy: date | None = None) -> Lectura:
    t = _plano(texto)
    r = Lectura()
    r.formato = "TERMINACION ANTICIPADA" if "SALDO POR EJECUTAR" in t or "SALDO A FAVOR" in t else "MUTUO ACUERDO"
    # fecha: voto entre las anclas, descartando las imposibles
    cands = candidatos_fecha(texto)
    if terminacion:
        cands = [c for c in cands if (c - terminacion).days >= -40]
    if hoy:
        cands = [c for c in cands if c <= hoy]
    r.fechas_vistas = cands
    if cands:
        r.fecha, r.fecha_votos = Counter(cands).most_common(1)[0]
    # saldo
    for linea in t.splitlines():
        if re.search(r"SALDO\s*(PEND\w*\s*)?POR\s*E\w{4,8}", linea.replace(" ", " ")) or "SALDOPEND" in linea:
            vals = _montos(linea)
            if vals:
                r.saldo, r.saldo_como = vals[-1], "leído"
                break
            if re.search(r"CERO|\(\s*\$?\s*0\s*\)|\$\s*0(?!\d)|:\s*-?0-?\s*$|:\s*0\b", linea):
                r.saldo, r.saldo_como = 0, "cero leído"
                break
    if r.saldo is None:
        m = re.search(r"SALDO A FAVOR[^$]{0,200}\(\s*\$\s*([\d\.\,]+)\s*\)", t, re.S)
        if m:
            r.saldo, r.saldo_como = int(re.sub(r"[^\d]", "", m.group(1))), "leído (saldo a favor)"
    if r.saldo is None:
        r.saldo_como = "no leído"
    # valor total
    for linea in t.splitlines():
        if "VALOR TOTAL DEL" in linea:
            vals = _montos(linea)
            if vals:
                r.valor_total = vals[0]
            break
    return r
