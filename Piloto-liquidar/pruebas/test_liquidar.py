"""Pruebas de LIQUIDAR con textos y libros inventados (nada real en el repositorio)."""
from datetime import date

import openpyxl
import pytest

from liquidar import (
    COL_ETAPA, COL_FECHA_LIQ, COL_JURIDICO, COL_PLATAFORMA, E_CERRADO, E_LIQUIDADO, E_TERMINADO, normalizar_etapa, AL_DIA, LIQUIDADO, TERMINADO, Cambio, cambios_ya_liquidado, diferencias,
    exportar_revision, leer_revision, pendientes_secop, revisar_carpetas, validar_cambios,
    CONFIRMAR, LISTO, Contrato, ValoresSia, buscar_actas, confirmar, exportar, fechas_en, formato_sia_fecha,
    formato_sia_valor, leer_acta, leer_informe_sia, leer_prototipo, normalizar_contrato, pendientes, proponer,
    a_pesos, miles,
)
from decimal import Decimal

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
    assert para == [("CONTRATO", "FECHA LIQUIDACION", "VALOR EJECUTADO", "CARPETA"), ("036-2026", "2026/03/05", "1200000000", None)]
    control = list(wb["CONTROL"].iter_rows(values_only=True))
    assert [c[1] for c in control[1:]] == [LISTO, CONFIRMAR]


