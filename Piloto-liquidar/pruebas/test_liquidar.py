"""Pruebas de LIQUIDAR con textos y libros inventados (nada real en el repositorio)."""
from datetime import date

import openpyxl
import pytest

from liquidar import (
    CONFIRMAR, LISTO, Contrato, ValoresSia, buscar_actas, confirmar, exportar, fechas_en, formato_sia_fecha,
    formato_sia_valor, leer_acta, leer_informe_sia, leer_prototipo, normalizar_contrato, pendientes, proponer,
)

HOY = date(2026, 12, 14)

ACTA_TEXTO = """FORMATO ACTA DE TERMINACION Y LIQUIDACION DE MUTUO ACUERDO VERSION: 05 FECHA: 03-12-2025
VALOR TOTAL DEL CONTRATO DOCE MILLONES DE PESOS ($12.000.000)
En Giron, Santander, a los cinco (5) DIAS DE MARZO DEL 2026, se reunieron:
3. Que, el contrato tuvo como fecha de terminacion Inicial el dia 01 DE MARZO DEL 2026
constancia de ello en el Acta Final presentada el dia 5 DE MARZO DEL 2026
SALDO PENDIENTE POR EJECUTAR: | CERO ($0)
concepto, una vez se haga efectivo el pago del que trata el numeral anterior a los 05 de marzo del 2026.
"""

ACTA_SELLO = """FORMATO ACTA DE TERMINACION Y LIQUIDACION DE MUTUO ACUERDO
En Giron, Santander, el dia 0 5 / 1 1 / 2 6 , se reunieron:
Final presentada el dia 0 5 / 1 1 / 2 6
SALDO PENDIENTE POR EJECUTAR: CERO ($0)
"""

ACTA_SELLO_ILEGIBLE = """FORMATO ACTA DE TERMINACION Y LIQUIDACION DE MUTUO ACUERDO
En Giron, Santander, el dia , se reunieron:
Final presentada el dia — greeter
SALDO PENDIENTE POR EJECUTAR: ee oe
"""

ACTA_ANTICIPADA = """ACTA DE TERMINACION ANTICIPADA DE MUTUO ACUERDO VERSION: 04 | FECHA: 27/05/2025
SALDO POR EJECUTAR: $5.000.000
existe un saldo a favor de la CLINICA GIRON ESE, por valor de CINCO MILLONES DE PESOS ($5.000.000)
Para constancia se firma en el Municipio San Juan de Giron -Santander, a los 03 dias del mes de junio del 2026 (03/06/2026).
"""


@pytest.mark.parametrize("texto, esperado", [
    (" 10 de marzo del 2026.", date(2026, 3, 10)),
    (" cinco (5) DIAS DE MARZO DEL 2026", date(2026, 3, 5)),
    (" Once (11) dias del mes de marzo del 2026", date(2026, 3, 11)),
    (" 0 4 DIC 2026 , se", date(2026, 12, 4)),
    (" 2 4 Nov 2026", date(2026, 11, 24)),
    (" 05/11/26", date(2026, 11, 5)),
    (" 2 3 / 1 0 / 2 6", date(2026, 10, 23)),
])
def test_fechas_en(texto, esperado):
    assert fechas_en(texto)[0] == esperado


def test_lectura_texto():
    r = leer_acta(ACTA_TEXTO, date(2026, 3, 1), HOY)
    assert r.formato == "MUTUO ACUERDO"
    assert r.fecha == date(2026, 3, 5) and r.fecha_votos == 3
    assert r.saldo == 0 and r.valor_total == 12000000


def test_lectura_sello():
    r = leer_acta(ACTA_SELLO, None, HOY)
    assert r.fecha == date(2026, 11, 5) and r.fecha_votos == 2


def test_lectura_anticipada():
    r = leer_acta(ACTA_ANTICIPADA, None, HOY)
    assert r.formato == "TERMINACION ANTICIPADA"
    assert r.saldo == 5000000 and r.fecha == date(2026, 6, 3)


def test_fecha_futura_o_anterior_se_descarta():
    r = leer_acta("En Giron, Santander, a los 05 de marzo del 2028, se reunieron:", None, HOY)
    assert r.fecha is None
    r = leer_acta("Final presentada el dia 05 de enero del 2026.", date(2026, 6, 1), HOY)
    assert r.fecha is None


