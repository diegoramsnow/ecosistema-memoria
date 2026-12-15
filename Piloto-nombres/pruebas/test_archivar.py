"""Pruebas de la etapa P5 (Ev/28): listas PEGADOR, archivar y comprimir."""
from reglas_documentales.archivar import (
    META, decidir, indice_varios, leer_numeros, lista_pegador, nombre_parte, partes_necesarias,
    plan_archivar_contratos, plan_archivar_informes, texto_para_portapapeles, PATRON_CP, PATRON_DIRECTO,
)
from reglas_documentales import nombrar_informe

R26 = r"C:\Users\ASUS\Documents\Contratos 2026"
CARPETAS = ["001-2026 - PRUEBA UNO", "430-2026 - PRUEBA DOS", "CP-TC-012-2026 - PRUEBA TRES",
            "CP TC 017-2026 - PRUEBA CUATRO", "092-2016 - PRUEBA CINCO"]
IDX = indice_varios([(R26, 2026, CARPETAS)])


def test_leer_numeros_columna_excel():
    n = leer_numeros("001-2026\r\nCP-TC-012-2026\n\n1\nabc\n430-2026\t\tx\n")
    assert n.validos == ["001", "CP-TC-012", "430"]
    assert n.repetidos == ["1"] and n.no_reconocidos == ["abc"]


def test_listas_pegador():
    assert lista_pegador(["001", "CP-TC-012"], ["contrato"]) == ["001 Contrato", "CP-TC-012 Contrato"]
    assert lista_pegador(["001"], ["designacion"]) == ["001 Designación de supervisor"]
    div = lista_pegador(["001", "002", "CP-TC-012"], PATRON_DIRECTO, claves_cp=PATRON_CP)
    assert div[:4] == ["001 CDP", "001 Estudios previos", "002 CDP", "002 Estudios previos"]
    assert div[4:] == ["CP-TC-012 CDP", "CP-TC-012 Estudios previos", "CP-TC-012 Invitacion",
                       "CP-TC-012 Oferta", "CP-TC-012 Evaluacion", "CP-TC-012 Seleccion"]
    assert texto_para_portapapeles(["a", "b"]) == "a\r\nb\r\n"


def test_archivar_contratos():
    t = r"C:\Users\ASUS\Downloads\trabajo"
    archivos = [t + r"\001 Contrato.pdf", t + r"\001 Designacion de supervisor.pdf", t + r"\001 CDP.pdf",
                t + r"\001 Etapa precontractual.pdf", t + r"\CP-TC-017 Oferta.pdf", t + r"\092 RP.pdf",
                t + r"\555 Contrato.pdf", t + r"\notas.txt", t + r"\001 cosa rara.pdf"]
    plan = plan_archivar_contratos(archivos, IDX, 2026)
    est = [(m.nombre, m.estado) for m in plan.movimientos]
    assert est[0] == ("001 Contrato.pdf", "OK")
    assert plan.movimientos[0].destino == R26 + r"\001-2026 - PRUEBA UNO\02_Contractual"
    assert est[1] == ("001 Designación de supervisor.pdf", "OK")
    assert plan.movimientos[2].destino.endswith(r"\01_Precontractual")
    assert est[3][1] == "OMITIR" and est[7][1] == "OMITIR"
    assert plan.movimientos[4].destino == R26 + r"\CP TC 017-2026 - PRUEBA CUATRO\01_Precontractual"
    assert est[5][1] == "REVISAR" and "092-2016" in plan.movimientos[5].motivo
    assert est[6][1] == "REVISAR" and est[8][1] == "REVISAR"
    assert any(a.startswith("001-2026: falta") and "Estudios previos" in a and "RP" in a for a in plan.avisos)


def test_archivar_no_sobrescribe():
    destino = R26 + r"\001-2026 - PRUEBA UNO\02_Contractual"
    plan = plan_archivar_contratos([r"C:\t\001 Contrato.pdf", r"C:\t\x\001 contrato.pdf"], IDX, 2026)
    assert [m.estado for m in plan.movimientos] == ["REVISAR", "REVISAR"]
    plan = plan_archivar_contratos([r"C:\t\001 Contrato.pdf"], IDX, 2026,
                                   existentes=lambda c: {"001 Contrato.pdf"} if c == destino else set())
    assert plan.movimientos[0].estado == "REVISAR"


