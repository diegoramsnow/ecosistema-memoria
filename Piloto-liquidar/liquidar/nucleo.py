"""Núcleo de LIQUIDAR (Evidencias/25-26): pendientes, valores, propuesta por acta y Excel para SIA.

El reconocimiento de texto (OCR) y el visor los pone Codex en Windows; este núcleo recibe el texto ya leído.
Sin IA, sin internet. El núcleo no escribe en el Prototipo: solo dice QUÉ celdas cambiar (lista de Cambio, validada);
la escritura la hace la ventana, con el Excel cerrado y copia de respaldo antes (E18, Evidencias/29).
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

import openpyxl
from openpyxl.styles import Font, PatternFill

from .lector import Lectura, leer_acta

VERSION = "0.2.0"
LISTO, CONFIRMAR = "LISTO", "CONFIRMAR"


def _clave(s: object) -> str:
    return re.sub(r"[^A-Z0-9]", "", unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().upper())


def normalizar_contrato(texto: object) -> str | None:
    """«090-2026 - NOMBRE» -> «090-2026»; «CP TC 14 2026» -> «CP-TC-014-2026»."""
    s = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode().upper()
    m = re.search(r"C\W*P\W*(TC|SC|PC)\W*0*(\d{1,3})(?!\d)\W{0,3}(20\d{2})", s)
    if m:
        return f"CP-{m.group(1)}-{int(m.group(2)):03d}-{m.group(3)}"
    m = re.match(r"^\D*?0*(\d{1,4})\s*[-–]\s*(20\d{2})", s)
    if m:
        return f"{int(m.group(1)):03d}-{m.group(2)}"
    return None


def _a_fecha(v) -> date | None:
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    m = re.match(r"\s*(\d{4})[/-](\d{1,2})[/-](\d{1,2})", str(v or ""))
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    return None


def _a_entero(v) -> int | None:
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)):
        return int(round(v))
    d = re.sub(r"[^\d]", "", re.split(r",\d{2}(?!\d)", str(v))[0])
    return int(d) if d else None


# ------------------------------------------------------------------ entradas
COL_JURIDICO, COL_PLATAFORMA, COL_FECHA_LIQ = "ESTADO JURIDICO", "ESTADO PLATAFORMA", "FECHA APROBACION LIQUIDACION"
TERMINADO, LIQUIDADO = "TERMINADO", "LIQUIDADO"


@dataclass
class Contrato:
    ref: str
    estado_plataforma: str = ""
    valor_actual: int | None = None
    terminacion: date | None = None
    estado_juridico: str = ""
    fecha_liquidacion: date | None = None     # FECHA APROBACION LIQUIDACION: con fecha = ya liquidado en SIA
    fila: int | None = None                   # fila de Excel en la hoja Contratos (1 = primera)
    contratista: str = ""


def leer_prototipo(path) -> dict[str, Contrato]:
    """Hoja Contratos del Prototipo (leer siempre una copia)."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        filas = wb["Contratos"].iter_rows(values_only=True)
        cab, fila_cab = None, 0
        for n in range(1, 11):
            f = next(filas, None)
            if f is None:
                break
            claves = [_clave(c) for c in f]
            if "IDCONTRATO" in claves:
                cab, fila_cab = claves, n
                break
        if not cab:
            raise ValueError("El Prototipo no tiene la columna «ID CONTRATO» en la hoja Contratos.")

        def i(nombre, *otros):
            for n in (nombre, *otros):
                for k, c in enumerate(cab):
                    if c.startswith(n):
                        return k
            return None
        ir, ie, iv, it = i("IDCONTRATO"), i("ESTADOPLATAFORMA"), i("VALORACTUAL"), i("FECHATERMINACION")
        ij, il, ic = i("ESTADOJURIDICO"), i("FECHAAPROBACIONLIQUIDACION"), i("CONTRATISTA")

        def v(f, k):
            return f[k] if k is not None and k < len(f) else None
        out = {}
        for n, f in enumerate(filas, start=fila_cab + 1):
            ref = normalizar_contrato(v(f, ir))
            if not ref:
                continue
            out[ref] = Contrato(ref, _estado(v(f, ie)), _a_entero(v(f, iv)), _a_fecha(v(f, it)),
                                _estado(v(f, ij)), _a_fecha(v(f, il)), n, str(v(f, ic) or "").strip())
        return out
    finally:
        wb.close()


