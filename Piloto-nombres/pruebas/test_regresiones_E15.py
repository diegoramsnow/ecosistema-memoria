"""Regresiones locales adicionales a las pruebas del núcleo entregado."""
import pytest

from reglas_documentales import (
    indice_expedientes, nombrar_contrato, nombrar_informe, plan_archivar_contratos,
    plan_archivar_informes, procesar_egresos,
)
from reglas_documentales.nombres_egreso import contrato_y_cuenta_egreso


@pytest.mark.parametrize(("cuenta", "codigo", "sufijo"), [
    ("4 parte 2", "E04", "PARTE 2"),
    ("FINAL ABONO 1 PARTE 13", "EFINAL", "ABONO 1 PARTE 13"),
])
def test_egresos_reconoce_sufijo_parte(cuenta, codigo, sufijo):
    resultados, cuentas = procesar_egresos([("414-2026", cuenta, "2026-12-09")])
    resultado, = resultados
    assert resultado.estado == "OK"
    assert resultado.nombre == f"414-2026 {codigo} 12-09 {sufijo}.pdf"
    assert contrato_y_cuenta_egreso(resultado.nombre) == ("414-2026", codigo)
    assert cuentas == [cuenta.split()[0]]


@pytest.mark.parametrize("tipo", ["CDP", "RP", "Contrato"])
def test_dividir_y_archivar_conserva_documento_y_numero_de_parte(tipo):
    nombre = f"001 {tipo}_Parte10.pdf"
    assert nombrar_contrato(nombre).nombre == nombre
    assert nombrar_informe("001 informe_Parte10.pdf", "5").nombre == "001-InformeAct-05_Parte10.pdf"


def test_cp_con_carpeta_de_otra_vigencia_no_se_reasigna_en_2027():
    assert "CP-TC-001-2027" not in indice_expedientes(["CP-TC-001-2026"], "x", 2027)


def test_no_archiva_documentos_que_dicen_otro_anio():
    indice = {"001-2026": r"C:\prueba\001-2026"}
    a = plan_archivar_contratos(["001-2027 Contrato.pdf"], indice, 2026)
    b = plan_archivar_informes([("001-2027 informe.pdf", "3")], indice, 2026)
    for plan in (a, b):
        assert not plan.listos and "2027" in plan.movimientos[0].motivo


@pytest.mark.parametrize("tipo", ["informe de actividades", "Inf Act"])
def test_numero_explicito_distinto_del_grupo(tipo):
    plan = plan_archivar_informes([(f"001 {tipo} 04.pdf", "5")], {"001-2026": "x"}, 2026)
    assert not plan.listos and "04" in plan.movimientos[0].motivo
