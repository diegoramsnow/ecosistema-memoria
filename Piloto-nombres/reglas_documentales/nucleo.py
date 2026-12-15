"""Núcleo de reglas. Python 3.10+, solo biblioteca estándar."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path, PureWindowsPath
from typing import Iterable, Sequence

from .nombres_egreso import separar_parte_egreso

# ---------------------------------------------------------------------------
# Configuración (lo que Diego puede cambiar sin tocar código)
# ---------------------------------------------------------------------------


@dataclass
class Config:
    vigencia: int = 2026
    raiz_expedientes: str = r"C:\Users\ASUS\Documents\Contratos 2026"
    ruta_organizar: str = (
        r"C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON"
        r"\Contratos 2026\Egresos en proceso\2026\EN PROCESO\Organizar"
    )
    sub_precontractual: str = "01_Precontractual"
    sub_contractual: str = "02_Contractual"
    sub_ejecucion: str = "03_Ejecucion_y_Cuentas"
    # Formas aprobadas para los nuevos documentos.
    tipos: dict[str, str] = field(default_factory=lambda: dict(TIPOS_CANONICOS))
    separador_parte: str = "_"  # Diego: «_Parte1» (Ev/28, 2026-12-14)
    # Informes sin año: «430-InformeAct-05.pdf» (confirmado por Diego 2026-12-14, Ev/28).
    vigencia_en_informes: bool = False
    # Agregar vigencia al nombre de documentos contractuales («484-2026 Contrato.pdf»).
    vigencia_en_contratos: bool = False
    # Documentos que van a 02_Contractual; el resto a 01_Precontractual.
    contractuales: tuple[str, ...] = ("contrato", "acta_inicio", "designacion")


TIPOS_CANONICOS = {
    "contrato": "Contrato",
    "acta_inicio": "Acta de inicio",
    "cdp": "CDP",
    "rp": "RP",
    "estudios_previos": "Estudios previos",
    "etapa_precontractual": "Etapa precontractual",
    "designacion": "Designación de supervisor",  # con tilde: así nombra Diego desde nov. 2026 (Ev/28)
    "evaluacion": "Evaluacion",
    "invitacion": "Invitacion",
    "oferta": "Oferta",
    "seleccion": "Seleccion",
    "adicionales": "Adicionales",
}

# Sinónimos (sin tildes, minúsculas) → clave canónica. El orden importa:
# se prueban de más específico a más general.
SINONIMOS: list[tuple[str, str]] = [
    (r"etapa\s*pre\s*-?\s*contractual|pre\s*-?\s*contractual", "etapa_precontractual"),
    (r"estudios?\s*previos?|estudio\s*previo", "estudios_previos"),
    (r"designacion(\s*de)?\s*(la\s*)?supervi|designacion|supervisor", "designacion"),
    (r"acta\s*(de\s*)?inicio|inicio", "acta_inicio"),
    (r"\bcdp\b|disponibilidad", "cdp"),
    (r"\brp\b|registro\s*presupuestal", "rp"),
    (r"evaluaci?on", "evaluacion"),
    (r"invitaci?on", "invitacion"),
    (r"selecci?on|adjudicaci?on", "seleccion"),
    (r"oferta|propuesta", "oferta"),
    (r"adicional|adicion|otrosi|modificatori", "adicionales"),
    (r"contrato|minuta", "contrato"),
]


@dataclass
class Resultado:
    """Una fila de salida."""

    nombre: str = ""          # nombre nuevo, vacío si no aplica
    destino: str = ""         # ruta de carpeta destino, si se calcula
    estado: str = "VACIO"     # OK | REVISAR | VACIO
    motivo: str = ""
    extra: str = ""           # dato auxiliar (p. ej. subcarpeta de cuenta)

    def __iter__(self):  # permite desempaquetar en pruebas
        yield from (self.nombre, self.destino, self.estado, self.motivo)


# ---------------------------------------------------------------------------
# Utilidades de texto
# ---------------------------------------------------------------------------


def _sin_tildes(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


def _limpio(texto: str) -> str:
    return re.sub(r"\s+", " ", _sin_tildes(str(texto or "")).lower()).strip()


def _quitar_extension(nombre: str) -> str:
    base = str(nombre or "").strip()
    while re.search(r"\.pdf\s*$", base, re.I):
        base = re.sub(r"\.pdf\s*$", "", base, flags=re.I).rstrip()
    return base


_CP = re.compile(r"\bC\.?\s*P\.?[\s\-_.]*(TC|SC|PC|T\.?C|S\.?C|P\.?C)[\s\-_.]*0*(\d{1,3})(?!\d)", re.I)
_VIG = r"(?:[\s\-_]*(?:20)?(\d{2}))?"


def normalizar_contrato(texto: str, vigencia: int | None = None, *, con_vigencia: bool = False) -> str | None:
    """Devuelve «001», «CP-TC-015» (o con «-2026» si con_vigencia) o None.

    Reconoce: «1», «09», «484», «2.001» (error típico de contratistas = 001),
    «001-2026», «052 - 2026», «CPTC 1», «CP TC 15», «cp-tc-033-2026».
    No inventa: si no hay número claro devuelve None.
    """
    s = str(texto or "").strip()
    if not s:
        return None
    m = _CP.search(s)
    if m:
        clase = m.group(1).upper().replace(".", "")
        num = int(m.group(2))
        base = f"CP-{clase}-{num:03d}"
        resto = s[m.end():]
        anio = _anio_siguiente(resto)
    else:
        s2 = re.sub(r"(?<!\d)\d\.(\d{3})(?!\d)", r"\1", s)  # 2.001 -> 001
        m = re.match(r"^\s*0*(\d{1,3})(?!\d)", s2)
        if not m:
            m = re.search(r"(?:contrato|doc:?)\s*(?:n[°ºo.]*\s*)?0*(\d{1,3})(?!\d)", _limpio(s2))
            if not m:
                return None
        num = int(m.group(1))
        if num == 0:
            return None
        base = f"{num:03d}"
        anio = _anio_siguiente(s2[m.end():] if m.re.pattern.startswith("^") else "")
    if con_vigencia:
        anio_final = anio or vigencia
        if anio_final is None:
            return base
        return f"{base}-{anio_final}"
    return base


def _anio_siguiente(resto: str) -> int | None:
    m = re.match(r"^\s*[-_ ]\s*(20\d{2})(?!\d)", resto)
    return int(m.group(1)) if m else None


def tipo_documento(texto: str) -> str | None:
    """Clave canónica del tipo documental presente en el texto, o None."""
    t = _limpio(_quitar_extension(texto))
    t = _CP.sub(" ", t).replace("_", " ")
    for patron, clave in SINONIMOS:
        if re.search(patron, t):
            return clave
    return None


# ---------------------------------------------------------------------------
# Regla 1 · Nombrar contratos
# ---------------------------------------------------------------------------


def nombrar_contrato(nombre_archivo: str, contexto: str | None = None, cfg: Config | None = None) -> Resultado:
    """Nombre normalizado de un documento contractual.

    `contexto` es el encabezado de grupo o la carpeta padre (p. ej. «Contratos»,
    «Actas de inicio»): se usa cuando el nombre del archivo no trae el tipo.
    """
    cfg = cfg or Config()
    base = _quitar_extension(nombre_archivo)
    if not base:
        return Resultado(motivo="fila vacía")
    contrato = normalizar_contrato(base, cfg.vigencia, con_vigencia=cfg.vigencia_en_contratos)
    clave = tipo_documento(base) or (tipo_documento(contexto) if contexto else None)
    if contrato is None:
        return Resultado(motivo="sin número de contrato identificable")
    if clave is None:
        return Resultado(estado="REVISAR", motivo="no se reconoce el tipo de documento")
    parte = re.search(r"parte\s*0*(\d+)", _limpio(base))
    sufijo = f"{cfg.separador_parte}Parte{parte.group(1)}" if parte else ""
    nombre = f"{contrato} {cfg.tipos[clave]}{sufijo}.pdf"
    sub = cfg.sub_contractual if clave in cfg.contractuales else cfg.sub_precontractual
    return Resultado(nombre=nombre, estado="OK", extra=sub)


def marcar_repetidos(resultados: list[Resultado]) -> list[Resultado]:
    """Si dos filas terminarían con el mismo nombre en la misma carpeta, las
    pasa a REVISAR: nunca se debe sobrescribir un archivo."""
    vistos: dict[tuple[str, str, str], list[int]] = {}
    for i, r in enumerate(resultados):
        if r.nombre:
            vistos.setdefault((r.destino.lower(), r.extra.lower(), r.nombre.lower()), []).append(i)
    for filas in vistos.values():
        if len(filas) > 1:
            for i in filas:
                r = resultados[i]
                r.estado = "REVISAR"
                r.motivo = (r.motivo + "; " if r.motivo else "") + "nombre repetido en el mismo lote"
    return resultados


def procesar_contratos(filas: Sequence[tuple[str, str | None]], cfg: Config | None = None) -> list[Resultado]:
    """Filas (nombre, carpeta_o_encabezado). Si una fila no trae extensión ni
    número y sí un tipo, se toma como encabezado de grupo para las siguientes."""
    cfg = cfg or Config()
    salida: list[Resultado] = []
    encabezado: str | None = None
    for nombre, carpeta in filas:
        texto = str(nombre or "").strip()
        es_archivo = bool(re.search(r"\.pdf\s*$", texto, re.I))
        if texto and not es_archivo and normalizar_contrato(texto) is None and tipo_documento(texto):
            encabezado = texto
            salida.append(Resultado(motivo="encabezado de grupo"))
            continue
        salida.append(nombrar_contrato(texto, carpeta or encabezado, cfg))
    return marcar_repetidos(salida)


# ---------------------------------------------------------------------------
# Regla 2 · Nombrar informes
# ---------------------------------------------------------------------------


def grupo_informe_desde_ruta(ruta: str, raiz: str | None = None) -> str:
    """Grupo de un informe según sus carpetas (Ev/30, tanda real 2026-12-15).

    Diego guarda los finales en «final\\<cuenta>\\» para controlar cuántos informes van
    hasta el final. Si alguna carpeta entre `raiz` y el archivo es FINAL (o ACTAS), manda
    esa; si no, la carpeta inmediata (número de cuenta). Sin `raiz`, mira hasta 3 niveles.
    """
    partes = list(PureWindowsPath(str(ruta)).parent.parts)
    if raiz:
        base = list(PureWindowsPath(str(raiz)).parts)
        if [p.lower() for p in partes[:len(base)]] == [p.lower() for p in base]:
            partes = partes[len(base):]
        else:
            partes = partes[-3:]
    else:
        partes = partes[-3:]
    for carpeta in reversed(partes):
        t = _limpio(carpeta)
        if re.search(r"acta|liq", t):
            return "ACTAS"
        if re.search(r"\bfinal(es)?\b", t):
            return "FINAL"
    return partes[-1] if partes else ""


def _grupo_informe(grupo: str | None) -> tuple[str, str] | None:
    """('InformeAct', '01') | ('InformeAct', 'Final') | ('ActaLiq', 'Final')."""
    g = _limpio(grupo or "")
    if not g:
        return None
    if re.search(r"acta|liq", g):
        return ("ActaLiq", "Final")
    if "final" in g:
        return ("InformeAct", "Final")
    m = re.fullmatch(r"(?:cuenta|informe|cta)?\s*n?[°ºo.]*\s*0*(\d{1,2})", g)
    if m and int(m.group(1)) > 0:
        return ("InformeAct", f"{int(m.group(1)):02d}")
    return None


def nombrar_informe(nombre_archivo: str, grupo: str | None, cfg: Config | None = None) -> Resultado:
    """`grupo` = carpeta o columna de agrupación: «1», «2», «FINAL», «ACTAS»."""
    cfg = cfg or Config()
    base = _quitar_extension(nombre_archivo)
    if not base:
        return Resultado(motivo="fila vacía")
    contrato = normalizar_contrato(base, cfg.vigencia, con_vigencia=cfg.vigencia_en_informes)
    if contrato is None:
        return Resultado(motivo="sin número de contrato identificable")
    # El nombre del archivo puede traer su propio tipo (acta de liquidación, final).
    g = _grupo_informe(grupo)
    propio = _limpio(base)
    if re.search(r"acta\s*(de\s*)?liq|actaliq|liquidacion", propio):
        g = ("ActaLiq", "Final")
    elif g is None and "final" in propio:
        g = ("InformeAct", "Final")
    if g is None:
        return Resultado(estado="REVISAR", motivo="no se sabe el número de informe")
    tipo, num = g
    parte = re.search(r"parte\s*0*(\d+)", propio)
    sufijo = f"{cfg.separador_parte}Parte{parte.group(1)}" if parte else ""
    return Resultado(nombre=f"{contrato}-{tipo}-{num}{sufijo}.pdf", estado="OK")


def procesar_informes(filas: Sequence[tuple[str, str | None]], cfg: Config | None = None) -> list[Resultado]:
    """Filas (nombre, grupo). Una fila sin .pdf que es solo un grupo
    («2», «FINAL», «ACTAS») cambia el grupo vigente y sale vacía."""
    cfg = cfg or Config()
    salida: list[Resultado] = []
    grupo_vigente: str | None = None
    for nombre, grupo in filas:
        texto = str(nombre or "").strip()
        if texto and not re.search(r"\.pdf\s*$", texto, re.I) and _grupo_informe(texto) and grupo in (None, ""):
            grupo_vigente = texto
            salida.append(Resultado(motivo="encabezado de grupo"))
            continue
        salida.append(nombrar_informe(texto, grupo or grupo_vigente, cfg))
    return marcar_repetidos(salida)


# ---------------------------------------------------------------------------
# Regla 3 · Extraer números de cuenta de egresos
# ---------------------------------------------------------------------------

ORDINALES = {
    "primera": 1, "segunda": 2, "tercera": 3, "cuarta": 4, "quinta": 5, "sexta": 6,
    "septima": 7, "setima": 7, "octava": 8, "novena": 9, "decima": 10,
    "undecima": 11, "decimoprimera": 11, "duodecima": 12, "decimosegunda": 12,
}
ORD_ABONO = {"primer": 1, "primero": 1, "segundo": 2, "tercer": 3, "tercero": 3, "cuarto": 4}

_N = r"(?:n\s*[°ºo]?\s*\.?|no\.?|num(?:ero)?\.?|nro\.?|#)?\s*"
_CUENTA = re.compile(r"\b(?:cuenta|cta|cuota)\s*(?:de\s*cobro\s*)?" + _N + r"0*(\d{1,2})(?!\d)")
_CUENTA_ORD = re.compile(r"\b(" + "|".join(ORDINALES) + r")\s+(?:cuenta|cta)\b")
_FINAL = re.compile(r"\b(?:cuenta|cta|pago|liquidacion)\b[^,;*]{0,40}\bfinal\b|\bfinal\b[^,;*]{0,15}\b(?:cuenta|cta)\b|\by\s+final\b|\bultima\s+cuenta\b")
_ABONO_N = re.compile(r"\bpago\s*0*(\d)\s*de\s*\d\b|\babono\s*" + _N + r"0*(\d)\b|\b(" + "|".join(ORD_ABONO) + r")\s+abono\b")
_ABONO = re.compile(r"\babono|pago\s*parcial|pago\s*\d\s*de\s*\d")


def extraer_cuenta(concepto: str) -> str:
    """«7», «FINAL», «7 ABONO 1», «6 ABONO» o «NA».

    No decide si hay contrato: eso lo hace quien llama (fila vacía si no hay).
    """
    t = _limpio(concepto)
    # Se descartan fragmentos que no son la cuenta del contrato pagado.
    t = re.sub(r"\b(cg|cp|cd|cdp|rp)\s*\d{2}-\d{3,5}", " ", t)
    t = re.sub(r"vigencia\s*20\d{2}.*?(?=cuenta|$)", " ", t) if "pagos de vigencia" in t else t
    numero: int | None = None
    m = _CUENTA.search(t)
    if m:
        numero = int(m.group(1))
    else:
        m = _CUENTA_ORD.search(t)
        if m:
            numero = ORDINALES[m.group(1)]
    final = bool(_FINAL.search(t))
    abono_txt = None
    ma = _ABONO_N.search(t)
    if ma:
        n = ma.group(1) or ma.group(2) or ORD_ABONO.get(ma.group(3) or "", None)
        abono_txt = f"ABONO {int(n)}" if n else "ABONO"
    elif _ABONO.search(t):
        abono_txt = "ABONO"
    if final:
        base = "FINAL"
    elif numero is not None and numero > 0:
        base = str(numero)
    else:
        return "NA"
    return f"{base} {abono_txt}" if abono_txt else base


_DOC = re.compile(r"(?:contrato|doc)\s*[:\-]?\s*(?:doc\s*:?\s*)?((?:c\.?\s*p\.?[\s\-]*(?:tc|sc|pc)[\s\-]*)?\d{1,3}\s*-\s*20\d{2})", re.I)


def contrato_desde_concepto(concepto: str, vigencia: int = 2026) -> str | None:
    """Contrato citado en el concepto («DOC: 419-2026») o None."""
    t = _sin_tildes(str(concepto or ""))
    for m in _DOC.finditer(t):
        c = normalizar_contrato(m.group(1), vigencia, con_vigencia=True)
        if c:
            return c
    return None


# ---------------------------------------------------------------------------
# Regla 4 · Nombrar egresos (nombre + rutas)
# ---------------------------------------------------------------------------

_CUENTA_NOMBRE = re.compile(r"(FINAL|NA|\d{1,2})(?:\s+(ABONO(?:\s+\d)?))?")


def _mm_dd(fecha: object) -> str | None:
    if isinstance(fecha, (datetime, date)):
        return f"{fecha.month:02d}-{fecha.day:02d}"
    s = str(fecha or "").strip()
    if not s:
        return None
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return f"{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    m = re.match(r"^(\d{1,2})[/-](\d{1,2})[/-](\d{2,4})$", s)
    if m:  # dd/mm/aaaa o dd-mm-aaaa (formato de GIDI y de Colombia)
        return f"{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
             "septiembre", "octubre", "noviembre", "diciembre"]
    m = re.match(r"^(\d{1,2})\s+de\s+([a-z]+)", _limpio(s))
    if m and m.group(2) in meses:
        return f"{meses.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}"
    return None


def nombrar_egreso(
    contrato: str | None,
    cuenta: str | None,
    fecha: object,
    cfg: Config | None = None,
    indice: dict[str, str] | None = None,
) -> Resultado:
    """Nombre `[CONTRATO] [E##|EFINAL|NA] [MM-DD] [ABONO n] [PARTE n].pdf`, ruta intermedia
    (Organizar\\<cuenta>) en `destino` y ruta definitiva del expediente en `extra`."""
    cfg = cfg or Config()
    c = normalizar_contrato(contrato or "", cfg.vigencia, con_vigencia=True)
    if not c:
        return Resultado(motivo="sin contrato: egreso no contractual o no identificado")
    mmdd = _mm_dd(fecha)
    if not mmdd:
        return Resultado(estado="REVISAR", motivo="fecha no reconocida")
    cu = str(cuenta or "").strip().upper().replace("N/A", "NA")
    cuenta_base, parte = separar_parte_egreso(cu)
    m = _CUENTA_NOMBRE.fullmatch(cuenta_base)
    if not m:
        return Resultado(estado="REVISAR", motivo=f"cuenta no reconocida: {cuenta!r}")
    base, abono = m.group(1), m.group(2) or ""
    codigo = "EFINAL" if base == "FINAL" else "NA" if base == "NA" else f"E{int(base):02d}"
    sufijos = (f" {abono}" if abono else "") + (f" PARTE {parte}" if parte else "")
    nombre = f"{c} {codigo} {mmdd}{sufijos}.pdf"
    sub = "FINAL" if base == "FINAL" else ("" if base == "NA" else str(int(base)))
    intermedia = str(PureWindowsPath(cfg.ruta_organizar) / sub) if sub else ""
    estado, motivo = ("OK", "")
    if base == "NA":
        estado, motivo = "REVISAR", "contrato identificado sin número de cuenta"
    if abono == "ABONO":
        estado, motivo = "REVISAR", "abono sin consecutivo"
    definitiva = ""
    if indice is not None:
        carpeta = indice.get(c)
        if carpeta:
            definitiva = str(PureWindowsPath(carpeta) / cfg.sub_ejecucion)
        else:
            estado, motivo = "REVISAR", (motivo + "; " if motivo else "") + "no existe carpeta del contrato"
    return Resultado(nombre=nombre, destino=intermedia, estado=estado, motivo=motivo, extra=definitiva)


def procesar_egresos(
    filas: Sequence[tuple[str | None, str | None, object]],
    cfg: Config | None = None,
    indice: dict[str, str] | None = None,
) -> tuple[list[Resultado], list[str]]:
    """Filas (contrato, concepto_o_cuenta, fecha). Si el segundo campo es un
    concepto largo se extrae la cuenta; si ya es «7 ABONO 1 PARTE 2» se usa tal cual.
    Devuelve (resultados, cuentas_únicas_ordenadas)."""
    cfg = cfg or Config()
    res: list[Resultado] = []
    cuentas: set[str] = set()
    for contrato, texto, fecha in filas:
        t = str(texto or "").strip()
        cuenta_base, _ = separar_parte_egreso(t.upper().replace("N/A", "NA"))
        cuenta = t if _CUENTA_NOMBRE.fullmatch(cuenta_base) else extraer_cuenta(t)
        if not str(contrato or "").strip() and t and len(t) > 15:
            contrato = contrato_desde_concepto(t, cfg.vigencia)
        r = nombrar_egreso(contrato, cuenta, fecha, cfg, indice)
        res.append(r)
        if r.nombre and cuenta.split()[0].upper() not in ("NA",):
            cuentas.add(cuenta.split()[0].upper())
    orden = sorted((c for c in cuentas if c.isdigit()), key=int) + (["FINAL"] if "FINAL" in cuentas else [])
    return marcar_repetidos(res), orden


# ---------------------------------------------------------------------------
# Índice de expedientes (ruta definitiva sin inventar contratistas)
# ---------------------------------------------------------------------------


def indice_expedientes(nombres_carpeta: Iterable[str], raiz: str, vigencia: int = 2026) -> dict[str, str]:
    """{«001-2026»: «…\\001-2026 - GIROSALUD IPS SAS»}. Una carpeta cuyo número
    aparece dos veces se excluye (ambigua). Excepción conocida: CP-TC-001-2025
    contiene el contrato CP-TC-001-2026."""
    vistos: dict[str, list[str]] = {}
    for nombre in nombres_carpeta:
        m = re.match(r"^\s*((?:CP[\s\-]*[A-Z]{2}[\s\-]*)?\d{1,3})\s*-\s*(20\d{2})", nombre, re.I)
        if not m:
            continue
        base = normalizar_contrato(m.group(1))
        if not base:
            continue
        anio = int(m.group(2))
        if base == "CP-TC-001" and anio == 2025 and vigencia == 2026:
            anio = vigencia
        clave = f"{base}-{anio}"
        vistos.setdefault(clave, []).append(str(PureWindowsPath(raiz) / nombre))
    return {k: v[0] for k, v in vistos.items() if len(v) == 1}


def indice_desde_disco(raiz: str | Path, vigencia: int = 2026) -> dict[str, str]:
    p = Path(raiz)
    return indice_expedientes((d.name for d in p.iterdir() if d.is_dir()), str(raiz), vigencia)
