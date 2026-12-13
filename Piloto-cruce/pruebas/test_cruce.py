"""Pruebas del CRUCE con datos inventados (nada real en el repositorio)."""
from datetime import date, datetime

import openpyxl
import pytest

from cruce_contratos import (
    CABECERA_CARGA, ejecutar, leer_fecha, leer_valor, normalizar_presupuestal, normalizar_referencia,
)

# ------------------------------------------------------------ normalizar


@pytest.mark.parametrize("texto, esperado", [
    ("470-2026", "470-2026"),
    ("CONTRATO 0470 - 2026", "470-2026"),
    ("CP TC 001 2026", "CP-TC-001-2026"),
    ("CPTC-012-2026", "CP-TC-012-2026"),
    ("CP-SC-3-2026", "CP-SC-003-2026"),
    ("CP TC 036", "CP-TC-036-2026"),
    ("", None),
    (None, None),
])
def test_normalizar_referencia(texto, esperado):
    assert normalizar_referencia(texto, 2026) == esperado


def test_numero_suelto_usa_vigencia():
    assert normalizar_referencia("15", 2026) == "015-2026"


@pytest.mark.parametrize("texto, primero, cantidad", [
    ("26-00189", "26-00189", 1),
    ("CDP 26-189", "26-00189", 1),
    ("26-00189 y 26-00190", "26-00189", 2),
    ("N/A", None, 0),
])
def test_normalizar_presupuestal(texto, primero, cantidad):
    p, todos = normalizar_presupuestal(texto)
    assert p == primero and len(todos) == cantidad


@pytest.mark.parametrize("v, esperado", [
    ("15 de enero de 2026", date(2026, 1, 15)),
    ("1 de septiembre de 2026", date(2026, 9, 1)),
    ("07/10/2026", date(2026, 10, 7)),
    ("2026-10-07", date(2026, 10, 7)),
    (datetime(2026, 3, 4, 0, 0), date(2026, 3, 4)),
    ("N/A", None),
])
def test_leer_fecha(v, esperado):
    r = leer_fecha(v)
    r = r.date() if isinstance(r, datetime) else r
    assert r == esperado


@pytest.mark.parametrize("v, esperado", [
    ("CUATRO MILLONES DE PESOS M/CTE ($4.000.000)", 4000000),
    ("$ 3.066.666,67", 3066666),
    (4750000, 4750000),
    ("N/A", None),
])
def test_leer_valor(v, esperado):
    assert leer_valor(v) == esperado


# ------------------------------------------------------------ archivos de prueba

SECOP_CAB = ["Nombre Entidad", "Nit Entidad", "ID Contrato", "Referencia del Contrato", "Estado Contrato",
             "Descripcion del Proceso", "Fecha de Firma", "Fecha de Inicio del Contrato", "Fecha de Fin del Contrato",
             "TipoDocProveedor", "Documento Proveedor", "Proveedor Adjudicado", "Valor del Contrato",
             "Nombre supervisor", "URLProceso"]

NEYLA_CAB = ["DIRECCIÓN O GESTOR", "RESPONSABLE TÉCNICO", "OBJETO CONTRACTUAL", "RUBRO PRESUPUESTAL",
             "NÚMERO DE CDP", "VALOR CDP", "FECHA EXPEDICIÓN DE CDP", "NÚMERO DE CONSECUTIVO CONTRATO",
             "NÚMERO DE RP", "FECHA EXPEDICIÓN RP", "FECHA SUSCRIPCIÓN CONTRATO", "INICIO DEL CONTRATO",
             "FINALIZACIÓN DEL CONTRATO", "VALOR TOTAL DEL CONTRATO"]


def _secop(uid, ref, firma, valor, supervisor="ANA PRUEBA UNO", estado="En ejecución", nit="890203242"):
    return ["ESE DE PRUEBA", nit, uid, ref, estado, "Objeto SECOP", firma, firma, "2026-12-31", "Cédula de Ciudadanía",
            "100", "CONTRATISTA FICTICIO", valor, supervisor, f"https://community.example/{uid}"]


def _neyla(ref, firma, valor, rp, cdp="26-00100", valor_cdp=None, direccion="GERENCIA", responsable="ANA PRUEBA UNO"):
    return [direccion, responsable, "OBJETO DE NEYLA", "2.1.2 RUBRO FICTICIO", cdp,
            f"$ {valor_cdp or valor}", "1 de octubre de 2026", ref, rp, "2 de octubre de 2026",
            firma, firma, "31 de diciembre de 2026", f"PESOS M/CTE (${valor})"]


