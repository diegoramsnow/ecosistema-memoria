"""Egresos de GIDI sin trabajo manual previo (encargo E03).

1. `punto_de_partida` / `filtrar_nuevos`: deja solo los comprobantes posteriores
   al último lote trabajado y `verificar_frontera` revisa si ya existen en disco.
2. `IndiceCdpRp` + `resolver_contrato`: pone el número de contrato a partir del
   CDP ("CD 26-…") y el RP ("CP 26-…") del concepto (lo que hoy hace el
   Relacionador CDP). El "DOC:" del concepto queda como control.

La lectura de Excel (openpyxl) vive en las funciones `leer_*`.
El registro propio de NOMBRES guarda el último comprobante trabajado.
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field
import hashlib
import json
import os
from pathlib import Path
import re
import stat
from tempfile import NamedTemporaryFile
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
    creado_por: str = ""  # columna «Creado Por» del Excel de GIDI


class EncabezadoGidiInvalido(ValueError):
    """La hoja no corresponde a la consulta de documentos de GIDI."""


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
                columnas = ("DOCUMENTO", "FECHA", "CONCEPTO", "ANULADO", "CREADO POR")
                col = {nombre: nombres.index(nombre) for nombre in columnas if nombre in nombres}
                break
        if not col:
            raise EncabezadoGidiInvalido("No encontré los encabezados Documento, Fecha y Concepto en el Excel de GIDI.")
        # A puede ser ANULADO en el archivo de GIDI y llevar un contrato manual
        # en algunas filas. Cuando contiene DOCUMENTO, el valor es el comprobante.
        admite_contrato_a = all(col[nombre] != 0 for nombre in ("DOCUMENTO", "FECHA", "CONCEPTO"))
        creado_por = col.get("CREADO POR")
        salida: list[FilaGidi] = []
        for fila in filas:
            if not fila or not any(x not in (None, "") for x in fila):
                continue
            a = str(fila[0] or "").strip() if admite_contrato_a else ""
            anul = col.get("ANULADO")
            salida.append(FilaGidi(
                comprobante=str(fila[col["DOCUMENTO"]] or "").strip(),
                fecha=fila[col["FECHA"]],
                concepto=str(fila[col["CONCEPTO"]] or "").strip(),
                contrato_a=a if normalizar_contrato(a) else "",
                anulado=anul is not None and _norm(fila[anul]) in ("S", "SI"),
                creado_por=_norm(fila[creado_por]) if creado_por is not None else "",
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


def es_informe_sia(ruta: Path) -> bool:
    return ruta.suffix.casefold() == ".xlsx" and ruta.name.casefold().startswith("informe_contratos_extendido")


def informe_sia_mas_reciente(carpeta: str | Path) -> Path | None:
    """El «Informe_Contratos_Extendido*.xlsx» más nuevo (por fecha de modificación)
    de la carpeta fija donde Diego los guarda. Ignora temporales de Excel (~$)."""
    p = Path(carpeta)
    if not p.is_dir():
        return None
    candidatos = (x for x in p.iterdir() if es_informe_sia(x) and x.is_file())
    return max(candidatos, key=lambda x: (x.stat().st_mtime_ns, x.name.casefold()), default=None)


ARCHIVO_REGISTRO = "registro_egresos_trabajados.json"
_PREFIJO_AVISO = "SIGUIENTE EGRESO A BUSCAR "
_NOMBRE_AVISO = re.compile(rf"{_PREFIJO_AVISO}[0-9]{{2}}-[0-9]{{5}}\.txt", re.IGNORECASE)


def _ultimo_del_registro(registro: object) -> str | None:
    ultimo = registro.get("ultimo") if isinstance(registro, dict) else None
    return ultimo if isinstance(ultimo, str) and re.fullmatch(r"[0-9]{2}-[0-9]{5}", ultimo) else None


def _leer_registro(ruta: Path) -> dict:
    try:
        info = ruta.lstat()
        if not stat.S_ISREG(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise OSError(f"La anotación de Egresos debe ser un archivo ordinario: {ruta}")
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}
    return datos if _ultimo_del_registro(datos) else {}


def leer_registro(ruta: str | Path) -> dict:
    """Lee la anotación propia. Una anotación ausente o dañada equivale a {}."""
    try:
        return _leer_registro(Path(ruta))
    except OSError:
        return {}


def siguiente_comprobante(ultimo: str | None) -> str:
    """Devuelve el siguiente comprobante conservando el formato de GIDI."""
    clave = _clave(ultimo)
    if clave is None:
        return ""
    anio, consecutivo = divmod(clave[0] * 100000 + clave[1] + 1, 100000)
    return f"{anio:02d}-{consecutivo:05d}" if anio < 100 else ""


def escribir_aviso_visible(
    carpeta: str | Path, registro: dict, *, solo_si_falta: bool = False,
) -> Path | None:
    """Mantiene el aviso de GIDI junto a los BUS, con el registro vigente."""
    ultimo = _ultimo_del_registro(registro)
    carpeta = Path(carpeta)
    if ultimo is None or not carpeta.is_dir():
        return None
    if any(
        p.is_symlink() or getattr(p.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        for p in (carpeta, *carpeta.absolute().parents)
    ):
        raise OSError(f"La carpeta de lotes contiene un enlace: {carpeta}")

    def es_archivo_ordinario(info: os.stat_result) -> bool:
        return stat.S_ISREG(info.st_mode) and not (getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)

    ruta_registro = carpeta.parent / ARCHIVO_REGISTRO
    with bloquear_egresos(ruta_registro):
        actual = _leer_registro(ruta_registro)
        if actual and actual["ultimo"] >= ultimo:
            registro, ultimo = actual, actual["ultimo"]
        siguiente = siguiente_comprobante(ultimo)
        if not siguiente:
            return None
        aviso = carpeta / f"{_PREFIJO_AVISO}{siguiente}.txt"
        try:
            info = aviso.lstat()
        except FileNotFoundError:
            info = None
        if info is not None:
            if not es_archivo_ordinario(info):
                raise OSError(f"El aviso de Egresos debe ser un archivo ordinario: {aviso}")
            if solo_si_falta:
                return aviso

        contenido = (
            f"Último egreso trabajado: {ultimo} (lote {registro.get('lote', '')}, {registro.get('fecha', '')}).\n"
            f"En GIDI busca desde el {siguiente} hasta el último que aparezca.\n"
        )
        temporal = NamedTemporaryFile(mode="w", encoding="utf-8", dir=carpeta, prefix=".aviso-egresos-", delete=False)
        borrador = Path(temporal.name)
        try:
            with temporal:
                temporal.write(contenido)
            borrador.replace(aviso)
        finally:
            borrador.unlink(missing_ok=True)

        for viejo in carpeta.iterdir():
            if viejo != aviso and _NOMBRE_AVISO.fullmatch(viejo.name):
                try:
                    if es_archivo_ordinario(viejo.lstat()):
                        viejo.unlink()
                except FileNotFoundError:
                    continue
    return aviso


@contextmanager
def bloquear_egresos(ruta: Path, *, aviso="Otra instancia de NOMBRES está guardando la anotación de Egresos."):
    """Serializa las escrituras de una operación entre instancias locales."""
    if os.name != "nt":
        import fcntl

        descriptor = os.open(ruta.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(descriptor, fcntl.LOCK_EX)
            yield
        finally:
            os.close(descriptor)
        return

    import ctypes
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    crear = kernel.CreateMutexW
    crear.argtypes = (wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR)
    crear.restype = wintypes.HANDLE
    esperar = kernel.WaitForSingleObject
    esperar.argtypes = (wintypes.HANDLE, wintypes.DWORD)
    esperar.restype = wintypes.DWORD
    kernel.ReleaseMutex.argtypes = (wintypes.HANDLE,)
    kernel.CloseHandle.argtypes = (wintypes.HANDLE,)

    identificador = ruta.parent.resolve() / ruta.name
    clave = hashlib.sha256(os.path.normcase(str(identificador)).encode("utf-8")).hexdigest()
    mutex = crear(None, False, f"Local\\MIMI-OS-Nombres-Egresos-{clave}")
    if not mutex:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        estado = esperar(mutex, 5000)
        # WAIT_OBJECT_0 y WAIT_ABANDONED conceden el mutex al proceso actual.
        if estado not in (0, 0x80):
            if estado == 0xFFFFFFFF:
                raise ctypes.WinError(ctypes.get_last_error())
            raise TimeoutError(aviso)
        try:
            yield
        finally:
            kernel.ReleaseMutex(mutex)
    finally:
        kernel.CloseHandle(mutex)


def guardar_registro(
    ruta: str | Path,
    filas_trabajadas: Sequence[FilaGidi],
    fecha: str,
    *,
    carpeta_lotes: str | Path | None = None,
) -> dict:
    """Avanza la anotación de forma atómica después de un lote ejecutado con éxito."""
    ruta = Path(ruta)
    lote = nombre_lote(filas_trabajadas)
    if not lote:
        return leer_registro(ruta)
    claves = [clave for fila in filas_trabajadas if (clave := _clave(fila.comprobante)) is not None]
    anio, consecutivo = max(claves)
    nuevo = {"ultimo": f"{anio:02d}-{consecutivo:05d}", "fecha": fecha, "lote": lote}
    if any(getattr(p.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT or p.is_symlink()
           for p in ruta.absolute().parents):
        raise OSError(f"La carpeta de la anotación contiene un enlace: {ruta.parent}")
    with bloquear_egresos(ruta):
        actual = _leer_registro(ruta)
        ultimo, _ = punto_de_partida(actual, carpeta_lotes)
        tope = _clave(ultimo)
        if tope is not None and (tope > (anio, consecutivo) or (actual and tope == (anio, consecutivo))):
            return actual
        temporal = NamedTemporaryFile(mode="w", encoding="utf-8", dir=ruta.parent, prefix=f".{ruta.name}.", delete=False)
        borrador = Path(temporal.name)
        try:
            with temporal:
                json.dump(nuevo, temporal, ensure_ascii=False, indent=2)
            borrador.replace(ruta)
        finally:
            borrador.unlink(missing_ok=True)
    return nuevo


def punto_de_partida(registro: dict, carpeta_lotes: str | Path | None = None) -> tuple[str | None, str]:
    """Último comprobante y su fuente. La anotación propia tiene prioridad."""
    ultimo = _ultimo_del_registro(registro)
    if ultimo:
        return ultimo, "anotación de NOMBRES"
    if carpeta_lotes:
        ultimo = ultimo_procesado_en(carpeta_lotes)
        if ultimo:
            return ultimo, "nombre del último BUS (primera vez)"
    return None, ""


def verificar_frontera(
    filas: Sequence[FilaGidi], resultados: Sequence[Resultado], ultimo: str | None, existentes: set[str],
    ventana: int = 150,
) -> dict[str, list[str]]:
    """Detecta PDF faltantes antes del corte y PDF repetidos después del corte."""
    control: dict[str, list[str]] = {"olvidados": [], "ya_hechos": []}
    tope = _clave(ultimo)
    if tope is None:
        return control
    nombres = {nombre.casefold() for nombre in existentes}
    for fila, resultado in zip(filas, resultados, strict=True):
        clave = _clave(fila.comprobante)
        if not resultado.nombre or fila.anulado or clave is None:
            continue
        existe = resultado.nombre.casefold() in nombres
        if clave > tope:
            if existe:
                control["ya_hechos"].append(f"{fila.comprobante} · {resultado.nombre}")
        elif not existe and clave[0] == tope[0] and tope[1] - clave[1] < ventana:
            control["olvidados"].append(f"{fila.comprobante} · {resultado.nombre}")
    return control


# ---------------------------------------------------------------------------
# Plan de descarga de GIDI (20 documentos por descarga, por persona)
# ---------------------------------------------------------------------------


@dataclass
class Tramo:
    orden: int
    responsable: str
    desde: str
    hasta: str
    comprobantes: list[str]

    @property
    def cantidad(self) -> int:
        return len(self.comprobantes)

    @property
    def nombre_archivo(self) -> str:
        return f"{self.orden}.pdf"

    @property
    def nombre_archivo_largo(self) -> str:
        """Nombre utilizado por el plan de descarga anterior."""
        return f"{self.orden:02d} {self.responsable or 'SIN RESPONSABLE'} {self.desde} a {self.hasta}.pdf"


def plan_descarga(filas_nuevas: Sequence[FilaGidi], tamano: int = 20) -> list[Tramo]:
    """Rangos para descargar en GIDI: por persona (columna Creado Por, en el
    orden en que aparece cada una) y de `tamano` en `tamano` documentos de esa
    persona, siguiendo el consecutivo (columna Documento)."""
    por_persona: dict[str, list[str]] = {}
    for f in sorted(filas_nuevas, key=lambda x: _clave(x.comprobante) or (0, 0)):
        if _COMPROBANTE.fullmatch(f.comprobante):
            por_persona.setdefault(f.creado_por, []).append(f.comprobante)
    tramos: list[Tramo] = []
    for persona, lista in por_persona.items():
        for i in range(0, len(lista), tamano):
            parte = lista[i:i + tamano]
            tramos.append(Tramo(len(tramos) + 1, persona, parte[0], parte[-1], parte))
    return tramos


def tramo_de_archivo(nombre: str, tramos: Sequence[Tramo]) -> Tramo | None:
    """Reconoce una descarga numerada o guardada con el nombre anterior."""
    nombre_normalizado = nombre.strip().casefold()
    numero = _DESCARGA_NUMERADA.fullmatch(nombre_normalizado)
    return next((tramo for tramo in tramos if (
        numero and int(numero.group(1)) == tramo.orden
        or tramo.nombre_archivo_largo.casefold() == nombre_normalizado
    )), None)


def nombres_por_pagina(tramo: Tramo, paginas: int) -> tuple[list[str], str]:
    """Nombre provisional de cada página al partir la descarga: «26-02433.pdf».
    Si las páginas no son tantas como documentos del tramo, no se parte (aviso)."""
    if paginas != tramo.cantidad:
        return [], (f"La descarga {tramo.nombre_archivo} tiene {paginas} páginas y el tramo tiene "
                    f"{tramo.cantidad} egresos. No se partió: revisa si algún egreso tiene más de una hoja.")
    return [f"{c}.pdf" for c in tramo.comprobantes], ""


_DESCARGA_NUMERADA = re.compile(r"([0-9]+)\.pdf", re.I)
_DESCARGA_LARGA = re.compile(r"[0-9]{2,} .+ [0-9]{2}-[0-9]{5} a [0-9]{2}-[0-9]{5}\.pdf", re.I)
_NUMERO_EN_HOJA = re.compile(r"(?<!\d)[0-9]{2}-[0-9]{5}(?!\d)|(?<![\d-])[0-9]{1,5}(?!\d)")


@dataclass(frozen=True)
class DescargaPlaneada:
    nombre: str
    numerada: bool


def ordenar_descargas(
    tramos: Sequence[Tramo], nombres: Iterable[str],
) -> tuple[tuple[DescargaPlaneada, ...], tuple[str, ...]]:
    """Relaciona las descargas de la raíz con los tramos en orden numérico."""
    if not tramos:
        return (), ("El plan de descarga está vacío. Revisa el Excel de GIDI y el próximo egreso.",)
    por_tramo: dict[int, DescargaPlaneada] = {}
    sobrantes = []
    for nombre in sorted(nombres, key=str.casefold):
        numerada = _DESCARGA_NUMERADA.fullmatch(nombre)
        if not numerada and not _DESCARGA_LARGA.fullmatch(nombre):
            continue
        tramo = tramo_de_archivo(nombre, tramos)
        if tramo is None or tramo.orden in por_tramo:
            sobrantes.append(nombre)
        else:
            por_tramo[tramo.orden] = DescargaPlaneada(nombre, bool(numerada))

    faltantes = [tramo.nombre_archivo for tramo in sorted(tramos, key=lambda t: t.orden)
                 if tramo.orden not in por_tramo]
    avisos = []
    if faltantes:
        avisos.append(f"Faltan estas descargas del plan. Guárdalas en la carpeta de trabajo.\n{', '.join(faltantes)}")
    if sobrantes:
        avisos.append(f"Sobran estas descargas del plan. Retíralas de la carpeta de trabajo.\n{', '.join(sobrantes)}")
    return tuple(por_tramo[orden] for orden in sorted(por_tramo)), tuple(avisos)


def comprobantes_del_plan(tramos: Sequence[Tramo]) -> tuple[str, ...]:
    """Incluye todos los comprobantes de cada tramo, en el orden del plan."""
    return tuple(c for tramo in sorted(tramos, key=lambda t: t.orden) for c in tramo.comprobantes)


def nombres_particion(comprobantes: Sequence[str], hojas: int) -> tuple[tuple[str, ...], str]:
    """Valida el total de hojas contra la secuencia completa, sin tocar archivos."""
    if not comprobantes or any(not _COMPROBANTE.fullmatch(c) for c in comprobantes):
        return (), "El plan no contiene comprobantes válidos. Revisa el Excel de GIDI."
    if len(set(comprobantes)) != len(comprobantes):
        return (), "El plan contiene comprobantes repetidos. Revisa el Excel de GIDI y vuelve a generar el plan."
    egresos = len(comprobantes)
    if hojas > egresos:
        return (), (f"Las descargas tienen {hojas} hojas y hay {egresos} egresos. Algún egreso tiene más de una hoja. "
                    "Revisa cuál, une sus hojas o quita la hoja de más, y vuelve a pulsar PARTIR.")
    if hojas < egresos:
        return (), (f"Las descargas tienen {hojas} hojas y hay {egresos} egresos, "
                    f"del {min(comprobantes)} al {max(comprobantes)}. "
                    "Revisa que hayas descargado todos los comprobantes y vuelve a pulsar PARTIR.")
    return tuple(f"{comprobante}.pdf" for comprobante in comprobantes), ""


def hojas_sospechosas(
    hojas: Iterable[tuple[str, int, str]], comprobantes: Sequence[str],
) -> tuple[str, ...]:
    """Señala hojas con texto legible donde no aparece un comprobante del plan."""
    esperados = set(comprobantes)
    for comprobante in comprobantes:
        if coincide := _COMPROBANTE.fullmatch(comprobante):
            consecutivo = coincide.group(2)
            esperados.update((consecutivo, str(int(consecutivo))))
    return tuple(
        f"Revisa {archivo}, hoja {numero}. En su texto no aparece ningún comprobante del plan."
        for archivo, numero, texto in hojas
        if texto.strip() and not esperados.intersection(_NUMERO_EN_HOJA.findall(texto))
    )


def comprobante_de_pdf(nombre: str) -> str | None:
    """«26-02433.pdf» → «26-02433» (PDF ya partido por página)."""
    m = re.fullmatch(r"(\d\d-\d{5})\.pdf", nombre.strip(), re.I)
    return m.group(1) if m else None