def _estado(v) -> str:
    """«En ejecución » -> «EN EJECUCION» (sin tildes, para comparar)."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKD", str(v or "")).encode("ascii", "ignore").decode()).strip().upper()


@dataclass
class ValoresSia:
    inicial: int = 0
    adiciones: int = 0
    liberaciones: int = 0
    vigente: int | None = None

    @property
    def total(self) -> int:
        """Valor total del contrato para la liquidación: inicial + adiciones (sin restar liberaciones)."""
        return self.inicial + self.adiciones


def leer_informe_sia(path) -> dict[str, ValoresSia]:
    """Informe de contratos extendido de SIA Observa: {contrato: valores}."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        filas = wb.worksheets[0].iter_rows(values_only=True)
        cab = None
        for _ in range(10):
            f = next(filas, None)
            if f is None:
                break
            claves = [_clave(c) for c in f]
            if "CODIGOCONTRATO" in claves:
                cab = claves
                break
        if not cab:
            raise ValueError("El informe de SIA no tiene la columna «CÓDIGO CONTRATO».")

        def i(n):
            return cab.index(n) if n in cab else None
        ic, ii, ia, il, iv = i("CODIGOCONTRATO"), i("VALORINICIALCONTRATO"), i("ADICIONES"), i("LIBERACIONES"), i("VALORVIGENTE")
        if ii is None:
            raise ValueError("El informe de SIA no tiene la columna «VALOR INICIAL CONTRATO».")

        def g(f, k):
            return _a_entero(f[k]) if k is not None and k < len(f) else None
        out = {}
        for f in filas:
            ref = normalizar_contrato(f[ic]) if ic < len(f) else None
            if ref and g(f, ii) is not None:
                out[ref] = ValoresSia(g(f, ii) or 0, g(f, ia) or 0, g(f, il) or 0, g(f, iv))
        return out
    finally:
        wb.close()


def buscar_actas(raiz: str | Path) -> dict[str, Path]:
    """{contrato: acta} buscando en <raiz>\\<contrato …>\\03_Ejecucion_y_Cuentas los PDF con «liq» en el nombre."""
    raiz = Path(raiz)
    out: dict[str, Path] = {}
    for carpeta in sorted(p for p in raiz.iterdir() if p.is_dir()):
        ref = normalizar_contrato(carpeta.name)
        sub = carpeta / "03_Ejecucion_y_Cuentas"
        if not ref or not sub.is_dir():
            continue
        actas = sorted(p for p in sub.iterdir() if p.suffix.lower() == ".pdf" and "LIQ" in p.name.upper())
        if actas:
            finales = [p for p in actas if "FINAL" in p.name.upper()]
            out[ref] = (finales or actas)[-1]
    return out


@dataclass
class Expediente:
    """Lo que hay en <contrato>\\03_Ejecucion_y_Cuentas."""
    acta: Path | None = None
    egreso_final: bool = False
    informe_final: bool = False


def revisar_carpetas(raiz: str | Path) -> dict[str, Expediente]:
    """{contrato: Expediente}: acta «Liq», egreso «EFINAL» e informe final («Informe…Final») en la carpeta."""
    raiz = Path(raiz)
    actas = buscar_actas(raiz)
    out: dict[str, Expediente] = {}
    for carpeta in sorted(p for p in raiz.iterdir() if p.is_dir()):
        ref = normalizar_contrato(carpeta.name)
        sub = carpeta / "03_Ejecucion_y_Cuentas"
        if not ref or not sub.is_dir():
            continue
        nombres = [p.name.upper() for p in sub.iterdir() if p.suffix.lower() == ".pdf"]
        out[ref] = Expediente(actas.get(ref), any("EFINAL" in n for n in nombres),
                              any("INFORME" in n and "FINAL" in n for n in nombres))
    return out


