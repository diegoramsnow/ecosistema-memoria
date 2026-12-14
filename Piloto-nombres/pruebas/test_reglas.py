"""Casos tomados literalmente de las cuatro reglas que Diego usaba en ChatGPT."""
import pytest
from reglas_documentales import (
    Config, extraer_cuenta, contrato_desde_concepto, indice_expedientes,
    nombrar_contrato, nombrar_egreso, nombrar_informe, normalizar_contrato,
    procesar_contratos, procesar_egresos, procesar_informes,
)

# ---- Normalización del número de contrato ---------------------------------
@pytest.mark.parametrize("entrada,esperado", [
    ("1", "001"), ("09", "009"), ("25", "025"), ("484", "484"),
    ("CPTC 1", "CP-TC-001"), ("CP TC 15", "CP-TC-015"), ("CP-TC-33", "CP-TC-033"),
    ("CP TC 039", "CP-TC-039"), ("2.001", "001"), ("052 - 2026", "052"),
    ("cp-sc-022", "CP-SC-022"), ("sin numero", None), ("", None),
])
def test_normalizar(entrada, esperado):
    assert normalizar_contrato(entrada) == esperado

@pytest.mark.parametrize("entrada,esperado", [
    ("1-2026", "001-2026"), ("9-2026", "009-2026"), ("62-2026", "062-2026"),
    ("296-2026", "296-2026"), ("CP TC 9-2026", "CP-TC-009-2026"),
    ("CP-TC-015-2026", "CP-TC-015-2026"), ("484", "484-2026"),
])
def test_normalizar_con_vigencia(entrada, esperado):
    assert normalizar_contrato(entrada, 2026, con_vigencia=True) == esperado

# ---- Nombrar contratos ----------------------------------------------------
def test_ejemplo_regla_contratos():
    filas = [("Contratos", None), ("484.pdf", None), ("485.pdf", None), ("486.pdf", None),
             ("Actas de inicio", None), ("484.pdf", None), ("485.pdf", None), ("486.pdf", None),
             ("CDP", None), ("484.pdf", None), ("485.pdf", None), ("486.pdf", None)]
    salida = [r.nombre for r in procesar_contratos(filas)]
    assert salida == ["", "484 Contrato.pdf", "485 Contrato.pdf", "486 Contrato.pdf",
                      "", "484 Acta de inicio.pdf", "485 Acta de inicio.pdf", "486 Acta de inicio.pdf",
                      "", "484 CDP.pdf", "485 CDP.pdf", "486 CDP.pdf"]
    assert len(salida) == len(filas)  # nunca se corre una fila

@pytest.mark.parametrize("entrada,carpeta,esperado", [
    ("484 contrato.PDF", None, "484 Contrato.pdf"),
    ("484  Acta de Inicio.pdf.pdf", None, "484 Acta de inicio.pdf"),
    ("cp tc 33 evaluacion.pdf", None, "CP-TC-033 Evaluacion.pdf"),
    ("CP-TC-033 Invitación.pdf", None, "CP-TC-033 Invitacion.pdf"),
    ("1.pdf", "Estudios previos", "001 Estudios previos.pdf"),
    ("001 Etapa precontractual.pdf", None, "001 Etapa precontractual.pdf"),
    ("484 designacion supervisor.pdf", None, "484 Designacion de supervisor.pdf"),
])
def test_nombrar_contrato(entrada, carpeta, esperado):
    assert nombrar_contrato(entrada, carpeta).nombre == esperado

def test_contrato_con_vigencia():
    cfg = Config(vigencia_en_contratos=True)
    assert nombrar_contrato("484 Contrato.pdf", cfg=cfg).nombre == "484-2026 Contrato.pdf"
    assert nombrar_contrato("CP-TC-033-2026 Contrato.pdf", cfg=cfg).nombre == "CP-TC-033-2026 Contrato.pdf"

def test_contrato_subcarpeta():
    assert nombrar_contrato("484 Contrato.pdf").extra == "02_Contractual"
    assert nombrar_contrato("484 CDP.pdf").extra == "01_Precontractual"

def test_contrato_no_inventa():
    r = nombrar_contrato("documento escaneado.pdf")
    assert r.nombre == "" and r.estado == "VACIO"
    r = nombrar_contrato("484 cosa rara.pdf")
    assert r.nombre == "" and r.estado == "REVISAR"

def test_duplicados_se_conservan():
    filas = [("484 Contrato.pdf", None), ("484 Contrato.pdf", None)]
    assert [r.nombre for r in procesar_contratos(filas)] == ["484 Contrato.pdf"] * 2

