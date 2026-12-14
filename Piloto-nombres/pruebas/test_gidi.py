"""Pruebas del encargo E03: quitar egresos ya procesados y contrato por CDP/RP."""
import pytest

from reglas_documentales import (
    FilaGidi, IndiceCdpRp, egresos_desde_gidi, filtrar_nuevos, nombre_lote,
    resolver_contrato, ultimo_procesado,
)

C = 'CG 26-02032, CP 26-00813, CD 26-00851, PRESTACION ... SEGÚN: CONTRATO - DOC: {doc}***CUENTA N°4 DEL PERIODO'


def indice():
    i = IndiceCdpRp()
    i.agregar(i.rp, "26-00813", "419-2026", 2026)
    i.agregar(i.cdp, "26-00851", "419-2026", 2026)
    i.agregar(i.cdp_extra, "26-00900", "077", 2026)
    i.agregar(i.cdp, "26-00020", "003-2026", 2026)
    i.agregar(i.cdp, "26-00020", "CP-TC-003-2026", 2026)
    return i


def test_ultimo_procesado_por_nombre_de_lote():
    nombres = ["26-02385 a 26-02411.htm", "26-02411 a 26-02432.htm", "26-02385 a 26-02411_archivos", "BUS_02.xlsx"]
    assert ultimo_procesado(nombres) == "26-02432"
    assert ultimo_procesado(["nada.xlsx"]) is None


def test_filtrar_nuevos_y_nombre_de_lote():
    filas = [FilaGidi(f"26-0{n}", "01-12-2026", "x") for n in (2431, 2432, 2433, 2440)]
    nuevos = filtrar_nuevos(filas, "26-02432")
    assert [f.comprobante for f in nuevos] == ["26-02433", "26-02440"]
    assert nombre_lote(nuevos) == "26-02433 a 26-02440"
    assert len(filtrar_nuevos(filas, None)) == 4


def test_contrato_por_rp_y_cdp():
    f = FilaGidi("26-1", "01-12-2026", C.format(doc="419-2026"))
    assert resolver_contrato(f, indice()) == ("419-2026", "RP del Prototipo", "")


def test_doc_de_gidi_distinto_avisa():
    f = FilaGidi("26-1", "01-12-2026", C.format(doc="491-2026"))
    c, fuente, aviso = resolver_contrato(f, indice())
    assert c == "419-2026" and "491-2026" in aviso


def test_relacionador_para_adiciones_y_doc_al_final():
    f = FilaGidi("26-1", "01-12-2026", "CG 1, CP 26-99999, CD 26-00900, ADICION")
    assert resolver_contrato(f, indice())[:2] == ("077-2026", "CDP de SIA Observa o Relacionador")
    g = FilaGidi("26-1", "01-12-2026", "CP 26-99999, CD 26-99999 SEGÚN: CONTRATO - DOC: 12-2026")
    assert resolver_contrato(g, indice())[:2] == ("012-2026", "DOC del concepto")
    h = FilaGidi("26-1", "01-12-2026", "ENERGIA ELECTRICA SEGÚN: FACTURA - DOC: MAR-ABR")
    assert resolver_contrato(h, indice())[0] is None


def test_cdp_ambiguo_lo_desempata_el_doc():
    f = FilaGidi("26-1", "01-12-2026", "CD 26-00020, X SEGÚN: CONTRATO - DOC: CP-TC-003-2026")
    assert resolver_contrato(f, indice())[0] == "CP-TC-003-2026"


def test_columna_a_manda():
    f = FilaGidi("26-1", "01-12-2026", C.format(doc="419-2026"), contrato_a="420-2026")
    c, fuente, aviso = resolver_contrato(f, indice())
    assert (c, fuente) == ("420-2026", "columna A") and "419-2026" in aviso