def test_informes_variantes_de_contratistas():
    # Diego 2026-12-14: «Inf Act» mal escrito, «Informe de actividades» completo, «2.001», ceros dobles.
    casos = [("2.001 INFORME DE ACTIVIDADES.pdf", "5", "001-InformeAct-05.pdf"),
             ("0001 inf act.pdf", "5", "001-InformeAct-05.pdf"),
             ("430 Informe de actividades mes noviembre.pdf", "5", "430-InformeAct-05.pdf"),
             ("CP TC 12 informe.pdf", "3", "CP-TC-012-InformeAct-03.pdf"),
             ("430 informe parte 2.pdf", "5", "430-InformeAct-05_Parte2.pdf"),
             ("430 acta liquidacion.pdf", "FINAL", "430-ActaLiq-Final.pdf")]
    for entrada, grupo, esperado in casos:
        assert nombrar_informe(entrada, grupo).nombre == esperado, entrada


def test_archivar_informes():
    plan = plan_archivar_informes([(r"C:\IU\5\430 informe.pdf", "5"), (r"C:\IU\5\430-InformeAct-04.pdf", "5"),
                                   (r"C:\IU\3\CP TC 12 informe.pdf", "3"), (r"C:\IU\5\999 informe.pdf", "5")],
                                  IDX, 2026)
    m = plan.movimientos
    assert (m[0].nombre, m[0].estado) == ("430-InformeAct-05.pdf", "OK")
    assert m[0].destino == R26 + r"\430-2026 - PRUEBA DOS\03_Ejecucion_y_Cuentas"
    assert m[1].estado == "REVISAR" and "informe 04" in m[1].motivo
    assert m[2].estado == "OK" and m[2].destino.startswith(R26 + r"\CP-TC-012-2026")
    assert m[3].estado == "REVISAR" and "999-2026" in m[3].motivo


def test_comprimir_decisiones():
    assert decidir(1_000_000, []) == ("CONSERVAR", None)
    assert decidir(9_000_000, [3_000_000, 2_000_000]) == ("USAR", 0)
    assert decidir(9_000_000, [6_000_000, 4_500_000]) == ("DIVIDIR", 1)
    assert decidir(9_000_000, [9_500_000, 9_100_000]) == ("DIVIDIR", None)
    assert partes_necesarias(META * 2 + 1, 10) == 3 and partes_necesarias(META + 1, 1) == 1
    assert nombre_parte("430-InformeAct-05.pdf", 2) == "430-InformeAct-05_Parte2.pdf"
    assert nombre_parte("430-InformeAct-05_Parte1.pdf", 1) == "430-InformeAct-05_Parte1.pdf"


def test_contrato_dividido_conserva_parte():
    from reglas_documentales import nombrar_contrato
    assert nombrar_contrato("001 Contrato_Parte2.pdf").nombre == "001 Contrato_Parte2.pdf"
    assert nombrar_contrato("001 contrato parte 1.pdf").nombre == "001 Contrato_Parte1.pdf"
    plan = plan_archivar_contratos([r"C:\t\001 Contrato_Parte1.pdf", r"C:\t\001 Contrato_Parte2.pdf"], IDX, 2026)
    assert [m.estado for m in plan.movimientos] == ["OK", "OK"]


def test_finales_dentro_de_final_cuenta():
    # Tanda real 2026-12-15: Diego guarda los finales en informes\final\7\ (control de cuántos van hasta el final).
    from reglas_documentales import grupo_informe_desde_ruta
    raiz = r"C:\IU\informes"
    assert grupo_informe_desde_ruta(raiz + r"\final\7\392-InformeAct-final.pdf", raiz) == "FINAL"
    assert grupo_informe_desde_ruta(raiz + r"\FINAL\392-InformeAct-final.pdf", raiz) == "FINAL"
    assert grupo_informe_desde_ruta(raiz + r"\7\389-InformeAct-07.pdf", raiz) == "7"
    assert grupo_informe_desde_ruta(raiz + r"\10\163-InformeAct-010.pdf") == "10"
    assert grupo_informe_desde_ruta(r"C:\final\otra\IU\7\x.pdf", r"C:\final\otra\IU") == "7"  # la raíz no cuenta
    g = grupo_informe_desde_ruta(raiz + r"\final\7\392-InformeAct-final.pdf", raiz)
    assert nombrar_informe("392-InformeAct-final.pdf", g).nombre == "392-InformeAct-Final.pdf"
    assert nombrar_informe("392-Liquidacion-final.pdf", g).nombre == "392-ActaLiq-Final.pdf"
    assert nombrar_informe("392-InformeAct-Final.pdf", g).nombre == "392-InformeAct-Final.pdf"  # al archivar no cambia
    plan = plan_archivar_informes([(raiz + r"\final\7\392-InformeAct-Final.pdf", g)],
                                  indice_varios([(R26, 2026, ["392-2026 - PRUEBA"])]), 2026)
    assert (plan.movimientos[0].nombre, plan.movimientos[0].estado) == ("392-InformeAct-Final.pdf", "OK")