# ---- Nombrar informes -----------------------------------------------------
def test_ejemplo_regla_informes():
    filas = [("473.pdf", "1"), ("474.pdf", "1"), ("481 Parte1.pdf", "1"), ("481 Parte2.pdf", "1"),
             ("CP TC 027.pdf", "1"), ("2", None), ("464.pdf", "2"), ("465.pdf", "2"),
             ("FINAL", None), ("420.pdf", "FINAL"), ("436.pdf", "FINAL"),
             ("ACTAS", None), ("420.pdf", "ACTA"), ("436.pdf", "ACTA")]
    assert [r.nombre for r in procesar_informes(filas)] == [
        "473-InformeAct-01.pdf", "474-InformeAct-01.pdf",
        "481-InformeAct-01_Parte1.pdf", "481-InformeAct-01_Parte2.pdf",
        "CP-TC-027-InformeAct-01.pdf", "",
        "464-InformeAct-02.pdf", "465-InformeAct-02.pdf", "",
        "420-InformeAct-Final.pdf", "436-InformeAct-Final.pdf", "",
        "420-ActaLiq-Final.pdf", "436-ActaLiq-Final.pdf"]

@pytest.mark.parametrize("entrada,grupo,esperado", [
    ("009 informe.pdf", "1", "009-InformeAct-01.pdf"),
    ("2.001 INFORME DE ACTIVIDADES.pdf", "3", "001-InformeAct-03.pdf"),
    ("CP-TC-015-2026 informe.pdf", "3", "CP-TC-015-InformeAct-03.pdf"),
    ("009 acta de liquidacion.pdf", "FINAL", "009-ActaLiq-Final.pdf"),
    ("009 informe FINAL.pdf", None, "009-InformeAct-Final.pdf"),
    ("009-InformeAct-01.pdf", "1", "009-InformeAct-01.pdf"),  # idempotente, forma de Diego
    ("003-InformeAct-08 Parte1.pdf", "8", "003-InformeAct-08_Parte1.pdf"),
    ("009-2026-InformeAct-01.pdf", "1", "009-InformeAct-01.pdf"),  # corrige el año sobrante
])
def test_nombrar_informe(entrada, grupo, esperado):
    assert nombrar_informe(entrada, grupo).nombre == esperado

def test_informe_sin_grupo_no_inventa():
    r = nombrar_informe("009 informe.pdf", None)
    assert r.nombre == "" and r.estado == "REVISAR"

# ---- Extraer números de egresos ------------------------------------------
@pytest.mark.parametrize("concepto,esperado", [
    ("CUENTA N°1", "1"), ("CUENTA No. 05", "5"), ("CUENTA NÚMERO 8", "8"), ("CUENTA 10", "10"),
    ("TERCERA CUENTA", "3"), ("CUENTA FINAL", "FINAL"), ("CUENTA N°8 Y FINAL", "FINAL"),
    ("CUENTA DE LIQUIDACIÓN FINAL", "FINAL"), ("CUENTA N°7, PAGO 1 DE 2", "7 ABONO 1"),
    ("CUENTA N°7, PAGO 2 DE 2", "7 ABONO 2"), ("CUENTA N°5, PRIMER ABONO", "5 ABONO 1"),
    ("CUENTA N°5, SEGUNDO ABONO", "5 ABONO 2"), ("ABONO A LA CUENTA N°6", "6 ABONO"),
    ("PAGO DE SERVICIOS CONTRACTUALES", "NA"), ("CUENTA N°10 Y FINAL", "FINAL"),
    ("CUENTA FINAL DEL CONTRATO 296-2026", "FINAL"),
    ("PAGO DE LA ÚLTIMA CUENTA, IDENTIFICADA COMO FINAL", "FINAL"), ("CUENTA N°11", "11"),
    # Formato real de GIDI
    ("CG 26-02032, CP 26-00813, CD 26-00851, PRESTACION DE SERVICIOS ... SEGÚN: CONTRATO - DOC: 419-2026**CTA N°4 DEL PERIODO 19 DE SEPT AL 18 DE OCT/26***", "4"),
    ("CG 26-02055, CP 26-00726, CD 26-00765, PRESTAR ... SEGÚN: CONTRATO - DOC: 436-2026***CUENTA N°3 DEL PERIODO 30 DE SEPT AL 29 DE OCTUB/26***", "3"),
])
def test_extraer_cuenta(concepto, esperado):
    assert extraer_cuenta(concepto) == esperado

def test_no_confunde_comprobantes():
    assert extraer_cuenta("CG 26-00876, CP 26-00338, CD 26-00371, PRESTACIÓN DE SERVICIOS") == "NA"

def test_contrato_desde_concepto():
    assert contrato_desde_concepto("SEGÚN: CONTRATO - DOC: 419-2026**CTA N°4") == "419-2026"
    assert contrato_desde_concepto("MOVISTAR PERIODO SEGÚN: FACTURA - DOC: MAR-ABR") is None