def test_egresos_desde_gidi_marca_avisos():
    filas = [
        FilaGidi("26-1", "27-11-2026", C.format(doc="419-2026")),
        FilaGidi("26-2", "29-11-2026", C.format(doc="491-2026")),
        FilaGidi("26-3", "28-11-2026", C.format(doc="419-2026"), anulado=True),
        FilaGidi("26-4", "28-11-2026", "ENERGIA SEGÚN: FACTURA - DOC: MAR"),
    ]
    res, cuentas = egresos_desde_gidi(filas, indice())
    assert res[0].nombre == "419-2026 E04 11-27.pdf" and res[0].estado == "OK"
    assert res[1].estado == "REVISAR" and "491-2026" in res[1].motivo
    assert res[2].estado == "REVISAR" and "ANULADO" in res[2].motivo
    assert res[3].nombre == ""
    assert cuentas == ["4"]


def test_leer_gidi_y_prototipo(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    from reglas_documentales import leer_gidi, leer_prototipo
    wb = openpyxl.Workbook(); ws = wb.active
    for _ in range(6):
        ws.append(["CLINICA"])
    ws.append(["Anulado", "Clase", "Formato", "Clase", "Documento", "Fecha", "Valor", "Débito", "Crédito", "Concepto"])
    ws.append(["N", "CE", "01", "CE", "26-02433", "01-12-2026", 1, 0, 1, C.format(doc="419-2026")])
    ws.append(["S", "CE", "01", "CE", "26-02434", "01-12-2026", 1, 0, 1, "OTRO"])
    g = tmp_path / "gidi.xlsx"; wb.save(g)
    filas = leer_gidi(g)
    assert [f.comprobante for f in filas] == ["26-02433", "26-02434"]
    assert filas[1].anulado and not filas[0].anulado and filas[0].contrato_a == ""
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Contratos"
    ws.append([1, 2, 3]); ws.append(["UID", "ID CONTRATO", "# CDP", "# RP", "# CDP VF"])
    ws.append(["x", "419-2026", "26-00851", "26-00813", "27-00001"])
    p = tmp_path / "proto.xlsx"; wb.save(p)
    i = leer_prototipo(p)
    assert i.rp["26-00813"] == {"419-2026"} and i.cdp["27-00001"] == {"419-2026"}


def test_leer_sia(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    from reglas_documentales import leer_sia
    wb = openpyxl.Workbook(); ws = wb.active
    ws.append(["Informe_Contratos_Extendido"])
    ws.append(["NIT", "ENTIDAD", "VIGENCIA", "CÓDIGO\nCONTRATO", "OBJETO", "CDPS", "RPS"])
    ws.append(["1", "E", "2026", "CP TC 023-2026", "x", "26-00706 26-00811", "26-00720"])
    p = tmp_path / "sia.xlsx"; wb.save(p)
    i = leer_sia(p)
    assert i.cdp_extra["26-00811"] == {"CP-TC-023-2026"} and i.rp_extra["26-00720"] == {"CP-TC-023-2026"}
    f = FilaGidi("26-1", "01-12-2026", "CG 1, CP 26-00720, CD 26-99999, ADICION")
    assert resolver_contrato(f, i)[:2] == ("CP-TC-023-2026", "RP de SIA Observa")


def test_informe_sia_mas_reciente(tmp_path):
    import os
    from reglas_documentales import informe_sia_mas_reciente
    assert informe_sia_mas_reciente(tmp_path / "no_existe") is None
    viejo = tmp_path / "Informe_Contratos_Extendido.xlsx"; viejo.write_bytes(b"x")
    nuevo = tmp_path / "Informe_Contratos_Extendido (1).xlsx"; nuevo.write_bytes(b"x")
    (tmp_path / "~$Informe_Contratos_Extendido.xlsx").write_bytes(b"x")
    (tmp_path / "otro.xlsx").write_bytes(b"x")
    os.utime(viejo, (1, 1)); os.utime(nuevo, (2, 2))
    assert informe_sia_mas_reciente(tmp_path) == nuevo


def test_registro_propio(tmp_path):
    from reglas_documentales import guardar_registro, leer_registro, punto_de_partida
    reg = tmp_path / "registro_egresos_trabajados.json"
    lotes = tmp_path / "uLTIMO"; lotes.mkdir(); (lotes / "26-02411 a 26-02432.htm").write_text("x")
    assert leer_registro(reg) == {}
    assert punto_de_partida({}, lotes) == ("26-02432", "nombre del último BUS (primera vez)")
    filas = [FilaGidi("26-02433", "04-12-2026", "x"), FilaGidi("26-02456", "04-12-2026", "x")]
    assert guardar_registro(reg, filas, "2026-12-08")["ultimo"] == "26-02456"
    assert punto_de_partida(leer_registro(reg), lotes) == ("26-02456", "anotación de NOMBRES")
    guardar_registro(reg, [FilaGidi("26-00010", "x", "x")], "2026-12-09")  # nunca retrocede
    assert leer_registro(reg)["ultimo"] == "26-02456"
    reg.write_text("dañado", encoding="utf-8")
    assert leer_registro(reg) == {}


def test_verificar_frontera():
    from reglas_documentales import verificar_frontera
    filas = [FilaGidi("26-00100", "01-12-2026", C.format(doc="419-2026")),
             FilaGidi("26-00200", "02-12-2026", C.format(doc="419-2026")),
             FilaGidi("26-00300", "03-12-2026", C.format(doc="419-2026"))]
    res, _ = egresos_desde_gidi(filas, indice())
    v = verificar_frontera(filas, res, "26-00200", {"419-2026 E04 12-01.pdf", "419-2026 E04 12-03.pdf"})
    assert v["olvidados"] == ["26-00200 · 419-2026 E04 12-02.pdf"]
    assert v["ya_hechos"] == ["26-00300 · 419-2026 E04 12-03.pdf"]


def test_verificar_frontera_ignora_lo_viejo():
    from reglas_documentales import verificar_frontera
    filas = [FilaGidi("26-00001", "01-02-2026", C.format(doc="419-2026"))]
    res, _ = egresos_desde_gidi(filas, indice())
    assert verificar_frontera(filas, res, "26-00500", set())["olvidados"] == []


def test_aviso_visible(tmp_path):
    from reglas_documentales import escribir_aviso_visible, siguiente_comprobante
    assert siguiente_comprobante("26-02456") == "26-02457" and siguiente_comprobante(None) == ""
    (tmp_path / "SIGUIENTE EGRESO A BUSCAR 26-02433.txt").write_text("viejo")
    a = escribir_aviso_visible(tmp_path, {"ultimo": "26-02456", "lote": "26-02433 a 26-02456", "fecha": "2026-12-08"})
    assert a.name == "SIGUIENTE EGRESO A BUSCAR 26-02457.txt"
    assert [x.name for x in tmp_path.iterdir()] == [a.name]
    assert escribir_aviso_visible(tmp_path, {}) is None


def test_plan_descarga_por_persona_de_20_en_20():
    from reglas_documentales import plan_descarga
    filas = [FilaGidi(f"26-0{2433 + i}", "x", "x", creado_por="CLAUDIAM" if i % 3 else "ANGIE") for i in range(50)]
    plan = plan_descarga(filas)
    assert [(t.responsable, t.cantidad) for t in plan] == [("ANGIE", 17), ("CLAUDIAM", 20), ("CLAUDIAM", 13)]
    assert plan[0].desde == "26-02433" and plan[0].hasta == "26-02481"
    assert plan[1].nombre_archivo == "2.pdf"  # D-13: descargas numeradas 1, 2, 3 (E06)


def test_descarga_y_paginas():
    from reglas_documentales import comprobante_de_pdf, nombres_por_pagina, plan_descarga, tramo_de_archivo
    filas = [FilaGidi(f"26-0{2433 + i}", "x", "x", creado_por="CLAUDIAM") for i in range(3)]
    plan = plan_descarga(filas)
    t = tramo_de_archivo("01 CLAUDIAM 26-02433 a 26-02435.pdf", plan)
    assert t is plan[0] and tramo_de_archivo("descarga.pdf", plan) is None
    assert nombres_por_pagina(t, 3) == (["26-02433.pdf", "26-02434.pdf", "26-02435.pdf"], "")
    nombres, aviso = nombres_por_pagina(t, 4)
    assert nombres == [] and "4 páginas" in aviso
    assert comprobante_de_pdf("26-02434.pdf") == "26-02434" and comprobante_de_pdf("001.pdf") is None
