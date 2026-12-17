"""Pruebas de LIQUIDAR con textos y libros inventados (nada real en el repositorio)."""
from datetime import date

import openpyxl
import pytest

from liquidar import (
    COL_FECHA_LIQ, COL_JURIDICO, COL_PLATAFORMA, LIQUIDADO, TERMINADO, Cambio, cambios_ya_liquidado, diferencias,
    exportar_revision, leer_revision, pendientes_secop, revisar_carpetas, validar_cambios,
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


def test_anticipada_con_adicion():
    sia = ValoresSia(inicial=20000000, adiciones=2500000, liberaciones=5000000, vigente=17500000)
    p = proponer("281-2026", ACTA_ANTICIPADA, sia, hoy=HOY)
    assert p.valor_total == 22500000 and p.saldo == 5000000 and p.ejecutado == 17500000
    assert p.estado == CONFIRMAR                      # fecha leída una sola vez


def test_saldo_no_leido_no_usa_liberacion_de_sia():
    """E18: lo liberado de SIA no se usa (mezcla liberaciones de presupuesto)."""
    texto = ACTA_ANTICIPADA.replace("$5.000.000", "ilegible").replace("($5.000.000)", "")
    p = proponer("281-2026", texto, ValoresSia(10000000, 0, 4000000, 6000000), hoy=HOY)
    assert p.saldo is None and p.ejecutado is None and p.estado == CONFIRMAR
    assert not any("liberado" in n.lower() for n in p.notas)


def test_liberacion_de_sia_distinta_no_avisa():
    p = proponer("281-2026", ACTA_ANTICIPADA, ValoresSia(10000000, 0, 4000000, 6000000), hoy=HOY)
    assert p.saldo == 5000000 and not any("liberado" in n.lower() for n in p.notas)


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
    assert pendientes(proto, actas) == ["036-2026", "038-2026"]           # 039 ya cerrado, 037 sin acta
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


# ------------------------------------------------------------------ E18: FINAL vs Prototipo
@pytest.fixture
def prototipo18(tmp_path):
    raiz = tmp_path / "Contratos 2026"
    carpetas = {
        "100-2026 - A": ["100-2026 EFINAL 10-01.pdf", "100-ActaLiq-Final.pdf", "100-InformeAct-Final.pdf"],  # pendiente SIA
        "101-2026 - B": ["101-2026 EFINAL 10-01.pdf", "101-ActaLiq-Final.pdf", "101-InformeAct-Final.pdf"],  # ya liq. SIA
        "102-2026 - C": ["102-2026 EFINAL 10-01.pdf", "102-ActaLiq-Final.pdf", "102-InformeAct-Final.pdf"],  # cerrado
        "103-2026 - D": ["103-2026 EFINAL 12-11.pdf", "103-ActaLiq-Final.pdf", "103-InformeAct-Final.pdf"],  # RENDIDO
        "104-2026 - E": ["104-2026 E01 02-03.pdf"],                                                          # TERMINADO sin acta
        "105-2026 - F": ["105-2026 E01 02-03.pdf"],                                                          # en ejecución
    }
    for nombre, archivos in carpetas.items():
        d = raiz / nombre / "03_Ejecucion_y_Cuentas"
        d.mkdir(parents=True)
        for a in archivos:
            (d / a).write_bytes(b"%PDF-1.4")
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Contratos"
    ws.append([1, 2, 3])
    ws.append(["UID", "ID CONTRATO", "CONTRATISTA", "FECHA TERMINACION ACTUAL", "VALOR ACTUAL", "ESTADO JURIDICO",
               "ESTADO PLATAFORMA", "OBSERVACION BREVE", "FECHA APROBACION LIQUIDACION"])
    ws.append(["U", "100-2026", "A", date(2026, 10, 1), 1, "EN EJECUCIÓN", "TERMINADO", None, None])
    ws.append(["U", "101-2026", "B", date(2026, 10, 1), 1, "TERMINADO", "TERMINADO", None, date(2026, 10, 5)])
    ws.append(["U", "102-2026", "C", date(2026, 10, 1), 1, "TERMINADO", "LIQUIDADO", None, None])
    ws.append(["U", "103-2026", "D", date(2026, 12, 2), 1, "TERMINADO", "RENDIDO", None, None])
    ws.append(["U", "104-2026", "E", date(2026, 3, 8), 1, "TERMINADO", "TERMINADO", None, None])
    ws.append(["U", "105-2026", "F", date(2026, 12, 31), 1, "EN EJECUCIÓN", "RENDIDO", None, None])
    wb.save(tmp_path / "proto.xlsx")
    return leer_prototipo(tmp_path / "proto.xlsx"), revisar_carpetas(raiz), tmp_path


def test_prototipo_lee_columnas_nuevas(prototipo18):
    proto, _, _ = prototipo18
    assert proto["100-2026"].estado_juridico == "EN EJECUCION" and proto["100-2026"].fila == 3
    assert proto["101-2026"].fecha_liquidacion == date(2026, 10, 5) and proto["105-2026"].fila == 8


def test_listas_sia_y_secop(prototipo18):
    proto, exp, _ = prototipo18
    actas = {r: e.acta for r, e in exp.items() if e.acta}
    assert pendientes(proto, actas) == ["100-2026"]          # 101 ya tiene fecha, 102 cerrado, 103 RENDIDO
    assert pendientes_secop(proto) == ["101-2026"]
    assert exp["100-2026"].egreso_final and exp["100-2026"].informe_final and not exp["104-2026"].acta


def test_diferencias(prototipo18):
    proto, exp, _ = prototipo18
    d = {(x.contrato, x.columna): x for x in diferencias(proto, exp)}
    assert d[("100-2026", COL_JURIDICO)].propuesto == TERMINADO
    assert d[("103-2026", COL_PLATAFORMA)].propuesto == TERMINADO
    assert d[("104-2026", "")].propuesto == ""                 # solo aviso: sin acta
    assert not any(k[0] in ("102-2026", "105-2026") for k in d)  # cerrado y en ejecución sin nada


def test_validar_cambios(prototipo18):
    proto, _, _ = prototipo18
    buenos, avisos = validar_cambios(proto, [
        Cambio("100-2026", COL_FECHA_LIQ, date(2026, 10, 3)),
        Cambio("100-2026", COL_FECHA_LIQ, date(2026, 10, 3)),     # repetido
        Cambio("101-2026", COL_FECHA_LIQ, date(2026, 10, 9)),     # ya tiene otra fecha
        Cambio("103-2026", COL_FECHA_LIQ, date(2026, 12, 9)),     # RENDIDO
        Cambio("104-2026", COL_FECHA_LIQ, None),                  # sin fecha
        Cambio("100-2026", COL_JURIDICO, TERMINADO),
        Cambio("102-2026", COL_PLATAFORMA, LIQUIDADO),             # nunca
        Cambio("999-2026", COL_JURIDICO, TERMINADO),
    ])
    assert [(b.contrato, b.columna) for b in buenos] == [("100-2026", COL_FECHA_LIQ), ("100-2026", COL_JURIDICO)]
    assert len(avisos) == 5


def test_ya_liquide_solo_listas():
    a = proponer("100-2026", ACTA_TEXTO, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    b = proponer("101-2026", ACTA_SELLO_ILEGIBLE, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    assert [(c.contrato, c.valor) for c in cambios_ya_liquidado([a, b])] == [("100-2026", date(2026, 3, 5))]


def test_excel_revision_ida_y_vuelta(prototipo18):
    proto, exp, tmp = prototipo18
    prop = {"100-2026": proponer("100-2026", ACTA_TEXTO, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)}
    ruta = exportar_revision(proto, exp, prop, tmp / "REVISION.xlsx")
    wb = openpyxl.load_workbook(ruta)
    sia = list(wb["PENDIENTES SIA"].iter_rows(values_only=True))
    assert [f[0] for f in sia[1:]] == ["100-2026", "104-2026"] and sia[1][4].date() == date(2026, 3, 5)
    assert [f[0] for f in wb["PENDIENTES SECOP"].iter_rows(min_row=2, values_only=True)] == ["101-2026"]
    wb["PENDIENTES SIA"]["F2"] = "Sí"
    wb["PENDIENTES SIA"]["F3"] = "si"                               # 104 sin fecha: se avisará
    for fila in wb["DIFERENCIAS"].iter_rows(min_row=2):
        if fila[0].value == "100-2026" and fila[1].value == COL_JURIDICO:
            fila[5].value = "SI"
        if fila[0].value == "104-2026":
            fila[5].value = "SI"                                     # aviso: no se puede aprobar
    wb.save(ruta)
    cambios = leer_revision(ruta)
    assert [(c.contrato, c.columna) for c in cambios] == [("100-2026", COL_FECHA_LIQ), ("104-2026", COL_FECHA_LIQ),
                                                          ("100-2026", COL_JURIDICO)]
    buenos, avisos = validar_cambios(proto, cambios)
    assert len(buenos) == 2 and len(avisos) == 1 and "falta la fecha" in avisos[0]