# ---- Nombrar egresos ------------------------------------------------------
ORG = r"C:\Users\ASUS\Documents\PORTERO_DOCUMENTOS\01_TRABAJO\CLINICA_GIRON\Contratos 2026\Egresos en proceso\2026\EN PROCESO\Organizar"

@pytest.mark.parametrize("contrato,cuenta,fecha,nombre,sub", [
    ("480-2026", "1", "2026-11-27", "480-2026 E01 11-27.pdf", "1"),
    ("334-2026", "6", "27/11/2026", "334-2026 E06 11-27.pdf", "6"),
    ("179-2026", "10", "2026-11-27", "179-2026 E10 11-27.pdf", "10"),
    ("269-2026", "FINAL", "2026-11-27", "269-2026 EFINAL 11-27.pdf", "FINAL"),
    ("296-2026", "7 ABONO 1", "2026-11-27", "296-2026 E07 11-27 ABONO 1.pdf", "7"),
    ("296-2026", "FINAL ABONO 1", "2026-11-27", "296-2026 EFINAL 11-27 ABONO 1.pdf", "FINAL"),
    ("CP TC 9-2026", "7 ABONO 1", "2026-11-27", "CP-TC-009-2026 E07 11-27 ABONO 1.pdf", "7"),
    ("1-2026", "1", "5 de noviembre de 2026", "001-2026 E01 11-05.pdf", "1"),
    ("1-2026", "1", "07-01-2026", "001-2026 E01 01-07.pdf", "1"),  # GIDI: dd-mm-aaaa
])
def test_nombrar_egreso(contrato, cuenta, fecha, nombre, sub):
    r = nombrar_egreso(contrato, cuenta, fecha)
    assert r.nombre == nombre
    assert r.destino == ORG + "\\" + sub

def test_egreso_na_y_sin_contrato():
    r = nombrar_egreso("296-2026", "NA", "2026-11-27")
    assert r.nombre == "296-2026 NA 11-27.pdf" and r.estado == "REVISAR" and r.destino == ""
    assert nombrar_egreso(None, "1", "2026-11-27").nombre == ""

def test_ejemplo_regla_egresos_bloques():
    filas = [("269-2026", "CUENTA FINAL", "2026-11-27"), ("334-2026", "CUENTA N°6", "2026-11-27"),
             ("466-2026", "CUENTA FINAL", "2026-11-27"), (None, "PAGO DE SERVICIOS BANCARIOS", "2026-11-27"),
             ("480-2026", "CUENTA N°1", "2026-11-27"), ("CP-TC-009-2026", "7 ABONO 1", "2026-11-27")]
    res, unicas = procesar_egresos(filas)
    assert [r.nombre for r in res] == ["269-2026 EFINAL 11-27.pdf", "334-2026 E06 11-27.pdf",
        "466-2026 EFINAL 11-27.pdf", "", "480-2026 E01 11-27.pdf", "CP-TC-009-2026 E07 11-27 ABONO 1.pdf"]
    assert unicas == ["1", "6", "7", "FINAL"]

# ---- Índice de expedientes ------------------------------------------------
def test_indice_y_ruta_definitiva():
    raiz = r"C:\Users\ASUS\Documents\Contratos 2026"
    idx = indice_expedientes(["196-2026 - NOMBRE CONTRATISTA DE PRUEBA", "324-2026 - EMPRESA DE PRUEBA SAS",
                              "CP-TC-001-2025 - OXXI DE COLOMBIA SAS", "052 - 2026 - SILVIA", "205-2026",
                              "as.xlsx"], raiz)
    assert idx["196-2026"].endswith("196-2026 - NOMBRE CONTRATISTA DE PRUEBA")
    assert idx["CP-TC-001-2026"].endswith("CP-TC-001-2025 - OXXI DE COLOMBIA SAS")
    assert "052-2026" in idx and "205-2026" in idx
    r = nombrar_egreso("196-2026", "3", "2026-11-27", indice=idx)
    assert r.extra == raiz + r"\196-2026 - NOMBRE CONTRATISTA DE PRUEBA\03_Ejecucion_y_Cuentas"
    r = nombrar_egreso("999-2026", "3", "2026-11-27", indice=idx)
    assert r.estado == "REVISAR" and r.extra == ""


def test_repetidos_pasan_a_revisar():
    from reglas_documentales import procesar_contratos
    r = procesar_contratos([("003 CDP 1.pdf", None), ("003 cdp.pdf", None), ("003 RP.pdf", None)])
    assert [x.estado for x in r] == ["REVISAR", "REVISAR", "OK"]
    assert "repetido" in r[0].motivo