def pendientes(contratos: dict[str, Contrato], actas: dict[str, Path]) -> list[str]:
    """Pendientes de liquidar en SIA: ESTADO PLATAFORMA = TERMINADO (egreso final cargado), sin FECHA APROBACION
    LIQUIDACION y con acta en su carpeta (Diego, 2026-12-17)."""
    return sorted((r for r in actas if r in contratos and contratos[r].estado_plataforma == TERMINADO
                   and contratos[r].fecha_liquidacion is None), key=_orden)


def pendientes_secop(contratos: dict[str, Contrato]) -> list[str]:
    """Pendientes de cerrar en SECOP: ya liquidados en SIA (TERMINADO con fecha) y aún no LIQUIDADO."""
    return sorted((r for r, c in contratos.items() if c.estado_plataforma == TERMINADO and c.fecha_liquidacion),
                  key=_orden)


# ------------------------------------------------------------------ revisión del Prototipo
@dataclass
class Diferencia:
    contrato: str
    columna: str            # COL_JURIDICO / COL_PLATAFORMA, o "" si solo es aviso
    actual: str
    propuesto: str          # "" = solo aviso, no se puede aprobar
    motivo: str


def diferencias(contratos: dict[str, Contrato], expedientes: dict[str, Expediente]) -> list[Diferencia]:
    out: list[Diferencia] = []
    for r in sorted(contratos, key=_orden):
        c, e = contratos[r], expedientes.get(r, Expediente())
        if c.estado_plataforma == LIQUIDADO:
            continue
        if e.informe_final and e.acta and c.estado_juridico != TERMINADO:
            out.append(Diferencia(r, COL_JURIDICO, c.estado_juridico, TERMINADO,
                                  "Tiene informe final y acta de liquidación en su carpeta."))
        if e.egreso_final and c.estado_plataforma not in (TERMINADO, LIQUIDADO):
            out.append(Diferencia(r, COL_PLATAFORMA, c.estado_plataforma, TERMINADO,
                                  "Tiene egreso final en su carpeta. Apruébalo solo si ya lo cargaste en SIA."))
        if c.estado_plataforma == TERMINADO and not c.fecha_liquidacion and not e.acta:
            out.append(Diferencia(r, "", c.estado_plataforma, "",
                                  "TERMINADO sin acta de liquidación en su carpeta: no puede salir para liquidar."))
        if c.estado_plataforma == TERMINADO and not e.egreso_final:
            out.append(Diferencia(r, "", c.estado_plataforma, "", "TERMINADO sin egreso final en su carpeta."))
    return out


@dataclass
class Cambio:
    contrato: str
    columna: str
    valor: str | date
    origen: str = ""


def cambios_ya_liquidado(propuestas: list[Propuesta]) -> list[Cambio]:
    """Botón YA LIQUIDÉ EN SIA: fecha del acta en FECHA APROBACION LIQUIDACION, solo para las LISTO."""
    return [Cambio(p.contrato, COL_FECHA_LIQ, p.fecha, "YA LIQUIDÉ EN SIA")
            for p in propuestas if p.estado == LISTO and p.fecha]


