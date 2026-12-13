"""Núcleo del CRUCE (Evidencias/22 del repo ecosistema-memoria)."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Iterable

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

VERSION = "0.2.0"
NIT_ENTIDAD = "890203242"

# Columnas A:Y de la hoja Carga_Contratos del Prototipo (fila 3), en el mismo orden.
CABECERA_CARGA = [
    "ID Contrato", "Referencia del Contrato", "Descripcion del Proceso", "Fecha de Firma",
    "Fecha de Inicio del Contrato", "Fecha de Fin del Contrato", "TipoDocProveedor", "Documento Proveedor",
    "Proveedor Adjudicado", "Valor del Contrato", "Secop interno", "Secop externo", "Nombre supervisor",
    "DIRECCION O GESTOR", "RUBRO PRESUPUESTAL", "NUMERO DE CDP", "VALOR CDP X AÑO", "FECHA EXPEDICION DE CDP",
    "NUMERO DE RP", "FECHA EXPEDICION RP", "siao", "ESTADO JURIDICO", "ESTADO PLATAFORMA", "ESTADO DOCUMENTAL",
    "OBSERVACION",
]

ENLACE_INTERNO = (
    "https://www.secop.gov.co/CO1ContractsManagement/Tendering/ProcurementContractEdit/View?docUniqueIdentifier={uid}"
    "&prevCtxUrl=https%3a%2f%2fwww.secop.gov.co%3a443%2fCO1ContractsManagement%2fTendering%2f"
    "ProcurementContractManagement%2fIndex&prevCtxLbl=Contratos+"
)

MESES = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
}

# Tipos de línea en la hoja REVISAR
T_FECHA = "Fecha distinta"
T_VALOR = "Valor distinto"
T_CDP_MAYOR = "CDP mayor que el contrato (liberación pendiente)"
T_ILEGIBLE = "Dato que no se pudo leer"
T_VARIOS = "Varios números en una celda"
T_RP_REPETIDO = "RP repetido"
T_DUPLICADO = "Referencia repetida en SECOP"
T_SUPERVISOR = "Supervisor con encargo o distinto"
T_DEPENDENCIA = "Dependencia fuera de la lista"


def _sin_tildes(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _clave_columna(s: object) -> str:
    return re.sub(r"[^A-Z0-9]", "", _sin_tildes(str(s or "")).upper())


def _texto(v: object) -> str:
    if v is None:
        return ""
    return re.sub(r"\s+", " ", str(v).replace("\xa0", " ")).strip()


# ---------------------------------------------------------------- normalización
_REF_CP = re.compile(r"C\W*P\W*(TC|SC|PC)\W*0*(\d{1,3})(?!\d)(?:\W{0,3}(20\d{2})(?!\d))?", re.I)
_REF_DIR = re.compile(r"^\D*?0*(\d{1,4})\s*[-–]\s*(20\d{2})")


def normalizar_referencia(texto: object, vigencia: int | None = None) -> str | None:
    """«CP TC 1-2026», «CPTC 001-2026», «cp-tc-001-2026» -> «CP-TC-001-2026»; «1-2026» -> «001-2026».

    Si no trae año usa `vigencia`. Devuelve None si no hay un número de contrato claro.
    """
    s = _texto(texto)
    if not s:
        return None
    m = _REF_CP.search(s)
    if m:
        anio = m.group(3) or (str(vigencia) if vigencia else None)
        base = f"CP-{m.group(1).upper()}-{int(m.group(2)):03d}"
        return f"{base}-{anio}" if anio else base
    m = _REF_DIR.match(s)
    if m and int(m.group(1)) > 0:
        num = int(m.group(1))
        return f"{num:03d}-{m.group(2)}" if num < 1000 else None
    m = re.fullmatch(r"0*(\d{1,3})", s)
    if m and vigencia and int(m.group(1)) > 0:
        return f"{int(m.group(1)):03d}-{vigencia}"
    return None


def normalizar_presupuestal(texto: object) -> tuple[str | None, list[str]]:
    """CDP o RP: «26-00189» se deja igual; «2600189» -> «26-00189». Devuelve (primero, todos)."""
    s = _texto(texto)
    if not s or s.upper() in {"N/A", "NA"}:
        return None, []
    numeros = []
    for m in re.finditer(r"(\d{2})\s*-\s*(\d{3,6})|(?<!\d)(\d{2})(\d{5})(?!\d)", s):
        if m.group(1):
            numeros.append(f"{m.group(1)}-{m.group(2).zfill(5)}")
        else:
            numeros.append(f"{m.group(3)}-{m.group(4)}")
    return (numeros[0] if numeros else None), numeros


def leer_fecha(v: object) -> date | None:
    """datetime, «15 de enero de 2026», «15/01/2026», «2026-01-15». None si no se puede leer."""
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = _sin_tildes(_texto(v)).lower()
    if not s:
        return None
    m = re.search(r"(\d{1,2})\s*(?:de\s+|-|/|\s)\s*([a-z]+)\s*(?:de\s+|del\s+|-|/|\s)\s*(\d{4})", s)
    if m and m.group(2) in MESES:
        return _fecha_segura(int(m.group(3)), MESES[m.group(2)], int(m.group(1)))
    m = re.search(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", s)
    if m:
        return _fecha_segura(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _fecha_segura(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def _fecha_segura(a: int, m: int, d: int) -> date | None:
    try:
        return date(a, m, d)
    except ValueError:
        return None


def leer_valor(v: object) -> int | None:
    """Número, «($12.000.000)», «DOCE MILLONES ... M/CTE ($12.000.000)», «12000000». None si no hay cifra."""
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return int(round(v))
    s = _texto(v)
    if not s:
        return None
    cand = re.findall(r"\$\s*([\d.,]+)", s) or re.findall(r"(?<![\w.])(\d{1,3}(?:[.,]\d{3})+|\d{4,})(?![\w])", s)
    if not cand:
        return None
    num = cand[-1]
    num = re.sub(r"[.,](\d{1,2})$", "", num) if re.search(r"[.,]\d{3}", num) else num  # quita centavos «,00»
    num = re.sub(r"[.,]", "", num)
    return int(num) if num.isdigit() else None


# ---------------------------------------------------------------- lectura
def _hojas(path: Path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    return wb


def _filas_con_cabecera(ws, clave_obligatoria: str, max_busqueda: int = 15):
    filas = ws.iter_rows(values_only=True)
    previas = []
    for _ in range(max_busqueda):
        try:
            fila = next(filas)
        except StopIteration:
            return None, []
        if any(_clave_columna(c) == clave_obligatoria for c in fila):
            return [(_clave_columna(c)) for c in fila], filas
        previas.append(fila)
    return None, []


@dataclass
class FilaSecop:
    uid: str
    referencia: str
    datos: dict


@dataclass
class FilaNeyla:
    referencia: str
    fila_excel: int
    datos: dict


def leer_secop(path: str | Path, vigencia: int) -> tuple[dict[str, list[FilaSecop]], list[str]]:
    """Lee el export de Datos Abiertos (sin depurar). Devuelve {referencia: [filas]} y avisos."""
    wb = _hojas(Path(path))
    avisos: list[str] = []
    for ws in wb.worksheets:
        cab, filas = _filas_con_cabecera(ws, "REFERENCIADELCONTRATO")
        if cab:
            break
    else:
        raise ValueError("El archivo de SECOP no tiene la columna «Referencia del Contrato».")
    pos = {c: i for i, c in enumerate(cab) if c}
    for oblig in ("IDCONTRATO", "REFERENCIADELCONTRATO"):
        if oblig not in pos:
            raise ValueError(f"Falta la columna {oblig} en el archivo de SECOP.")

    def g(f, clave):
        i = pos.get(clave)
        return f[i] if i is not None and i < len(f) else None

    salida: dict[str, list[FilaSecop]] = {}
    sin_ref = 0
    for f in filas:
        if not any(f):
            continue
        nit = _texto(g(f, "NITENTIDAD"))
        if nit and NIT_ENTIDAD not in nit:
            continue
        ref = normalizar_referencia(g(f, "REFERENCIADELCONTRATO"))
        if not ref or not ref.endswith(str(vigencia)):
            if not ref:
                sin_ref += 1
            continue
        uid = _texto(g(f, "IDCONTRATO"))
        datos = {
            "uid": uid,
            "referencia_original": _texto(g(f, "REFERENCIADELCONTRATO")),
            "descripcion": _texto(g(f, "DESCRIPCIONDELPROCESO")),
            "firma": leer_fecha(g(f, "FECHADEFIRMA")),
            "inicio": leer_fecha(g(f, "FECHADEINICIODELCONTRATO")),
            "fin": leer_fecha(g(f, "FECHADEFINDELCONTRATO")),
            "tipo_doc": _texto(g(f, "TIPODOCPROVEEDOR")),
            "documento": _texto(g(f, "DOCUMENTOPROVEEDOR")),
            "proveedor": _texto(g(f, "PROVEEDORADJUDICADO")),
            "valor": leer_valor(g(f, "VALORDELCONTRATO")),
            "url": _texto(g(f, "URLPROCESO")),
            "supervisor": _texto(g(f, "NOMBRESUPERVISOR")),
            "estado": _texto(g(f, "ESTADOCONTRATO")),
        }
        salida.setdefault(ref, []).append(FilaSecop(uid, ref, datos))
    if sin_ref:
        avisos.append(f"{sin_ref} filas de SECOP sin número de contrato reconocible (no se usan).")
    return salida, avisos


def _hoja_neyla(wb, vigencia: int, hoja: str | None):
    if hoja:
        return wb[hoja]
    objetivo = _clave_columna(f"CONTRATOS {vigencia}")
    for ws in wb.worksheets:
        if _clave_columna(ws.title) == objetivo:
            return ws
    raise ValueError(f"La base de Neyla no tiene la hoja «CONTRATOS {vigencia}».")


def leer_neyla(path: str | Path, vigencia: int, hoja: str | None = None) -> tuple[dict[str, list[FilaNeyla]], list[str]]:
    wb = _hojas(Path(path))
    ws = _hoja_neyla(wb, vigencia, hoja)
    filas_it = ws.iter_rows(values_only=True)
    cab = None
    n = 0
    for fila in filas_it:
        n += 1
        claves = [_clave_columna(c) for c in fila]
        if any(k.startswith("NUMERODECONSECUTIVO") for k in claves):
            cab = claves
            break
        if n > 15:
            break
    if not cab:
        raise ValueError("La base de Neyla no tiene la columna «NÚMERO DE CONSECUTIVO».")

    def col(*prefijos: str) -> int | None:
        for p in prefijos:
            for i, k in enumerate(cab):
                if k.startswith(p):
                    return i
        return None

    c = {
        "ref": col("NUMERODECONSECUTIVO"), "direccion": col("DIRECCIONOGESTOR"), "responsable": col("RESPONSABLETECNICO"),
        "objeto": col("OBJETOCONTRACTUAL"), "rubro": col("RUBROPRESUPUESTAL"), "cdp": col("NUMERODECDP"),
        "valor_cdp": col("VALORCDP"), "fecha_cdp": col("FECHAEXPEDICIONDECDP"), "rp": col("NUMERODERP"),
        "fecha_rp": col("FECHAEXPEDICIONRP"), "firma": col("FECHASUSCRIPCIONCONTRATO"), "inicio": col("INICIODELCONTRATO"),
        "fin": col("FINALIZACIONDELCONTRATO"), "valor": col("VALORTOTALDELCONTRATO"),
    }
    faltan = [k for k, v in c.items() if v is None]
    avisos = [f"Base de Neyla: no encontré las columnas {', '.join(faltan)}."] if faltan else []

    def g(f, k):
        i = c[k]
        return f[i] if i is not None and i < len(f) else None

    salida: dict[str, list[FilaNeyla]] = {}
    for f in filas_it:
        n += 1
        if not f or not any(f):
            continue
        crudo = g(f, "ref")
        ref = normalizar_referencia(crudo, vigencia)
        if not ref:
            continue
        cdp, cdps = normalizar_presupuestal(g(f, "cdp"))
        rp, rps = normalizar_presupuestal(g(f, "rp"))
        datos = {
            "referencia_original": _texto(crudo),
            "direccion": _texto(g(f, "direccion")), "responsable": _texto(g(f, "responsable")),
            "objeto": _texto(g(f, "objeto")), "rubro": _texto(g(f, "rubro")),
            "cdp": cdp, "cdps": cdps, "cdp_crudo": _texto(g(f, "cdp")),
            "valor_cdp": leer_valor(g(f, "valor_cdp")), "valor_cdp_crudo": _texto(g(f, "valor_cdp")),
            "fecha_cdp": leer_fecha(g(f, "fecha_cdp")), "fecha_cdp_crudo": _texto(g(f, "fecha_cdp")),
            "rp": rp, "rps": rps, "rp_crudo": _texto(g(f, "rp")),
            "fecha_rp": leer_fecha(g(f, "fecha_rp")), "fecha_rp_crudo": _texto(g(f, "fecha_rp")),
            "firma": leer_fecha(g(f, "firma")), "firma_crudo": _texto(g(f, "firma")),
            "inicio": leer_fecha(g(f, "inicio")), "inicio_crudo": _texto(g(f, "inicio")),
            "fin": leer_fecha(g(f, "fin")),
            "valor": leer_valor(g(f, "valor")), "valor_crudo": _texto(g(f, "valor")),
        }
        salida.setdefault(ref, []).append(FilaNeyla(ref, n, datos))
    return salida, avisos


def leer_prototipo(path: str | Path) -> tuple[set[str], set[str], dict[str, str]]:
    """Del Prototipo (hoja Contratos): referencias cargadas, UIDs cargados y {RP: referencia}."""
    wb = _hojas(Path(path))
    ws = wb["Contratos"]
    cab, filas = _filas_con_cabecera(ws, "IDCONTRATO")
    if not cab:
        raise ValueError("El Prototipo no tiene la columna «ID CONTRATO» en la hoja Contratos.")
    i_ref, i_uid = cab.index("IDCONTRATO"), (cab.index("UID") if "UID" in cab else None)
    i_rp = cab.index("RP") if "RP" in cab else None
    refs, uids, rps = set(), set(), {}
    for f in filas:
        ref = normalizar_referencia(f[i_ref]) if i_ref < len(f) else None
        if not ref:
            continue
        refs.add(ref)
        if i_uid is not None and f[i_uid]:
            uids.add(_texto(f[i_uid]))
        if i_rp is not None:
            rp, _ = normalizar_presupuestal(f[i_rp])
            if rp:
                rps[rp] = ref
    return refs, uids, rps


def leer_dependencias(path: str | Path) -> set[str]:
    """Lista oficial de dependencias = valores de la columna «Direccion» del Prototipo (decisión D-16)."""
    ws = _hojas(Path(path))["Contratos"]
    cab, filas = _filas_con_cabecera(ws, "IDCONTRATO")
    if not cab or "DIRECCION" not in cab:
        return set()
    i = cab.index("DIRECCION")
    return {_clave_columna(f[i]) for f in filas if i < len(f) and _texto(f[i])}


# ---------------------------------------------------------------- cruce
@dataclass
class Resultado:
    para_pegar: list[list] = field(default_factory=list)
    revisar: list[dict] = field(default_factory=list)
    no_encontrados: list[dict] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    resumen: dict = field(default_factory=dict)


def _orden(ref: str) -> tuple:
    m = re.match(r"(?:CP-(\w\w)-)?(\d+)-(\d{4})", ref)
    if not m:
        return (9, ref)
    return (1 if m.group(1) else 0, m.group(1) or "", int(m.group(2)))


def _elegir_secop(filas: list[FilaSecop]) -> FilaSecop:
    """Si SECOP repite la referencia, prefiere la que tiene fecha de firma y no está cancelada."""
    def puntaje(f: FilaSecop):
        e = f.datos["estado"].lower()
        return (f.datos["firma"] is not None, "cancel" not in e, f.datos["valor"] or 0)
    return sorted(filas, key=puntaje, reverse=True)[0]


def _palabras(s: str) -> set[str]:
    return {w for w in re.findall(r"[A-Z]{3,}", _sin_tildes(s).upper())}


def cruzar(secop: dict[str, list[FilaSecop]], neyla: dict[str, list[FilaNeyla]], cargados: set[str],
           uids_cargados: set[str] | None = None, rps_cargados: dict[str, str] | None = None,
           tolerancia_dias: int = 0, dependencias: set[str] | None = None) -> Resultado:
    uids_cargados = uids_cargados or set()
    rps_cargados = rps_cargados or {}
    r = Resultado()

    def rev(ref, tipo, campo, secop_v="", neyla_v="", nota=""):
        r.revisar.append({"contrato": ref, "tipo": tipo, "campo": campo,
                          "secop": _fmt(secop_v), "neyla": _fmt(neyla_v), "nota": nota})

    nuevos = sorted((set(secop) | set(neyla)) - cargados, key=_orden)
    rps_lote: dict[str, str] = {}
    for ref in nuevos:
        s_filas, n_filas = secop.get(ref), neyla.get(ref)
        if s_filas and not n_filas:
            s = _elegir_secop(s_filas)
            if s.uid in uids_cargados:
                continue
            r.no_encontrados.append({"contrato": ref, "esta_en": "Solo SECOP", "detalle": s.datos["proveedor"],
                                     "nota": "Falta en la base de Neyla: pedirle los datos o revisar el número."})
            continue
        if n_filas and not s_filas:
            n = n_filas[0]
            r.no_encontrados.append({"contrato": ref, "esta_en": "Solo base de Neyla",
                                     "detalle": f"fila {n.fila_excel}",
                                     "nota": "No aparece en Datos Abiertos: puede que SECOP aún no lo publique o lo oculte."})
            continue
        s = _elegir_secop(s_filas)
        if s.uid in uids_cargados:
            continue
        if len(s_filas) > 1:
            rev(ref, T_DUPLICADO, "Referencia", f"{len(s_filas)} filas", "",
                f"Se usó {s.uid}. Otros: " + ", ".join(x.uid for x in s_filas if x is not s))
        if len(n_filas) > 1:
            rev(ref, T_DUPLICADO, "Referencia", "", f"{len(n_filas)} filas en Neyla",
                "Se usó la primera fila: " + str(n_filas[0].fila_excel))
        n = n_filas[0]
        sd, nd = s.datos, n.datos
        # comparaciones
        for campo, cs, cn in (("Fecha de firma", "firma", "firma"), ("Fecha de inicio", "inicio", "inicio")):
            vs, vn = sd[cs], nd[cn]
            if vn is None and nd.get(cn + "_crudo"):
                rev(ref, T_ILEGIBLE, campo, vs, nd[cn + "_crudo"])
            elif vs and vn and abs((vs - vn).days) > tolerancia_dias:
                rev(ref, T_FECHA, campo, vs, vn)
        if nd["valor"] is None and nd["valor_crudo"]:
            rev(ref, T_ILEGIBLE, "Valor del contrato", sd["valor"], nd["valor_crudo"])
        elif sd["valor"] is not None and nd["valor"] is not None and sd["valor"] != nd["valor"]:
            rev(ref, T_VALOR, "Valor del contrato", sd["valor"], nd["valor"],
                f"Diferencia: {_fmt(abs(sd['valor'] - nd['valor']))}. Se dejó el de Neyla (valor inicial); "
                "SECOP puede traer el valor con adiciones.")
        valor_contrato = nd["valor"] if nd["valor"] is not None else sd["valor"]
        if nd["valor_cdp"] is None and nd["valor_cdp_crudo"]:
            rev(ref, T_ILEGIBLE, "Valor CDP", "", nd["valor_cdp_crudo"])
        elif nd["valor_cdp"] and valor_contrato and nd["valor_cdp"] > valor_contrato:
            rev(ref, T_CDP_MAYOR, "Valor CDP", valor_contrato, nd["valor_cdp"],
                f"Liberar {_fmt(nd['valor_cdp'] - valor_contrato)} (informativo, no es error)")
        for campo, k in (("Número de CDP", "cdp"), ("Número de RP", "rp")):
            if not nd[k] and nd[k + "_crudo"]:
                rev(ref, T_ILEGIBLE, campo, "", nd[k + "_crudo"])
            elif len(nd[k + "s"]) > 1:
                rev(ref, T_VARIOS, campo, "", nd[k + "_crudo"], f"Se usó {nd[k]}")
        for campo, k in (("Fecha CDP", "fecha_cdp"), ("Fecha RP", "fecha_rp")):
            if nd[k] is None and nd[k + "_crudo"] and nd[k + "_crudo"].upper() not in {"N/A", "NA"}:
                rev(ref, T_ILEGIBLE, campo, "", nd[k + "_crudo"])
        if nd["rp"]:
            otro = rps_cargados.get(nd["rp"]) or rps_lote.get(nd["rp"])
            if otro and otro != ref:
                rev(ref, T_RP_REPETIDO, "Número de RP", "", nd["rp"], f"También está en {otro}")
            rps_lote.setdefault(nd["rp"], ref)
        resp = nd["responsable"]
        if resp and ("ENCARG" in resp.upper() or (sd["supervisor"] and not (_palabras(resp) & _palabras(sd["supervisor"])))):
            rev(ref, T_SUPERVISOR, "Supervisor", sd["supervisor"], resp, "Se dejó el de Neyla; cámbialo si no es el original.")
        if dependencias and nd["direccion"] and _clave_columna(nd["direccion"]) not in dependencias:
            rev(ref, T_DEPENDENCIA, "Dirección o gestor", "", nd["direccion"],
                "No coincide con ninguna dependencia del Prototipo: escribe la correcta antes de pegar.")
        r.para_pegar.append([
            sd["uid"], ref, nd["objeto"] or sd["descripcion"], sd["firma"] or nd["firma"], sd["inicio"] or nd["inicio"],
            sd["fin"] or nd["fin"], sd["tipo_doc"], sd["documento"], sd["proveedor"], valor_contrato,
            ENLACE_INTERNO.format(uid=sd["uid"]) if sd["uid"] else "", sd["url"], resp or sd["supervisor"],
            nd["direccion"], nd["rubro"], nd["cdp"], nd["valor_cdp"], nd["fecha_cdp"], nd["rp"], nd["fecha_rp"],
            "", "", "", "", "",
        ])
    r.resumen = {
        "nuevos_para_pegar": len(r.para_pegar),
        "con_algo_que_revisar": len({x["contrato"] for x in r.revisar}),
        "lineas_revisar": len(r.revisar),
        "no_encontrados": len(r.no_encontrados),
        "ya_cargados_en_prototipo": len((set(secop) | set(neyla)) & cargados),
    }
    return r


def _fmt(v) -> str:
    if v is None or v == "":
        return ""
    if isinstance(v, (date, datetime)):
        return v.strftime("%d/%m/%Y")
    if isinstance(v, int):
        return f"{v:,}".replace(",", ".")
    return str(v)


# ---------------------------------------------------------------- salida
def exportar(res: Resultado, destino: str | Path) -> Path:
    destino = Path(destino)
    wb = openpyxl.Workbook()
    neg = Font(bold=True)
    fondo = PatternFill("solid", fgColor="DDEBF7")

    ws = wb.active
    ws.title = "PARA PEGAR"
    ws.append(CABECERA_CARGA)
    for f in res.para_pegar:
        ws.append(f)
    for c in ws[1]:
        c.font, c.fill = neg, fondo
    for fila in ws.iter_rows(min_row=2):
        for i in (3, 4, 5, 17, 19):
            fila[i].number_format = "DD/MM/YYYY"
        for i in (9, 16):
            fila[i].number_format = "#,##0"
    ws.freeze_panes = "A2"

    wr = wb.create_sheet("REVISAR")
    wr.append(["CONTRATO", "QUÉ PASA", "CAMPO", "SECOP", "NEYLA", "NOTA", "DECISIÓN DE DIEGO"])
    for x in res.revisar:
        wr.append([x["contrato"], x["tipo"], x["campo"], x["secop"], x["neyla"], x["nota"], ""])
    for c in wr[1]:
        c.font, c.fill = neg, fondo
    wr.freeze_panes = "A2"

    wn = wb.create_sheet("NO ENCONTRADOS")
    wn.append(["CONTRATO", "ESTÁ EN", "DETALLE", "QUÉ HACER"])
    for x in res.no_encontrados:
        wn.append([x["contrato"], x["esta_en"], x["detalle"], x["nota"]])
    for c in wn[1]:
        c.font, c.fill = neg, fondo

    wi = wb.create_sheet("RESUMEN")
    wi.append([f"CRUCE {VERSION}", datetime.now().strftime("%d/%m/%Y %H:%M")])
    for k, v in res.resumen.items():
        wi.append([k.replace("_", " ").capitalize(), v])
    for a in res.avisos:
        wi.append(["Aviso", a])
    wi.append([])
    wi.append(["Cómo seguir", "Copia las filas de PARA PEGAR (sin el título) y pégalas desde la fila 4 de Carga_Contratos. "
               "Antes, mira REVISAR: cada línea es algo que debes decidir tú."])
    for w in (ws, wr, wn, wi):
        for col in w.columns:
            largo = max(len(str(c.value or "")) for c in col[:200])
            w.column_dimensions[col[0].column_letter].width = min(max(10, largo + 2), 60)
        for fila in w.iter_rows(min_row=2):
            for c in fila:
                c.alignment = Alignment(vertical="top")
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
    return destino


def ejecutar(secop_path, neyla_path, prototipo_path, destino, vigencia: int, hoja_neyla: str | None = None) -> Resultado:
    secop, a1 = leer_secop(secop_path, vigencia)
    neyla, a2 = leer_neyla(neyla_path, vigencia, hoja_neyla)
    refs, uids, rps = leer_prototipo(prototipo_path)
    res = cruzar(secop, neyla, refs, uids, rps, dependencias=leer_dependencias(prototipo_path))
    res.avisos = a1 + a2
    exportar(res, destino)
    return res
