"""Etapa P5 · contratos nuevos e informes (Ev/28, D-20, D-21).

Tres piezas, todas puras (no tocan disco; NOMBRES hace la parte de Windows):
1. Listas para PEGADOR secuencial (sustituye las listas que Diego pedía a ChatGPT).
2. Plan de ARCHIVAR: contratos nuevos a 01/02 e informes a 03 del expediente
   (sustituye Proc_Egresos + RUTAS). Nada dudoso se mueve: queda en REVISAR.
3. Plan de COMPRIMIR (opcional, después de revisar firmas): qué archivos pasan de
   4.000 KB, con qué perfil de Ghostscript se intentan y cuándo proponer dividir.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import PureWindowsPath
from typing import Callable, Iterable, Sequence

from .nucleo import (
    Config,
    _limpio,
    _quitar_extension,
    indice_expedientes,
    nombrar_contrato,
    nombrar_informe,
    normalizar_contrato,
    tipo_documento,
)

# ---------------------------------------------------------------------------
# 1 · Listas para PEGADOR
# ---------------------------------------------------------------------------

# Documentos que se descargan uno por contrato (en este orden los ofrece la ventana).
LISTAS_DESCARGA = ("contrato", "designacion", "acta_inicio", "rp", "etapa_precontractual")
# Patrón al dividir la etapa precontractual (Diego: primero CDP, luego estudios previos).
PATRON_DIRECTO = ("cdp", "estudios_previos")
# CP: además invitación, oferta, evaluación y selección (= adjudicación). Orden POR CONFIRMAR
# con Diego; la ventana debe dejar cambiarlo sin tocar código.
PATRON_CP = ("cdp", "estudios_previos", "invitacion", "oferta", "evaluacion", "seleccion")


@dataclass
class Numeros:
    validos: list[str] = field(default_factory=list)      # «001», «CP-TC-012» (sin año), sin repetir
    no_reconocidos: list[str] = field(default_factory=list)
    repetidos: list[str] = field(default_factory=list)


def leer_numeros(texto: str) -> Numeros:
    """Columna copiada de Excel (un número por línea: «001-2026», «CP-TC-012-2026», «1»)."""
    salida = Numeros()
    for linea in str(texto or "").replace("\r", "\n").split("\n"):
        celda = linea.split("\t")[0].strip()
        if not celda:
            continue
        n = normalizar_contrato(celda)
        if n is None:
            salida.no_reconocidos.append(celda)
        elif n in salida.validos:
            salida.repetidos.append(celda)
        else:
            salida.validos.append(n)
    return salida


def lista_pegador(numeros: Sequence[str], claves: Sequence[str], cfg: Config | None = None,
                  claves_cp: Sequence[str] | None = None) -> list[str]:
    """Una línea por documento, en el orden en que Diego descarga o divide.
    Con varias claves alterna por contrato: 001 CDP, 001 Estudios previos, 002 CDP…"""
    cfg = cfg or Config()
    lineas = []
    for n in numeros:
        propias = claves_cp if (claves_cp is not None and n.startswith("CP-")) else claves
        for clave in propias:
            lineas.append(f"{n} {cfg.tipos[clave]}")
    return lineas


def texto_para_portapapeles(lineas: Iterable[str]) -> str:
    """PEGADOR carga «una columna copiada desde Excel»: líneas separadas por CRLF."""
    return "\r\n".join(lineas) + "\r\n"


# ---------------------------------------------------------------------------
# 2 · Plan de ARCHIVAR
# ---------------------------------------------------------------------------


@dataclass
class Movimiento:
    origen: str               # ruta completa del PDF en la carpeta de trabajo
    nombre: str = ""          # nombre final (vacío si no se mueve)
    destino: str = ""         # carpeta final
    contrato: str = ""        # «001-2026»
    estado: str = "REVISAR"   # OK | REVISAR | OMITIR
    motivo: str = ""


@dataclass
class PlanArchivar:
    movimientos: list[Movimiento]
    avisos: list[str]         # faltantes por contrato, informativos

    @property
    def listos(self) -> list[Movimiento]:
        return [m for m in self.movimientos if m.estado == "OK"]


def indice_varios(raices: Sequence[tuple[str, int, Iterable[str]]]) -> dict[str, str]:
    """[(raíz, año, nombres de carpetas)] → {«001-2026»: ruta}. Une Contratos 2026 y 2027."""
    indice: dict[str, str] = {}
    for raiz, anio, nombres in raices:
        for k, v in indice_expedientes(nombres, raiz, anio).items():
            indice.setdefault(k, v)
    return indice


def _parecida(base: str, indice: dict[str, str]) -> str:
    """Carpeta con el mismo número y otro año (p. ej. «092-2016»): solo se sugiere."""
    for k, v in indice.items():
        if k.rsplit("-", 1)[0] == base:
            return PureWindowsPath(v).name
    return ""


def _marcar_repetidos(movs: list[Movimiento], existentes: Callable[[str], set[str]]) -> None:
    vistos: dict[str, list[Movimiento]] = {}
    for m in movs:
        if m.estado == "OK":
            vistos.setdefault((m.destino + "\\" + m.nombre).lower(), []).append(m)
    for grupo in vistos.values():
        if len(grupo) > 1:
            for m in grupo:
                m.estado, m.motivo = "REVISAR", "dos archivos terminarían con el mismo nombre"
    for m in movs:
        if m.estado == "OK" and m.nombre.lower() in {x.lower() for x in existentes(m.destino)}:
            m.estado, m.motivo = "REVISAR", "ya existe un archivo con ese nombre en el expediente (no se sobrescribe)"


ESPERADOS_DIRECTO = ("cdp", "estudios_previos", "rp", "contrato", "acta_inicio", "designacion")
ESPERADOS_CP = ESPERADOS_DIRECTO + ("invitacion", "oferta", "evaluacion", "seleccion")


def plan_archivar_contratos(archivos: Sequence[str], indice: dict[str, str], anio: int,
                            existentes: Callable[[str], set[str]] = lambda _c: set(),
                            cfg: Config | None = None) -> PlanArchivar:
    """`archivos` = rutas de los PDF de la carpeta de trabajo (cualquier carpeta de Descargas).
    `anio` = año de la tanda (2026 o 2027): los nombres «001 Contrato» no traen año."""
    cfg = cfg or Config()
    movs: list[Movimiento] = []
    tipos_por_contrato: dict[str, set[str]] = {}
    for ruta in archivos:
        nombre = PureWindowsPath(ruta).name
        m = Movimiento(origen=ruta)
        movs.append(m)
        if not re.search(r"\.pdf\s*$", nombre, re.I):
            m.estado, m.motivo = "OMITIR", "no es PDF"
            continue
        clave = tipo_documento(nombre)
        if clave == "etapa_precontractual":
            m.estado, m.motivo = "OMITIR", "etapa precontractual completa: no se archiva"
            continue
        r = nombrar_contrato(nombre, None, cfg)
        if r.estado != "OK":
            m.motivo = r.motivo or "no se reconoce"
            continue
        base = normalizar_contrato(nombre)
        contrato = f"{base}-{anio}"
        explicito = normalizar_contrato(nombre, anio, con_vigencia=True)
        if explicito != contrato:
            m.motivo = f"el contrato {explicito} no corresponde al año seleccionado ({anio})"
            continue
        m.contrato, m.nombre = contrato, r.nombre
        carpeta = indice.get(contrato)
        if not carpeta:
            parecida = _parecida(base, indice)
            m.motivo = f"no encuentro la carpeta de {contrato}" + (f" (¿será «{parecida}»?)" if parecida else "")
            continue
        m.destino = str(PureWindowsPath(carpeta) / r.extra)
        m.estado = "OK"
        tipos_por_contrato.setdefault(contrato, set()).add(clave)
    _marcar_repetidos(movs, existentes)
    avisos = []
    for contrato, tipos in sorted(tipos_por_contrato.items()):
        carpeta = indice[contrato]
        ya = set()
        for sub in (cfg.sub_precontractual, cfg.sub_contractual):
            for n in existentes(str(PureWindowsPath(carpeta) / sub)):
                t = tipo_documento(n)
                if t:
                    ya.add(t)
        esperados = ESPERADOS_CP if contrato.startswith("CP-") else ESPERADOS_DIRECTO
        faltan = [cfg.tipos[t] for t in esperados if t not in tipos | ya]
        if faltan:
            avisos.append(f"{contrato}: falta {', '.join(faltan)}")
    return PlanArchivar(movs, avisos)


_NUM_EN_NOMBRE = re.compile(r"inf(?:orme)?\s*(?:de\s+)?act\w*[\s\-_]*0*(\d{1,2})(?!\d)|inf\w*[\s\-_]+0*(\d{1,2})(?!\d)", re.I)


def plan_archivar_informes(archivos: Sequence[tuple[str, str]], indice: dict[str, str], anio: int,
                           existentes: Callable[[str], set[str]] = lambda _c: set(),
                           cfg: Config | None = None) -> PlanArchivar:
    """`archivos` = [(ruta del PDF, carpeta de cuenta: «5», «FINAL», «ACTAS»)].
    Avisa lo que hoy detecta ChatGPT: número de informe distinto de la carpeta y
    contrato sin expediente (error de digitación)."""
    cfg = cfg or Config()
    movs: list[Movimiento] = []
    for ruta, grupo in archivos:
        nombre = PureWindowsPath(ruta).name
        m = Movimiento(origen=ruta)
        movs.append(m)
        if not re.search(r"\.pdf\s*$", nombre, re.I):
            m.estado, m.motivo = "OMITIR", "no es PDF"
            continue
        r = nombrar_informe(nombre, grupo, cfg)
        if r.estado != "OK":
            m.motivo = r.motivo or "sin número de contrato"
            continue
        dice = _NUM_EN_NOMBRE.search(_limpio(_quitar_extension(nombre)))
        g = re.fullmatch(r"\D*0*(\d{1,2})", str(grupo or "").strip())
        if dice and g and int(dice.group(1) or dice.group(2)) != int(g.group(1)):
            m.motivo = f"el archivo dice informe {int(dice.group(1) or dice.group(2)):02d} y está en la carpeta {grupo}"
            m.nombre = r.nombre
            continue
        base = normalizar_contrato(nombre)
        contrato = f"{base}-{anio}"
        explicito = normalizar_contrato(nombre, anio, con_vigencia=True)
        if explicito != contrato:
            m.motivo = f"el contrato {explicito} no corresponde al año seleccionado ({anio})"
            continue
        m.contrato, m.nombre = contrato, r.nombre
        carpeta = indice.get(contrato)
        if not carpeta:
            parecida = _parecida(base, indice)
            m.motivo = f"no encuentro la carpeta de {contrato}" + (f" (¿será «{parecida}»?)" if parecida else "")
            continue
        m.destino = str(PureWindowsPath(carpeta) / cfg.sub_ejecucion)
        m.estado = "OK"
    _marcar_repetidos(movs, existentes)
    return PlanArchivar(movs, [])


# ---------------------------------------------------------------------------
# 3 · COMPRIMIR (opcional)
# ---------------------------------------------------------------------------

LIMITE_SIA = 4_000 * 1024   # «4.000 KB» de SIA Observa; se apunta un 5 % por debajo
META = int(LIMITE_SIA * 0.95)

# Perfiles en orden: primero el que menos calidad quita. 150 ppp conserva legibles las firmas
# escaneadas; 110 ppp solo si no bastó. Nunca se baja de 100 ppp.
PERFILES = (
    ("150 ppp", ["-dPDFSETTINGS=/ebook"]),
    ("110 ppp", ["-dPDFSETTINGS=/ebook", "-dDownsampleColorImages=true", "-dColorImageResolution=110",
                 "-dDownsampleGrayImages=true", "-dGrayImageResolution=110",
                 "-dDownsampleMonoImages=true", "-dMonoImageResolution=300"]),
)


def argumentos_ghostscript(perfil: Sequence[str], entrada: str, salida: str) -> list[str]:
    return ["-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.5", "-dNOPAUSE", "-dBATCH", "-dQUIET",
            "-dDetectDuplicateImages=true", *perfil, f"-sOutputFile={salida}", entrada]


def necesita_comprimir(tamano: int) -> bool:
    return tamano > META


def decidir(tamano_original: int, intentos: Sequence[int]) -> tuple[str, int | None]:
    """Tras probar los perfiles (tamaños resultantes en orden) decide:
    ('CONSERVAR', None) si ya estaba bajo el límite; ('USAR', i) el primer perfil que baja
    de la meta; ('DIVIDIR', i) si ninguno baja (i = el más pequeño, del que se parte)."""
    if not necesita_comprimir(tamano_original):
        return ("CONSERVAR", None)
    for i, t in enumerate(intentos):
        if t <= META:
            return ("USAR", i)
    validos = [(t, i) for i, t in enumerate(intentos) if t < tamano_original]
    if not validos:
        return ("DIVIDIR", None)          # partir el original
    return ("DIVIDIR", min(validos)[1])


def partes_necesarias(tamano: int, paginas: int) -> int:
    """Cuántas partes (por páginas, a partes iguales) para quedar bajo la meta. Mín. 2."""
    n = max(2, -(-tamano // META))
    return min(n, max(paginas, 1))


def nombre_parte(nombre: str, i: int) -> str:
    """«430-InformeAct-05.pdf» → «430-InformeAct-05_Parte1.pdf» (Ev/28: forma de Diego)."""
    base = re.sub(r"[_\s-]*parte\s*\d+$", "", _quitar_extension(nombre), flags=re.I)
    return f"{base}_Parte{i}.pdf"