def validar_cambios(contratos: dict[str, Contrato], cambios: list[Cambio]) -> tuple[list[Cambio], list[str]]:
    """Filtra lo que se puede escribir. Nunca pone LIQUIDADO (eso es de Diego), nunca pisa una fecha distinta."""
    buenos: list[Cambio] = []
    avisos: list[str] = []
    vistos = set()
    for k in cambios:
        c = contratos.get(k.contrato)
        clave = (k.contrato, k.columna)
        if c is None or c.fila is None:
            avisos.append(f"{k.contrato}: no está en el Prototipo; no se cambia.")
        elif clave in vistos:
            continue
        elif k.columna == COL_FECHA_LIQ:
            if not isinstance(k.valor, date):
                avisos.append(f"{k.contrato}: falta la fecha del acta; confírmala en el visor o escríbela.")
            elif c.estado_plataforma != TERMINADO:
                avisos.append(f"{k.contrato}: ESTADO PLATAFORMA dice {c.estado_plataforma or 'vacío'}, no TERMINADO; no se pone fecha.")
            elif c.fecha_liquidacion and c.fecha_liquidacion != k.valor:
                avisos.append(f"{k.contrato}: ya tiene fecha {formato_sia_fecha(c.fecha_liquidacion)}; no se cambia.")
            elif c.fecha_liquidacion == k.valor:
                continue
            else:
                buenos.append(k)
        elif k.columna in (COL_JURIDICO, COL_PLATAFORMA) and k.valor == TERMINADO:
            actual = c.estado_juridico if k.columna == COL_JURIDICO else c.estado_plataforma
            if actual in (TERMINADO, LIQUIDADO):
                continue
            buenos.append(k)
        else:
            avisos.append(f"{k.contrato}: cambio no permitido ({k.columna} = {k.valor}).")
        vistos.add(clave)
    return buenos, avisos


REV_SIA, REV_SECOP, REV_DIF, SI = "PENDIENTES SIA", "PENDIENTES SECOP", "DIFERENCIAS", "SI"
CAB_SIA = ["CONTRATO", "CONTRATISTA", "TERMINACION", "ACTA EN CARPETA", "FECHA DEL ACTA", "YA ESTA LIQUIDADO EN SIA"]
CAB_SECOP = ["CONTRATO", "CONTRATISTA", "FECHA LIQUIDACION SIA"]
CAB_DIF = ["CONTRATO", "COLUMNA", "DICE HOY", "PROPUESTO", "MOTIVO", "APROBAR"]


def exportar_revision(contratos: dict[str, Contrato], expedientes: dict[str, Expediente],
                      propuestas: dict[str, Propuesta], destino: str | Path) -> Path:
    """Excel de revisión: 3 hojas. Diego escribe SÍ en la última columna de PENDIENTES SIA y DIFERENCIAS."""
    destino = Path(destino)
    wb = openpyxl.Workbook()
    neg, fondo, amarillo = Font(bold=True), PatternFill("solid", fgColor="E2F0D9"), PatternFill("solid", fgColor="FFF2CC")
    ws = wb.active
    ws.title = REV_SIA
    ws.append(CAB_SIA)
    sin_estado = [r for r, c in contratos.items() if c.estado_plataforma == TERMINADO and not c.fecha_liquidacion]
    for r in sorted(sin_estado, key=_orden):
        c, e, p = contratos[r], expedientes.get(r, Expediente()), propuestas.get(r)
        ws.append([r, c.contratista, c.terminacion, "SI" if e.acta else "NO", p.fecha if p and p.fecha else None, None])
    wt = wb.create_sheet(REV_SECOP)
    wt.append(CAB_SECOP)
    for r in pendientes_secop(contratos):
        wt.append([r, contratos[r].contratista, contratos[r].fecha_liquidacion])
    wd = wb.create_sheet(REV_DIF)
    wd.append(CAB_DIF)
    for d in diferencias(contratos, expedientes):
        wd.append([d.contrato, d.columna or "(aviso)", d.actual, d.propuesto, d.motivo, None])
    for w, col_si in ((ws, 6), (wt, None), (wd, 6)):
        for c in w[1]:
            c.font, c.fill = neg, fondo
        for fila in w.iter_rows(min_row=2):
            for c in fila:
                if hasattr(c.value, "year"):
                    c.number_format = "YYYY/MM/DD"
            if col_si:
                fila[col_si - 1].fill = amarillo
        for col in w.columns:
            w.column_dimensions[col[0].column_letter].width = min(max(12, max(len(str(c.value or "")) for c in col) + 2), 70)
        w.freeze_panes = "A2"
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
    return destino


