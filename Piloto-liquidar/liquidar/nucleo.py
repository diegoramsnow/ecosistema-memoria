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
from decimal import Decimal
from pathlib import Path

import openpyxl
from openpyxl.styles import Font, PatternFill

from .lector import CENTAVO, Lectura, a_pesos, leer_acta

VERSION = "0.4.0"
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


def _a_dinero(v) -> Decimal | None:
    """Pesos con centavos exactos (0.4.0: antes se redondeaba a pesos enteros y se perdían los centavos)."""
    return a_pesos(v)


# ------------------------------------------------------------------ entradas
COL_JURIDICO, COL_PLATAFORMA, COL_FECHA_LIQ = "ESTADO JURIDICO", "ESTADO PLATAFORMA", "FECHA APROBACION LIQUIDACION"
TERMINADO, LIQUIDADO = "TERMINADO", "LIQUIDADO"
# E19 (Diego, 2026-12-18): columna nueva al final de la hoja Contratos, en este orden estricto.
COL_ETAPA = "ETAPA DE CIERRE"
E_TERMINADO, E_LIQUIDADO, E_CERRADO = "TERMINADO EN SIAO", "LIQUIDADO EN SIAO", "CERRADO EN SECOP"
ETAPAS = (E_TERMINADO, E_LIQUIDADO, E_CERRADO)


@dataclass
class Contrato:
    ref: str
    estado_plataforma: str = ""
    valor_actual: Decimal | None = None
    terminacion: date | None = None
    estado_juridico: str = ""
    fecha_liquidacion: date | None = None     # FECHA APROBACION LIQUIDACION: con fecha = ya liquidado en SIA
    fila: int | None = None                   # fila de Excel en la hoja Contratos (1 = primera)
    contratista: str = ""
    etapa: str = ""                           # ETAPA DE CIERRE tal como está ("" si vacía o sin columna)

    @property
    def etapa_derivada(self) -> str:
        """Etapa según las columnas de antes (para poner al día la columna nueva)."""
        if self.estado_plataforma == LIQUIDADO:
            return E_CERRADO
        if self.estado_plataforma == TERMINADO:
            return E_LIQUIDADO if self.fecha_liquidacion else E_TERMINADO
        return ""

    @property
    def etapa_efectiva(self) -> str:
        """Lo que Diego puso en ETAPA DE CIERRE manda; si está vacía, la derivada."""
        return self.etapa or self.etapa_derivada


def rango(etapa: str) -> int:
    return ETAPAS.index(etapa) + 1 if etapa in ETAPAS else 0


def normalizar_etapa(v) -> str:
    """«Liquidado en SIAO», «3 LIQUIDADO EN SIA» -> «LIQUIDADO EN SIAO». Texto desconocido -> el texto tal cual."""
    k = _estado(v)
    if not k:
        return ""
    if "SECOP" in k or "CERRAD" in k:
        return E_CERRADO
    if "LIQUIDAD" in k:
        return E_LIQUIDADO
    if "TERMINAD" in k or "EGRESO" in k:
        return E_TERMINADO
    return k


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
        ij, il, ic, ig = i("ESTADOJURIDICO"), i("FECHAAPROBACIONLIQUIDACION"), i("CONTRATISTA"), i("ETAPADECIERRE")

        def v(f, k):
            return f[k] if k is not None and k < len(f) else None
        out = {}
        for n, f in enumerate(filas, start=fila_cab + 1):
            ref = normalizar_contrato(v(f, ir))
            if not ref:
                continue
            out[ref] = Contrato(ref, _estado(v(f, ie)), _a_dinero(v(f, iv)), _a_fecha(v(f, it)),
                                _estado(v(f, ij)), _a_fecha(v(f, il)), n, str(v(f, ic) or "").strip(),
                                normalizar_etapa(v(f, ig)))
        return out
    finally:
        wb.close()