@pytest.fixture
def archivos(tmp_path):
    s = openpyxl.Workbook(); ws = s.active; ws.title = "Data"; ws.append(SECOP_CAB)
    ws.append(_secop("UID-1", "100-2026", "2026-10-01", 4000000))           # cargado ya
    ws.append(_secop("UID-2", "CONTRATO 101 - 2026", "2026-10-02", 5000000))  # nuevo limpio
    ws.append(_secop("UID-3", "102-2026", "2026-10-03", 6000000))           # valor distinto
    ws.append(_secop("UID-4", "103-2026", "2026-10-04", 1000000))           # solo SECOP
    ws.append(_secop("UID-5", "CP TC 001 2026", "2026-10-05", 2000000))     # repetido
    ws.append(_secop("UID-6", "CPTC-001-2026", None, 2000000, estado="Cancelado"))
    ws.append(_secop("UID-9", "200-2026", "2026-10-05", 2000000, nit="999"))  # otra entidad
    ws.append(_secop("UID-10", "SIN NUMERO", "2026-10-05", 2000000))
    s.save(tmp_path / "secop.xlsx")

    n = openpyxl.Workbook(); ws = n.active; ws.title = "CONTRATOS 2026"
    ws.append(["BASE DE CONTRATOS"]); ws.append(NEYLA_CAB)
    ws.append(_neyla("100", "1 de octubre de 2026", "4.000.000", "26-00050"))
    ws.append(_neyla("101", "2 de octubre de 2026", "5.000.000", "26-00051"))
    ws.append(_neyla("102", "3 de octubre de 2026", "4.000.000", "26-00052", direccion="GERENTE"))
    ws.append(_neyla("CP TC 001", "5 de octubre de 2026", "2.000.000", "26-00007", valor_cdp="2.500.000"))
    ws.append(_neyla("104", "6 de octubre de 2026", "3.000.000", "26-00054"))  # solo Neyla
    n.save(tmp_path / "neyla.xlsx")

    p = openpyxl.Workbook(); ws = p.active; ws.title = "Contratos"
    ws.append(["Contratos"]); ws.append(["UID", "ID CONTRATO", "# RP", "Direccion"])
    ws.append(["UID-1", "100-2026", "26-00050", "GERENCIA"])
    ws.append(["UID-0", "099-2026", "26-00007", "DIRECCION ADMINISTRATIVA GENERAL"])
    p.save(tmp_path / "proto.xlsx")
    return tmp_path


def _hoja(path, nombre):
    rows = list(openpyxl.load_workbook(path)[nombre].iter_rows(values_only=True))
    return rows


def test_flujo_completo(archivos):
    salida = archivos / "SALIDA.xlsx"
    res = ejecutar(archivos / "secop.xlsx", archivos / "neyla.xlsx", archivos / "proto.xlsx", salida, 2026)

    refs = [f[1] for f in res.para_pegar]
    assert refs == ["101-2026", "102-2026", "CP-TC-001-2026"]          # 100 ya cargado; orden: directos, luego CP
    assert {x["contrato"] for x in res.no_encontrados} == {"103-2026", "104-2026"}
    assert any("sin número" in a for a in res.avisos)

    fila = dict(zip(CABECERA_CARGA, res.para_pegar[1]))
    assert fila["ID Contrato"] == "UID-3"
    assert fila["Valor del Contrato"] == 4000000                       # se deja el de Neyla
    assert fila["NUMERO DE RP"] == "26-00052"
    assert "docUniqueIdentifier=UID-3" in fila["Secop interno"]

    tipos = {(x["contrato"], x["tipo"]) for x in res.revisar}
    assert ("102-2026", "Valor distinto") in tipos
    assert ("102-2026", "Dependencia fuera de la lista") in tipos
    assert ("CP-TC-001-2026", "Referencia repetida en SECOP") in tipos
    assert ("CP-TC-001-2026", "RP repetido") in tipos
    assert ("CP-TC-001-2026", "CDP mayor que el contrato (liberación pendiente)") in tipos
    assert not any(x["contrato"] == "101-2026" for x in res.revisar)   # el limpio no aparece

    cp = dict(zip(CABECERA_CARGA, res.para_pegar[2]))
    assert cp["ID Contrato"] == "UID-5"                                # no el cancelado sin firma

    assert openpyxl.load_workbook(salida).sheetnames == ["PARA PEGAR", "REVISAR", "NO ENCONTRADOS", "RESUMEN"]
    cab = [c for c in _hoja(salida, "PARA PEGAR") if c and c[0] == "ID Contrato"][0]
    assert list(cab[:25]) == CABECERA_CARGA


def test_uid_ya_cargado_con_otro_numero_no_se_repite(archivos):
    wb = openpyxl.load_workbook(archivos / "proto.xlsx"); wb["Contratos"].append(["UID-2", "999-2026", "", ""])
    wb.save(archivos / "proto.xlsx")
    res = ejecutar(archivos / "secop.xlsx", archivos / "neyla.xlsx", archivos / "proto.xlsx", archivos / "o.xlsx", 2026)
    assert "101-2026" not in [f[1] for f in res.para_pegar]


def test_no_toca_los_archivos_de_entrada(archivos):
    antes = {p.name: p.read_bytes() for p in archivos.glob("*.xlsx")}
    ejecutar(archivos / "secop.xlsx", archivos / "neyla.xlsx", archivos / "proto.xlsx", archivos / "o.xlsx", 2026)
    for nombre, contenido in antes.items():
        assert (archivos / nombre).read_bytes() == contenido


def test_falta_hoja_de_neyla(archivos):
    with pytest.raises(ValueError, match="CONTRATOS 2027"):
        ejecutar(archivos / "secop.xlsx", archivos / "neyla.xlsx", archivos / "proto.xlsx", archivos / "o.xlsx", 2027)