def _es_si(v) -> bool:
    return _clave(v) in ("SI", "S", "X")


def leer_revision(path: str | Path) -> list[Cambio]:
    """Lo aprobado por Diego en el Excel de revisión (SÍ, Si, si, S o X)."""
    wb = openpyxl.load_workbook(path, data_only=True)
    try:
        out: list[Cambio] = []
        if REV_SIA in wb.sheetnames:
            for f in wb[REV_SIA].iter_rows(min_row=2, values_only=True):
                ref = normalizar_contrato(f[0]) if f and f[0] else None
                if ref and len(f) >= 6 and _es_si(f[5]):
                    out.append(Cambio(ref, COL_FECHA_LIQ, _a_fecha(f[4]), "YA ESTA LIQUIDADO EN SIA"))
        if REV_DIF in wb.sheetnames:
            for f in wb[REV_DIF].iter_rows(min_row=2, values_only=True):
                ref = normalizar_contrato(f[0]) if f and f[0] else None
                if ref and len(f) >= 6 and _es_si(f[5]) and f[1] in (COL_JURIDICO, COL_PLATAFORMA) and f[3]:
                    out.append(Cambio(ref, f[1], str(f[3]).strip().upper(), "DIFERENCIAS"))
        return out
    finally:
        wb.close()


def _orden(ref: str):
    m = re.match(r"(?:CP-(\w\w)-)?(\d+)-(\d{4})", ref)
    return (1 if m and m.group(1) else 0, m.group(1) or "", int(m.group(2))) if m else (9, "", 0)


# ------------------------------------------------------------------ propuesta
@dataclass
class Propuesta:
    contrato: str
    acta: str = ""
    fecha: date | None = None
    valor_total: int | None = None
    saldo: int | None = None
    ejecutado: int | None = None
    estado: str = CONFIRMAR
    notas: list[str] = field(default_factory=list)
    formato: str = ""


def proponer(contrato: str, texto_ocr: str | Lectura, sia: ValoresSia | None, contrato_proto: Contrato | None = None,
             acta: str = "", hoy: date | None = None) -> Propuesta:
    terminacion = contrato_proto.terminacion if contrato_proto else None
    lec: Lectura = texto_ocr if isinstance(texto_ocr, Lectura) else leer_acta(texto_ocr, terminacion, hoy or date.today())
    p = Propuesta(contrato, acta, formato=lec.formato)
    # valor total = inicial + adiciones (SIA); si no está en SIA, el valor actual del Prototipo
    if sia is not None:
        p.valor_total = sia.total
    else:
        p.valor_total = contrato_proto.valor_actual if contrato_proto else None
        p.notas.append("No está en el informe de SIA: se usó el valor del Prototipo.")
    if p.valor_total is None:
        p.notas.append("Sin valor total: escríbelo.")
    elif lec.valor_total and lec.valor_total != p.valor_total and 0.5 <= lec.valor_total / max(p.valor_total, 1) <= 2:
        p.notas.append(f"El acta parece decir total {_miles(lec.valor_total)}; revisa.")
    # saldo por ejecutar: SOLO del acta. Lo liberado del informe de SIA no se usa (mezcla liberaciones de presupuesto,
    # RP menor que CDP, y en los pendientes aún es 0 porque se libera al liquidar; Diego, 2026-12-17).
    if lec.saldo is not None:
        p.saldo = lec.saldo
    elif lec.formato == "MUTUO ACUERDO":
        p.saldo = 0
        p.notas.append("Saldo no leído; se propone 0 (mutuo acuerdo). Míralo en el recorte.")
    else:
        p.notas.append("Terminación anticipada: saldo no leído, escríbelo.")
    if p.saldo and p.valor_total and p.saldo > p.valor_total:
        p.notas.append("El saldo es mayor que el total: revisa.")
    if p.saldo is not None and p.valor_total is not None:
        p.ejecutado = p.valor_total - p.saldo
    # fecha del acta
    p.fecha = lec.fecha
    if not lec.fecha:
        p.notas.append("Fecha no leída (posible sello): escríbela.")
    elif lec.fecha_votos < 2:
        p.notas.append("Fecha leída una sola vez: confírmala.")
    # El saldo solo cuenta como seguro si se leyó en el acta (E14: el 437 decía «saldo 2.100.000» con ejecutado igual
    # al total; un 0 propuesto sin leer debe verse en el visor).
    saldo_seguro = lec.saldo is not None
    seguro = (lec.fecha and lec.fecha_votos >= 2 and saldo_seguro and p.ejecutado is not None and sia is not None
              and not any("revisa" in n for n in p.notas))
    p.estado = LISTO if seguro else CONFIRMAR
    return p