def test_propuesta_lista():
    p = proponer("036-2026", ACTA_TEXTO, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    assert p.estado == LISTO and p.ejecutado == 12000000 and p.fecha == date(2026, 3, 5)


def test_propuesta_sello_ilegible_pide_fecha_y_propone_cero():
    p = proponer("452-2026", ACTA_SELLO_ILEGIBLE, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    assert p.estado == CONFIRMAR and p.fecha is None and p.saldo == 0
    assert any("Fecha no leída" in n for n in p.notas)
    confirmar(p, fecha=date(2026, 11, 3))
    assert p.estado == LISTO and p.ejecutado == 12000000


def test_anticipada_con_adicion_y_liberacion():
    sia = ValoresSia(inicial=20000000, adiciones=2500000, liberaciones=5000000, vigente=17500000)
    p = proponer("281-2026", ACTA_ANTICIPADA, sia, hoy=HOY)
    assert p.valor_total == 22500000 and p.saldo == 5000000 and p.ejecutado == 17500000
    assert p.estado == CONFIRMAR                      # fecha leída una sola vez


def test_saldo_no_leido_usa_liberacion_de_sia():
    texto = ACTA_ANTICIPADA.replace("$5.000.000", "ilegible").replace("($5.000.000)", "")
    p = proponer("281-2026", texto, ValoresSia(10000000, 0, 4000000, 6000000), hoy=HOY)
    assert p.saldo == 4000000 and p.ejecutado == 6000000
    assert any("liberado en SIA" in n for n in p.notas)


def test_saldo_distinto_de_liberacion_se_marca():
    p = proponer("281-2026", ACTA_ANTICIPADA, ValoresSia(10000000, 0, 4000000, 6000000), hoy=HOY)
    assert p.estado == CONFIRMAR and any("liberado" in n for n in p.notas)


def test_sin_sia_usa_prototipo():
    p = proponer("036-2026", ACTA_TEXTO, None, Contrato("036-2026", "TERMINADO", 12000000, date(2026, 3, 1)), hoy=HOY)
    assert p.valor_total == 12000000 and p.estado == CONFIRMAR


def test_formato_sia():
    assert formato_sia_fecha(date(2026, 3, 5)) == "2026/03/05"
    assert formato_sia_valor(2000000) == "200000000"


@pytest.mark.parametrize("texto, esperado", [
    ("090-2026 - NOMBRE", "090-2026"), ("90-2026", "090-2026"), ("CP-TC-014-2026", "CP-TC-014-2026"),
    ("CP TC 14 2026", "CP-TC-014-2026"), ("sin numero", None),
])
def test_normalizar_contrato(texto, esperado):
    assert normalizar_contrato(texto) == esperado


@pytest.fixture
def entorno(tmp_path):
    raiz = tmp_path / "Contratos 2026"
    for nombre, archivos in {
        "036-2026 - PERSONA A": ["036-2026 E01 02-03.pdf", "036-ActaLiq-Final.pdf"],
        "037-2026 - PERSONA B": ["037-2026 E01 02-03.pdf"],
        "038-2026 - PERSONA C": ["038-Actaliquidacion.pdf", "038-ActaLiq-final.pdf"],
        "039-2026 - PERSONA D": ["039-ActaLiq-Final.pdf"],
    }.items():
        d = raiz / nombre / "03_Ejecucion_y_Cuentas"
        d.mkdir(parents=True)
        for a in archivos:
            (d / a).write_bytes(b"%PDF-1.4")
    p = openpyxl.Workbook(); ws = p.active; ws.title = "Contratos"
    ws.append(["Contratos"]); ws.append(["UID", "ID CONTRATO", "ESTADO PLATAFORMA", "VALOR ACTUAL", "FECHA TERMINACION ACTUAL"])
    ws.append(["U1", "036-2026", "TERMINADO", 12000000, date(2026, 3, 1)])
    ws.append(["U2", "037-2026", "RENDIDO", 9000000, date(2026, 12, 31)])
    ws.append(["U3", "038-2026", "TERMINADO", 8000000, date(2026, 3, 4)])
    ws.append(["U4", "039-2026", "LIQUIDADO", 8000000, date(2026, 3, 4)])
    p.save(tmp_path / "proto.xlsx")
    s = openpyxl.Workbook(); ws = s.active
    ws.append(["Informe_Contratos_Extendido"])
    ws.append(["NIT", "CÓDIGO\nCONTRATO", "VALOR INICIAL\nCONTRATO", "ADICIONES", "LIBERACIONES", "VALOR VIGENTE"])
    ws.append([890203242, "036-2026", 12000000.0, 0.0, 0.0, 12000000.0])
    ws.append([890203242, "038-2026", 6000000.0, 2000000.0, 0.0, 8000000.0])
    s.save(tmp_path / "sia.xlsx")
    return tmp_path


def test_pendientes_y_exportar(entorno):
    actas = buscar_actas(entorno / "Contratos 2026")
    assert set(actas) == {"036-2026", "038-2026", "039-2026"}
    assert actas["038-2026"].name == "038-ActaLiq-final.pdf"            # se prefiere la «final»
    proto = leer_prototipo(entorno / "proto.xlsx")
    assert pendientes(proto, actas) == ["036-2026", "038-2026"]           # 039 ya liquidado, 037 sin acta
    sia = leer_informe_sia(entorno / "sia.xlsx")
    assert sia["038-2026"].total == 8000000
    props = [proponer("036-2026", ACTA_TEXTO, sia["036-2026"], proto["036-2026"], hoy=HOY),
             proponer("038-2026", ACTA_SELLO_ILEGIBLE, sia["038-2026"], proto["038-2026"], hoy=HOY)]
    salida = exportar(props, entorno / "LIQ.xlsx")
    wb = openpyxl.load_workbook(salida)
    para = list(wb["PARA SIA"].iter_rows(values_only=True))
    assert para == [("CONTRATO", "FECHA LIQUIDACION", "VALOR EJECUTADO"), ("036-2026", "2026/03/05", "1200000000")]
    control = list(wb["CONTROL"].iter_rows(values_only=True))
    assert [c[1] for c in control[1:]] == [LISTO, CONFIRMAR]


def test_saldo_cero_sin_leer_nunca_queda_listo():
    texto = ACTA_TEXTO.replace("SALDO PENDIENTE POR EJECUTAR: | CERO ($0)", "SALDO PENDIENTE POR EJECUTAR: — a |")
    p = proponer("437-2026", texto, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    assert p.saldo == 0 and p.estado == CONFIRMAR
    confirmar(p, saldo=2100000)
    assert p.ejecutado == 9900000 and p.estado == LISTO