def test_saldo_cero_sin_leer_nunca_queda_listo():
    texto = ACTA_TEXTO.replace("SALDO PENDIENTE POR EJECUTAR: | CERO ($0)", "SALDO PENDIENTE POR EJECUTAR: — a |")
    p = proponer("437-2026", texto, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    assert p.saldo == 0 and p.estado == CONFIRMAR
    confirmar(p, saldo=2100000)
    assert p.ejecutado == 9900000 and p.estado == LISTO


# ------------------------------------------------------------------ E18/E19: etapas y Prototipo
@pytest.fixture
def prototipo18(tmp_path):
    raiz = tmp_path / "Contratos 2026"
    completos = ["EFINAL 10-01.pdf", "ActaLiq-Final.pdf", "InformeAct-Final.pdf"]
    carpetas = {
        "100-2026 - A": completos,   # sin etapa, PLATAFORMA TERMINADO -> pendiente SIA (derivada)
        "101-2026 - B": completos,   # sin etapa, con fecha -> pendiente SECOP (derivada)
        "102-2026 - C": completos,   # cerrado (LIQUIDADO)
        "103-2026 - D": completos,   # RENDIDO con egreso final -> proponer TERMINADO EN SIAO
        "104-2026 - E": ["E01 02-03.pdf"],                  # TERMINADO sin acta
        "105-2026 - F": ["E01 02-03.pdf"],                  # en ejecución
        "106-2026 - G": completos,   # etapa puesta a mano LIQUIDADO EN SIAO, plataforma RENDIDO
        "107-2026 - H": completos,   # etapa TERMINADO EN SIAO ya llena -> pendiente SIA
    }
    for nombre, archivos in carpetas.items():
        d = raiz / nombre / "03_Ejecucion_y_Cuentas"
        d.mkdir(parents=True)
        for a in archivos:
            (d / f"{nombre[:3]}-{a}").write_bytes(b"%PDF-1.4")
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Contratos"
    ws.append([1, 2, 3])
    ws.append(["UID", "ID CONTRATO", "CONTRATISTA", "FECHA TERMINACION ACTUAL", "VALOR ACTUAL", "ESTADO JURIDICO",
               "ESTADO PLATAFORMA", "OBSERVACION BREVE", "FECHA APROBACION LIQUIDACION", "Direccion", "ETAPA DE CIERRE"])
    ws.append(["U", "100-2026", "A", date(2026, 10, 1), 1, "EN EJECUCIÓN", "TERMINADO", None, None, "x", None])
    ws.append(["U", "101-2026", "B", date(2026, 10, 1), 1, "TERMINADO", "TERMINADO", None, date(2026, 10, 5), "x", None])
    ws.append(["U", "102-2026", "C", date(2026, 10, 1), 1, "TERMINADO", "LIQUIDADO", None, None, "x", None])
    ws.append(["U", "103-2026", "D", date(2026, 12, 2), 1, "TERMINADO", "RENDIDO", None, None, "x", None])
    ws.append(["U", "104-2026", "E", date(2026, 3, 8), 1, "TERMINADO", "TERMINADO", None, None, "x", None])
    ws.append(["U", "105-2026", "F", date(2026, 12, 31), 1, "EN EJECUCIÓN", "RENDIDO", None, None, "x", None])
    ws.append(["U", "106-2026", "G", date(2026, 11, 1), 1, "TERMINADO", "RENDIDO", None, None, "x", "Liquidado en siao"])
    ws.append(["U", "107-2026", "H", date(2026, 11, 1), 1, "TERMINADO", "TERMINADO", None, None, "x", "TERMINADO EN SIAO"])
    wb.save(tmp_path / "proto.xlsx")
    return leer_prototipo(tmp_path / "proto.xlsx"), revisar_carpetas(raiz), tmp_path


def test_prototipo_lee_columnas_nuevas(prototipo18):
    proto, exp, _ = prototipo18
    assert proto["100-2026"].estado_juridico == "EN EJECUCION" and proto["100-2026"].fila == 3
    assert proto["101-2026"].fecha_liquidacion == date(2026, 10, 5) and proto["105-2026"].fila == 8
    assert proto["106-2026"].etapa == E_LIQUIDADO and proto["100-2026"].etapa == ""
    assert [proto[r].etapa_efectiva for r in ("100-2026", "101-2026", "102-2026", "103-2026")] == \
        [E_TERMINADO, E_LIQUIDADO, E_CERRADO, ""]
    assert str(exp["100-2026"].carpeta).endswith("03_Ejecucion_y_Cuentas")


@pytest.mark.parametrize("texto, esperado", [
    ("terminado en siao", E_TERMINADO), ("2 · EGRESO FINAL EN SIA", E_TERMINADO), ("Liquidado en SIA", E_LIQUIDADO),
    ("CERRADO EN SECOP", E_CERRADO), ("", ""), (None, ""),
])
def test_normalizar_etapa(texto, esperado):
    assert normalizar_etapa(texto) == esperado


def test_listas_sia_y_secop(prototipo18):
    proto, exp, _ = prototipo18
    actas = {r: e.acta for r, e in exp.items() if e.acta}
    assert pendientes(proto, actas) == ["100-2026", "107-2026"]       # 104 sin acta, 103 sin etapa
    assert pendientes_secop(proto) == ["101-2026", "106-2026"]        # la etapa puesta a mano manda


def test_diferencias(prototipo18):
    proto, exp, _ = prototipo18
    d = {(x.contrato, x.columna): x for x in diferencias(proto, exp)}
    assert d[("100-2026", COL_ETAPA)].propuesto == E_TERMINADO        # poner al día
    assert d[("102-2026", COL_ETAPA)].propuesto == E_CERRADO
    assert d[("103-2026", COL_ETAPA)].propuesto == E_TERMINADO        # egreso final en carpeta
    assert d[("100-2026", COL_JURIDICO)].propuesto == TERMINADO
    assert d[("106-2026", COL_PLATAFORMA)].propuesto == TERMINADO     # sigue a la etapa puesta a mano
    assert d[("104-2026", "")].propuesto == ""                       # solo aviso: sin acta
    assert not any(k[0] in ("105-2026", "107-2026") and k[1] for k in d)


def test_validar_cambios(prototipo18):
    proto, _, _ = prototipo18
    buenos, avisos = validar_cambios(proto, [
        Cambio("100-2026", COL_FECHA_LIQ, date(2026, 10, 3)),
        Cambio("100-2026", COL_ETAPA, E_LIQUIDADO),              # avanza un paso
        Cambio("100-2026", COL_ETAPA, E_LIQUIDADO),              # repetido
        Cambio("101-2026", COL_FECHA_LIQ, date(2026, 10, 9)),     # ya tiene otra fecha
        Cambio("103-2026", COL_ETAPA, E_LIQUIDADO),              # salta un paso
        Cambio("102-2026", COL_ETAPA, E_TERMINADO),              # retrocede
        Cambio("104-2026", COL_FECHA_LIQ, None),                  # sin fecha
        Cambio("100-2026", COL_JURIDICO, TERMINADO),
        Cambio("105-2026", COL_PLATAFORMA, LIQUIDADO),            # no cuadra con la etapa
        Cambio("101-2026", COL_ETAPA, E_CERRADO),                # cierre en SECOP: arrastra LIQUIDADO
        Cambio("999-2026", COL_JURIDICO, TERMINADO),
    ])
    assert [(b.contrato, b.columna, b.valor) for b in buenos] == [
        ("100-2026", COL_ETAPA, E_LIQUIDADO), ("101-2026", COL_ETAPA, E_CERRADO),
        ("100-2026", COL_FECHA_LIQ, date(2026, 10, 3)), ("100-2026", COL_JURIDICO, TERMINADO),
        ("101-2026", COL_PLATAFORMA, LIQUIDADO)]
    assert len(avisos) == 6


def test_ya_liquide_solo_listas():
    a = proponer("100-2026", ACTA_TEXTO, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    b = proponer("101-2026", ACTA_SELLO_ILEGIBLE, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)
    assert [(c.contrato, c.columna, c.valor) for c in cambios_ya_liquidado([a, b])] == [
        ("100-2026", COL_FECHA_LIQ, date(2026, 3, 5)), ("100-2026", COL_ETAPA, E_LIQUIDADO)]


def test_carpeta_para_sia(tmp_path):
    p = proponer("392-2026", ACTA_TEXTO, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY,
                 acta=r"C:\Users\ASUS\Documents\Contratos 2026\392-2026 - X\03_Ejecucion_y_Cuentas\392-ActaLiq-Final.pdf")
    assert p.carpeta == r"C:\Users\ASUS\Documents\Contratos 2026\392-2026 - X\03_Ejecucion_y_Cuentas"
    wb = openpyxl.load_workbook(exportar([p], tmp_path / "L.xlsx"))
    assert list(wb["PARA SIA"].iter_rows(values_only=True))[1][3] == p.carpeta
    assert list(wb["CONTROL"].iter_rows(values_only=True))[1][9] == p.carpeta


def test_excel_revision_ida_y_vuelta(prototipo18):
    proto, exp, tmp = prototipo18
    prop = {"100-2026": proponer("100-2026", ACTA_TEXTO, ValoresSia(12000000, 0, 0, 12000000), hoy=HOY)}
    ruta = exportar_revision(proto, exp, prop, tmp / "REVISION.xlsx")
    wb = openpyxl.load_workbook(ruta)
    sia = list(wb["PENDIENTES SIA"].iter_rows(values_only=True))
    assert [f[0] for f in sia[1:]] == ["100-2026", "104-2026", "107-2026"] and sia[1][4].date() == date(2026, 3, 5)
    assert [f[0] for f in wb["PENDIENTES SECOP"].iter_rows(min_row=2, values_only=True)] == ["101-2026", "106-2026"]
    wb["PENDIENTES SIA"]["F2"] = "Sí"
    wb["PENDIENTES SIA"]["F3"] = "si"                               # 104 sin fecha: se avisará
    wb["PENDIENTES SECOP"]["D2"] = "SI"                             # 101 cerrado en SECOP
    al_dia = list(wb["PONER AL DIA"].iter_rows(min_row=2, values_only=True))
    assert [(f[0], f[3]) for f in al_dia] == [("100-2026", E_TERMINADO), ("101-2026", E_LIQUIDADO),
                                              ("102-2026", E_CERRADO), ("104-2026", E_TERMINADO)]
    assert not any(f[4] == AL_DIA for f in wb["DIFERENCIAS"].iter_rows(min_row=2, values_only=True))
    for fila in wb["DIFERENCIAS"].iter_rows(min_row=2):
        if fila[0].value == "103-2026" and fila[1].value == COL_ETAPA:
            fila[5].value = "SI"
        if fila[0].value == "104-2026" and fila[1].value == "(aviso)":
            fila[5].value = "SI"                                     # aviso: no se puede aprobar
    wb.save(ruta)
    cambios = leer_revision(ruta)
    assert [(c.contrato, c.columna) for c in cambios] == [
        ("100-2026", COL_FECHA_LIQ), ("100-2026", COL_ETAPA), ("104-2026", COL_FECHA_LIQ),
        ("101-2026", COL_ETAPA), ("103-2026", COL_ETAPA)]
    buenos, avisos = validar_cambios(proto, cambios)
    assert {(b.contrato, b.columna, b.valor) for b in buenos} == {
        ("100-2026", COL_ETAPA, E_LIQUIDADO), ("101-2026", COL_ETAPA, E_CERRADO),
        ("103-2026", COL_ETAPA, E_TERMINADO), ("100-2026", COL_FECHA_LIQ, date(2026, 3, 5)),
        ("101-2026", COL_PLATAFORMA, LIQUIDADO), ("103-2026", COL_PLATAFORMA, TERMINADO)}
    assert len(avisos) == 1 and "falta la fecha" in avisos[0]


# ------------------------------------------------------------------ 0.4.0 (E19c): centavos y cuadro ESTADO FINANCIERO
# Textos inventados con la forma que deja el OCR en las actas reales (Diego, 2026-12-18: CP-TC-015 y 270).

ACTA_CUADRO_SALDO_EN_BLANCO = """FORMATO ACTA DE TERMINACION Y LIQUIDACION DE MUTUO ACUERDO VERSION: 05
ACTA DE TERMINACION Y LIQUIDACION POR MUTUO ACUERDO
En Giron, Santander, a los cinco (5) DIAS DE MARZO DEL 2026, se reunieron:
7. Que, con base en la documentacion financiera y soportes aportados, se obtiene el siguiente balance financiero
CONTRATO  |($17.500.000) MESES O
VALOR DEL CONTRATO $17.500.000 AAA 4
VALOR EJECUTADO A IIA $15.000.000 E
VALOR DE LA PRESENTE ACTA DE
TERMINACION Y LIQUIDACION DE MUTUO $2.500.000
ACUERDO
sumas IGuALEs | 517.500.000 $17.500.000
Final presentada el dia 5 DE MARZO DEL 2026
"""

ACTA_CENTAVOS = """FORMATO ACTA DE TERMINACION Y LIQUIDACION
3. ESTADO FINANCIERO DEL CONTRATO:
VALOR DEL CONTRATO $60.000.000| |]
VALOR EJECUTADO | $50.654.376.67
VALOR DE LA PRESENTE ACTA DE
- TERMINACION Y LIQUIDACION DE $9,343,615.82
SALDO POR EJECUTAR: > 07
SUMAS IGUALES $60.000.000 $60.000.000
4. Que, de conformidad con el Estado Financiero, se establece que existe un saldo a favor de
la CLINICA GIRON ESE, por valor de DOS MIL SIETE PESOS CON CINCUENTA Y UN
: CENTAVOS ($2.007,51) MCTE del RP
Para constancia se firma en el Municipio San Juan de Giron -Santander, a los 12 dias del mes de noviembre del 2026.
"""


@pytest.mark.parametrize("texto, esperado", [
    ("1.234.567,89", Decimal("1234567.89")),
    ("1234567,89", Decimal("1234567.89")),
    ("1234567", Decimal("1234567.00")),
    ("$ 1.234.567", Decimal("1234567.00")),
    ("2.007", Decimal("2007.00")),            # punto de miles, no decimal
    ("2.007,5", Decimal("2007.50")),
    ("50.654.376.67", Decimal("50654376.67")),  # así lo deja el OCR
    ("9,343,615.82", Decimal("9343615.82")),
    (2000000, Decimal("2000000.00")),
    (59997992.49, Decimal("59997992.49")),     # número de Excel con centavos
    ("", None), (None, None), ("abc", None),
])
def test_a_pesos(texto, esperado):
    assert a_pesos(texto) == esperado


def test_miles_muestra_centavos_solo_si_hay():
    assert miles(Decimal("1234567.00")) == "1.234.567"
    assert miles(Decimal("2007.51")) == "2.007,51"
    assert miles(2000000) == "2.000.000"
    assert miles(None) == ""


def test_formato_sia_con_centavos():
    assert formato_sia_valor(Decimal("59997992.49")) == "5999799249"
    assert formato_sia_valor("1.234.567,89") == "123456789"
    assert formato_sia_valor(2000000) == "200000000"


def test_cp_tc_015_saldo_con_centavos():
    r = leer_acta(ACTA_CENTAVOS, None, HOY)
    assert r.saldo == Decimal("2007.51")                       # antes: 200751 (se perdía la coma)
    assert r.ejecutado_acta == Decimal("50654376.67") and r.presente_acta == Decimal("9343615.82")
    p = proponer("CP-TC-015-2026", ACTA_CENTAVOS, ValoresSia(Decimal("60000000"), 0, 0, None), hoy=HOY)
    assert p.saldo == Decimal("2007.51") and p.ejecutado == Decimal("59997992.49")
    assert not any("no suma" in n for n in p.notas)            # 50.654.376,67 + 9.343.615,82 + 2.007,51 = 60.000.000
    assert formato_sia_valor(p.ejecutado) == "5999799249"


def test_cuadro_que_no_suma_avisa():
    texto = ACTA_CENTAVOS.replace("$50.654.376.67", "$40.654.376.67")
    p = proponer("CP-TC-015-2026", texto, ValoresSia(Decimal("60000000"), 0, 0, None), hoy=HOY)
    assert any("no suma" in n for n in p.notas) and p.estado == CONFIRMAR


def test_270_saldo_en_blanco_es_cero_si_el_cuadro_suma():
    """Mutuo acuerdo: ejecutado 15.000.000 + esta acta 2.500.000 = total 17.500.000 -> saldo 0 (no 2.500.000)."""
    r = leer_acta(ACTA_CUADRO_SALDO_EN_BLANCO, None, HOY)
    assert r.saldo is None and r.ejecutado_acta == 15000000 and r.presente_acta == 2500000
    p = proponer("270-2026", ACTA_CUADRO_SALDO_EN_BLANCO, ValoresSia(Decimal("17500000"), 0, 0, None), hoy=HOY)
    assert p.saldo == 0 and p.ejecutado == 17500000
    assert any("Saldo en blanco" in n for n in p.notas)
    assert p.estado == CONFIRMAR                                # saldo no leído: Diego lo ve en el recorte


def test_cuadro_que_suma_menos_avisa_sin_inventar_saldo():
    p = proponer("270-2026", ACTA_CUADRO_SALDO_EN_BLANCO, ValoresSia(Decimal("20000000"), 0, 0, None), hoy=HOY)
    assert p.saldo == 0 and any(n.startswith("Ojo:") for n in p.notas) and p.estado == CONFIRMAR


def test_digito_suelto_del_ocr_no_se_pega_al_importe():
    r = leer_acta("VALOR EJECUTADO $15.000.000 4\nVALOR DE LA PRESENTE ACTA DE\nTERMINACION $2.500.000\n", None, HOY)
    assert r.ejecutado_acta == 15000000 and r.presente_acta == 2500000


def test_confirmar_acepta_texto_con_centavos():
    p = proponer("CP-TC-015-2026", ACTA_CENTAVOS, ValoresSia(Decimal("60000000"), 0, 0, None), hoy=HOY)
    confirmar(p, saldo="2.007,51")
    assert p.ejecutado == Decimal("59997992.49")


def test_informe_sia_conserva_centavos(tmp_path):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["CODIGO CONTRATO", "VALOR INICIAL CONTRATO", "ADICIONES", "LIBERACIONES", "VALOR VIGENTE"])
    ws.append(["CP-TC-015-2026", 59999999.99, 0.01, 0, 60000000])
    wb.save(tmp_path / "sia.xlsx")
    sia = leer_informe_sia(tmp_path / "sia.xlsx")
    assert sia["CP-TC-015-2026"].inicial == Decimal("59999999.99") and sia["CP-TC-015-2026"].total == 60000000


def test_exportar_con_centavos(tmp_path):
    p = proponer("CP-TC-015-2026", ACTA_CENTAVOS, ValoresSia(Decimal("60000000"), 0, 0, None), hoy=HOY)
    confirmar(p, fecha=date(2026, 11, 12))
    salida = exportar([p], tmp_path / "LIQ.xlsx")
    wb = openpyxl.load_workbook(salida)
    assert list(wb["PARA SIA"].iter_rows(values_only=True))[1][:3] == ("CP-TC-015-2026", "2026/11/12", "5999799249")
    fila = list(wb["CONTROL"].iter_rows(min_row=2))[0]
    assert fila[5].value == pytest.approx(59997992.49) and fila[5].number_format == "#,##0.00"