def _miles(v: int) -> str:
    return f"{v:,}".replace(",", ".")


def confirmar(p: Propuesta, fecha: date | None = None, saldo: int | None = None) -> Propuesta:
    """Lo que Diego escribe o acepta en el visor."""
    if fecha is not None:
        p.fecha = fecha
    if saldo is not None:
        p.saldo = saldo
    if p.saldo is not None and p.valor_total is not None:
        p.ejecutado = p.valor_total - p.saldo
    p.estado = LISTO if p.fecha and p.ejecutado is not None else CONFIRMAR
    return p


# ------------------------------------------------------------------ salida
def formato_sia_fecha(f: date) -> str:
    return f.strftime("%Y/%m/%d")


def formato_sia_valor(v: int) -> str:
    """SIA guarda 2 decimales sin separador: 2.000.000 -> «200000000» (se ve 2.000.000,00)."""
    return str(int(v) * 100)


def exportar(propuestas: list[Propuesta], destino: str | Path) -> Path:
    destino = Path(destino)
    wb = openpyxl.Workbook()
    neg, fondo = Font(bold=True), PatternFill("solid", fgColor="E2F0D9")
    ws = wb.active
    ws.title = "PARA SIA"
    ws.append(["CONTRATO", "FECHA LIQUIDACION", "VALOR EJECUTADO"])
    listos = [p for p in propuestas if p.estado == LISTO]
    for p in listos:
        ws.append([p.contrato, formato_sia_fecha(p.fecha), formato_sia_valor(p.ejecutado)])
    for c in ws[1]:
        c.font, c.fill = neg, fondo
    for fila in ws.iter_rows(min_row=2):
        for c in fila:
            c.number_format = "@"
    wc = wb.create_sheet("CONTROL")
    wc.append(["CONTRATO", "ESTADO", "FECHA", "VALOR TOTAL", "SALDO POR EJECUTAR", "VALOR EJECUTADO", "FORMATO", "NOTAS", "ACTA"])
    for p in propuestas:
        wc.append([p.contrato, p.estado, p.fecha, p.valor_total, p.saldo, p.ejecutado, p.formato, " ".join(p.notas), p.acta])
    for c in wc[1]:
        c.font, c.fill = neg, fondo
    for fila in wc.iter_rows(min_row=2):
        fila[2].number_format = "YYYY/MM/DD"
        for k in (3, 4, 5):
            fila[k].number_format = "#,##0"
    for w in (ws, wc):
        for col in w.columns:
            w.column_dimensions[col[0].column_letter].width = min(max(12, max(len(str(c.value or "")) for c in col) + 2), 60)
        w.freeze_panes = "A2"
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
    return destino