def _estado(v) -> str:
    """«En ejecución » -> «EN EJECUCION» (sin tildes, para comparar)."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKD", str(v or "")).encode("ascii", "ignore").decode()).strip().upper()


@dataclass
class ValoresSia:
    inicial: Decimal = Decimal("0.00")
    adiciones: Decimal = Decimal("0.00")
    liberaciones: Decimal = Decimal("0.00")
    vigente: Decimal | None = None

    @property
    def total(self) -> Decimal:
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
            return _a_dinero(f[k]) if k is not None and k < len(f) else None
        out = {}
        for f in filas:
            ref = normalizar_contrato(f[ic]) if ic < len(f) else None
            if ref and g(f, ii) is not None:
                out[ref] = ValoresSia(g(f, ii) or Decimal("0.00"), g(f, ia) or Decimal("0.00"), g(f, il) or Decimal("0.00"), g(f, iv))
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
    carpeta: Path | None = None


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
                              any("INFORME" in n and "FINAL" in n for n in nombres), sub)
    return out


def pendientes(contratos: dict[str, Contrato], actas: dict[str, Path]) -> list[str]:
    """Pendientes de liquidar en SIA: ETAPA DE CIERRE = TERMINADO EN SIAO (o, si está vacía, PLATAFORMA TERMINADO
    sin fecha de liquidación) y con acta en su carpeta (Diego, 2026-12-17/18)."""
    return sorted((r for r in actas if r in contratos and contratos[r].etapa_efectiva == E_TERMINADO), key=_orden)


def pendientes_secop(contratos: dict[str, Contrato]) -> list[str]:
    """Pendientes de cerrar en SECOP: ETAPA DE CIERRE = LIQUIDADO EN SIAO (o derivada igual)."""
    return sorted((r for r, c in contratos.items() if c.etapa_efectiva == E_LIQUIDADO), key=_orden)


# ------------------------------------------------------------------ revisión del Prototipo
AL_DIA = "Poner al día la columna nueva según ESTADO PLATAFORMA y la fecha de liquidación."


@dataclass
class Diferencia:
    contrato: str
    columna: str            # COL_ETAPA / COL_JURIDICO / COL_PLATAFORMA, o "" si solo es aviso
    actual: str
    propuesto: str          # "" = solo aviso, no se puede aprobar
    motivo: str


def diferencias(contratos: dict[str, Contrato], expedientes: dict[str, Expediente]) -> list[Diferencia]:
    out: list[Diferencia] = []
    for r in sorted(contratos, key=_orden):
        c, e = contratos[r], expedientes.get(r, Expediente())
        ef = c.etapa_efectiva
        if c.etapa and c.etapa not in ETAPAS:
            out.append(Diferencia(r, "", c.etapa, "", f"ETAPA DE CIERRE con un valor desconocido: «{c.etapa}»."))
            continue
        # 1) poner al día la columna nueva con lo que ya dicen las columnas de antes
        if not c.etapa and ef:
            out.append(Diferencia(r, COL_ETAPA, "", ef, AL_DIA))
        # 2) siguiente paso: egreso final en la carpeta y aún sin etapa
        if not ef and e.egreso_final:
            out.append(Diferencia(r, COL_ETAPA, "", E_TERMINADO,
                                  "Tiene egreso final en su carpeta. Apruébalo solo si ya lo cargaste en SIA."))
        # 3) ESTADO JURIDICO (regla de Diego: informe final y acta)
        if ef != E_CERRADO and e.informe_final and e.acta and c.estado_juridico != TERMINADO:
            out.append(Diferencia(r, COL_JURIDICO, c.estado_juridico, TERMINADO,
                                  "Tiene informe final y acta de liquidación en su carpeta."))
        # 4) ESTADO PLATAFORMA al día con la etapa (solo si Diego ya llenó la etapa)
        if c.etapa in (E_TERMINADO, E_LIQUIDADO) and c.estado_plataforma != TERMINADO:
            out.append(Diferencia(r, COL_PLATAFORMA, c.estado_plataforma, TERMINADO, f"La etapa dice {c.etapa}."))
        if c.etapa == E_CERRADO and c.estado_plataforma != LIQUIDADO:
            out.append(Diferencia(r, COL_PLATAFORMA, c.estado_plataforma, LIQUIDADO, f"La etapa dice {c.etapa}."))
        # 5) avisos de orden
        if ef == E_TERMINADO and not e.acta:
            out.append(Diferencia(r, "", ef, "", "Sin acta de liquidación en su carpeta: no puede salir para liquidar."))
        if rango(ef) >= 1 and not e.egreso_final:
            out.append(Diferencia(r, "", ef, "", "Sin egreso final en su carpeta."))
        if ef == E_LIQUIDADO and not c.fecha_liquidacion:
            out.append(Diferencia(r, "", ef, "", "LIQUIDADO EN SIAO sin FECHA APROBACION LIQUIDACION."))
    return out


@dataclass
class Cambio:
    contrato: str
    columna: str
    valor: str | date | None
    origen: str = ""


def cambios_ya_liquidado(propuestas: list[Propuesta]) -> list[Cambio]:
    """Botón YA LIQUIDÉ EN SIA: fecha del acta y etapa LIQUIDADO EN SIAO, solo para las LISTO con fecha."""
    out: list[Cambio] = []
    for p in propuestas:
        if p.estado == LISTO and p.fecha:
            out += [Cambio(p.contrato, COL_FECHA_LIQ, p.fecha, "YA LIQUIDÉ EN SIA"),
                    Cambio(p.contrato, COL_ETAPA, E_LIQUIDADO, "YA LIQUIDÉ EN SIA")]
    return out


def validar_cambios(contratos: dict[str, Contrato], cambios: list[Cambio]) -> tuple[list[Cambio], list[str]]:
    """Filtra lo que se puede escribir. La etapa solo avanza un paso (o se pone al día); nunca retrocede.
    ESTADO PLATAFORMA solo se iguala a la etapa (LIQUIDADO solo con CERRADO EN SECOP). Nunca pisa una fecha distinta."""
    buenos: list[Cambio] = []
    avisos: list[str] = []
    vistos = set()
    etapa_final = {r: c.etapa_efectiva for r, c in contratos.items()}
    # primero la etapa, para que los demás cambios se juzguen con la etapa que va a quedar
    ordenados = [k for k in cambios if k.columna == COL_ETAPA] + [k for k in cambios if k.columna != COL_ETAPA]
    for k in ordenados:
        c = contratos.get(k.contrato)
        clave = (k.contrato, k.columna)
        if c is None or c.fila is None:
            avisos.append(f"{k.contrato}: no está en el Prototipo; no se cambia.")
            continue
        if clave in vistos:
            continue
        vistos.add(clave)
        ef = etapa_final[k.contrato]
        if k.columna == COL_ETAPA:
            nueva = normalizar_etapa(k.valor)
            if nueva not in ETAPAS:
                avisos.append(f"{k.contrato}: etapa no válida ({k.valor}).")
            elif c.etapa == nueva:
                continue
            elif rango(nueva) == rango(ef) or rango(nueva) == rango(ef) + 1:
                buenos.append(Cambio(k.contrato, COL_ETAPA, nueva, k.origen))
                etapa_final[k.contrato] = nueva
            elif rango(nueva) < rango(ef):
                avisos.append(f"{k.contrato}: ya va en {ef}; la etapa no retrocede.")
            else:
                avisos.append(f"{k.contrato}: va en {ef or 'ninguna etapa'}; no se puede saltar a {nueva}.")
        elif k.columna == COL_FECHA_LIQ:
            if not isinstance(k.valor, date):
                avisos.append(f"{k.contrato}: falta la fecha del acta; confírmala en el visor o escríbela.")
            elif ef not in (E_TERMINADO, E_LIQUIDADO):
                avisos.append(f"{k.contrato}: la etapa es {ef or 'ninguna'}; no se pone fecha de liquidación.")
            elif c.fecha_liquidacion and c.fecha_liquidacion != k.valor:
                avisos.append(f"{k.contrato}: ya tiene fecha {formato_sia_fecha(c.fecha_liquidacion)}; no se cambia.")
            elif c.fecha_liquidacion != k.valor:
                buenos.append(k)
        elif k.columna == COL_JURIDICO and k.valor == TERMINADO:
            if c.estado_juridico != TERMINADO:
                buenos.append(k)
        elif k.columna == COL_PLATAFORMA and k.valor in (TERMINADO, LIQUIDADO):
            esperado = LIQUIDADO if ef == E_CERRADO else TERMINADO if ef in (E_TERMINADO, E_LIQUIDADO) else ""
            if k.valor != esperado:
                avisos.append(f"{k.contrato}: ESTADO PLATAFORMA = {k.valor} no cuadra con la etapa {ef or 'vacía'}.")
            elif c.estado_plataforma != k.valor:
                buenos.append(k)
        else:
            avisos.append(f"{k.contrato}: cambio no permitido ({k.columna} = {k.valor}).")
    # ESTADO PLATAFORMA sigue a la etapa nueva sin que Diego tenga que tocarla
    for k in list(buenos):
        if k.columna != COL_ETAPA:
            continue
        c = contratos[k.contrato]
        esperado = LIQUIDADO if k.valor == E_CERRADO else TERMINADO
        if c.estado_plataforma != esperado and (k.contrato, COL_PLATAFORMA) not in {(b.contrato, b.columna) for b in buenos}:
            buenos.append(Cambio(k.contrato, COL_PLATAFORMA, esperado, f"{k.origen} (sigue a la etapa)"))
    return buenos, avisos


REV_SIA, REV_SECOP, REV_DIF, REV_DIA, SI = "PENDIENTES SIA", "PENDIENTES SECOP", "DIFERENCIAS", "PONER AL DIA", "SI"
CAB_SIA = ["CONTRATO", "CONTRATISTA", "TERMINACION", "ACTA EN CARPETA", "FECHA DEL ACTA", "YA ESTA LIQUIDADO EN SIA"]
CAB_SECOP = ["CONTRATO", "CONTRATISTA", "FECHA LIQUIDACION SIA", "YA CERRADO EN SECOP"]
CAB_DIF = ["CONTRATO", "COLUMNA", "DICE HOY", "PROPUESTO", "MOTIVO", "APROBAR"]


def exportar_revision(contratos: dict[str, Contrato], expedientes: dict[str, Expediente],
                      propuestas: dict[str, Propuesta], destino: str | Path) -> Path:
    """Excel de revisión: 3 hojas. Diego escribe SÍ en la columna amarilla."""
    destino = Path(destino)
    wb = openpyxl.Workbook()
    neg, fondo, amarillo = Font(bold=True), PatternFill("solid", fgColor="E2F0D9"), PatternFill("solid", fgColor="FFF2CC")
    ws = wb.active
    ws.title = REV_SIA
    ws.append(CAB_SIA)
    for r in sorted((r for r, c in contratos.items() if c.etapa_efectiva == E_TERMINADO), key=_orden):
        c, e, p = contratos[r], expedientes.get(r, Expediente()), propuestas.get(r)
        ws.append([r, c.contratista, c.terminacion, "SI" if e.acta else "NO", p.fecha if p and p.fecha else None, None])
    wt = wb.create_sheet(REV_SECOP)
    wt.append(CAB_SECOP)
    for r in pendientes_secop(contratos):
        wt.append([r, contratos[r].contratista, contratos[r].fecha_liquidacion, None])
    wd = wb.create_sheet(REV_DIF)
    wd.append(CAB_DIF)
    todas = diferencias(contratos, expedientes)
    for d in todas:
        if d.motivo != AL_DIA:
            wd.append([d.contrato, d.columna or "(aviso)", d.actual, d.propuesto, d.motivo, None])
    hojas = [(ws, 6), (wt, 4), (wd, 6)]
    al_dia = [d for d in todas if d.motivo == AL_DIA]
    if al_dia:      # solo mientras la columna ETAPA DE CIERRE no esté al día (la primera vez)
        wa = wb.create_sheet(REV_DIA)
        wa.append(CAB_DIF)
        for d in al_dia:
            wa.append([d.contrato, d.columna, d.actual, d.propuesto, d.motivo, None])
        hojas.append((wa, 6))
    for w, col_si in hojas:
        for c in w[1]:
            c.font, c.fill = neg, fondo
        for fila in w.iter_rows(min_row=2):
            for c in fila:
                if hasattr(c.value, "year"):
                    c.number_format = "YYYY/MM/DD"
            if fila[1].value != "(aviso)":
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
                    fecha = _a_fecha(f[4])
                    out.append(Cambio(ref, COL_FECHA_LIQ, fecha, "YA ESTA LIQUIDADO EN SIA"))
                    if fecha:                       # sin fecha no avanza la etapa (queda el aviso)
                        out.append(Cambio(ref, COL_ETAPA, E_LIQUIDADO, "YA ESTA LIQUIDADO EN SIA"))
        if REV_SECOP in wb.sheetnames:
            for f in wb[REV_SECOP].iter_rows(min_row=2, values_only=True):
                ref = normalizar_contrato(f[0]) if f and f[0] else None
                if ref and len(f) >= 4 and _es_si(f[3]):
                    out.append(Cambio(ref, COL_ETAPA, E_CERRADO, "YA CERRADO EN SECOP"))
        for hoja in (REV_DIF, REV_DIA):
            if hoja not in wb.sheetnames:
                continue
            for f in wb[hoja].iter_rows(min_row=2, values_only=True):
                ref = normalizar_contrato(f[0]) if f and f[0] else None
                if ref and len(f) >= 6 and _es_si(f[5]) and f[1] in (COL_ETAPA, COL_JURIDICO, COL_PLATAFORMA) and f[3]:
                    out.append(Cambio(ref, f[1], str(f[3]).strip().upper(), hoja))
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
    valor_total: Decimal | None = None
    saldo: Decimal | None = None
    ejecutado: Decimal | None = None
    estado: str = CONFIRMAR
    notas: list[str] = field(default_factory=list)
    formato: str = ""

    @property
    def carpeta(self) -> str:
        """Carpeta del acta, sin el archivo (para pegar en la ventana de subir soporte de SIA)."""
        return re.split(r"[\\/](?=[^\\/]*$)", self.acta)[0] if re.search(r"[\\/]", self.acta or "") else ""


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
    total = p.valor_total
    ej, pres = lec.ejecutado_acta, lec.presente_acta
    resto = total - ej - pres if (total is not None and ej is not None and pres is not None) else None
    if lec.saldo is not None:
        p.saldo = lec.saldo
        if resto is not None and resto != lec.saldo:
            p.notas.append(f"El cuadro no suma: ejecutado {_miles(ej)} + esta acta {_miles(pres)} + saldo "
                           f"{_miles(lec.saldo)} no da el total {_miles(total)}; revisa el recorte.")
    elif resto is not None and resto == 0:
        # Formato de mutuo acuerdo (GJC-FR-01): el renglón del saldo suele venir en blanco y el OCR no lo ve. Si el
        # ejecutado más el valor de esta acta da el total, el saldo es 0 (Diego confirma en el recorte).
        p.saldo = Decimal("0.00")
        p.notas.append("Saldo en blanco: ejecutado + valor de esta acta = total, así que el saldo es 0. Confírmalo en el "
                       "recorte.")
    elif lec.formato == "MUTUO ACUERDO":
        if resto is not None and 0 < resto < total:
            # No se rellena solo: un importe mal leído por el OCR daría un saldo falso. Se avisa para mirar el cuadro.
            p.notas.append(f"Ojo: ejecutado + valor de esta acta suman {_miles(ej + pres)}, menos que el total "
                           f"{_miles(total)}. Si el acta trae saldo, escríbelo; revisa el cuadro.")
        p.saldo = Decimal("0.00")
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


def _miles(v) -> str:
    """1234567 -> «1.234.567»; 1234567.89 -> «1.234.567,89» (los ,00 no se muestran)."""
    d = Decimal(v).quantize(CENTAVO)
    entero, cent = divmod(abs(d), 1)
    txt = f"{int(entero):,}".replace(",", ".")
    if cent:
        txt += "," + f"{cent:.2f}"[2:]
    return ("-" if d < 0 else "") + txt


def miles(v) -> str:
    """Para la ventana: importe con punto de miles y coma decimal solo si hay centavos."""
    return "" if v is None else _miles(v)


def confirmar(p: Propuesta, fecha: date | None = None, saldo=None) -> Propuesta:
    """Lo que Diego escribe o acepta en el visor."""
    if fecha is not None:
        p.fecha = fecha
    if saldo is not None:
        p.saldo = a_pesos(saldo)
    if p.saldo is not None and p.valor_total is not None:
        p.ejecutado = p.valor_total - p.saldo
    p.estado = LISTO if p.fecha and p.ejecutado is not None else CONFIRMAR
    return p


# ------------------------------------------------------------------ salida
def formato_sia_fecha(f: date) -> str:
    return f.strftime("%Y/%m/%d")


def formato_sia_valor(v) -> str:
    """SIA guarda 2 decimales sin separador: 2.000.000 -> «200000000»; 59.997.992,49 -> «5999799249»."""
    return str(int((a_pesos(v) * 100).to_integral_value()))


def exportar(propuestas: list[Propuesta], destino: str | Path) -> Path:
    destino = Path(destino)
    wb = openpyxl.Workbook()
    neg, fondo = Font(bold=True), PatternFill("solid", fgColor="E2F0D9")
    ws = wb.active
    ws.title = "PARA SIA"
    ws.append(["CONTRATO", "FECHA LIQUIDACION", "VALOR EJECUTADO", "CARPETA"])
    listos = [p for p in propuestas if p.estado == LISTO]
    for p in listos:
        ws.append([p.contrato, formato_sia_fecha(p.fecha), formato_sia_valor(p.ejecutado), p.carpeta])
    for c in ws[1]:
        c.font, c.fill = neg, fondo
    for fila in ws.iter_rows(min_row=2):
        for c in fila:
            c.number_format = "@"
    wc = wb.create_sheet("CONTROL")
    wc.append(["CONTRATO", "ESTADO", "FECHA", "VALOR TOTAL", "SALDO POR EJECUTAR", "VALOR EJECUTADO", "FORMATO", "NOTAS",
               "ACTA", "CARPETA"])
    for p in propuestas:
        wc.append([p.contrato, p.estado, p.fecha, p.valor_total, p.saldo, p.ejecutado, p.formato, " ".join(p.notas),
                   p.acta, p.carpeta])
    for c in wc[1]:
        c.font, c.fill = neg, fondo
    for fila in wc.iter_rows(min_row=2):
        fila[2].number_format = "YYYY/MM/DD"
        for k in (3, 4, 5):
            fila[k].number_format = "#,##0.00"
    for w in (ws, wc):
        for col in w.columns:
            w.column_dimensions[col[0].column_letter].width = min(max(12, max(len(str(c.value or "")) for c in col) + 2), 60)
        w.freeze_panes = "A2"
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
    return destino
