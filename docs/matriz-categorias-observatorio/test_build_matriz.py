from build_matriz import (
    CATEGORY_ORDER,
    format_fuentes_cell,
    build_categorias_rows,
    build_informes_rows,
)


def test_format_fuentes_cell_joins_bullets():
    fuentes = [
        {
            "nombre": "DANE",
            "organizacion": "DANE",
            "url": "https://dane.gov.co",
            "que_ofrece": "Censo",
            "periodicidad": "Cada 10 años",
        },
        {
            "nombre": "SISBEN",
            "organizacion": "Alcaldía de Medellín",
            "url": "https://sisben.gov.co",
            "que_ofrece": "Focalización",
            "periodicidad": "Continua",
        },
    ]
    result = format_fuentes_cell(fuentes)
    assert result == (
        "• DANE | DANE | https://dane.gov.co | Censo (Cada 10 años)\n"
        "• SISBEN | Alcaldía de Medellín | https://sisben.gov.co | Focalización (Continua)"
    )


def test_format_fuentes_cell_empty_list():
    assert format_fuentes_cell([]) == ""


def test_build_categorias_rows_orders_by_category_order():
    categorias = [
        {"categoria": name, "pregunta_guia": "q", "que_se_sabe": "s", "como_se_mide": "m", "fuentes": []}
        for name in reversed(CATEGORY_ORDER)
    ]
    rows = build_categorias_rows(categorias)
    assert len(rows) == 17
    assert [row[0] for row in rows] == CATEGORY_ORDER


def test_build_informes_rows_orders_by_category_order():
    informes = [
        {"categoria": "Otros", "titulo": "T2", "descripcion": "D2", "enlace": "https://drive/2"},
        {"categoria": "Educación", "titulo": "T1", "descripcion": "D1", "enlace": "https://drive/1"},
    ]
    rows = build_informes_rows(informes)
    assert rows[0] == ["Educación", "T1", "D1", "https://drive/1"]
    assert rows[1] == ["Otros", "T2", "D2", "https://drive/2"]


def test_build_categorias_rows_strips_trailing_whitespace():
    categorias = [
        {"categoria": name, "pregunta_guia": "q ", "que_se_sabe": "s\n", "como_se_mide": "m\n\n", "fuentes": []}
        for name in CATEGORY_ORDER
    ]
    rows = build_categorias_rows(categorias)
    row = rows[0]
    assert row[1] == "q"
    assert row[2] == "s"
    assert row[3] == "m"


from openpyxl import load_workbook
from build_matriz import write_workbook


def test_write_workbook_sets_freeze_panes_and_autofilter(tmp_path):
    categorias_rows = [["Demografía y Población", "q", "s", "m", "f"]]
    informes_rows = [["Educación", "T1", "D1", "https://drive/1"]]
    out_path = tmp_path / "out.xlsx"
    write_workbook(categorias_rows, informes_rows, out_path)
    wb = load_workbook(out_path)
    for sheet_name in ("Categorías", "Informes relacionados"):
        ws = wb[sheet_name]
        assert ws.freeze_panes == "A2"
        assert ws.auto_filter.ref is not None


def test_write_workbook_creates_expected_sheets(tmp_path):
    categorias_rows = [["Demografía y Población", "q", "s", "m", "f"]]
    informes_rows = [["Educación", "T1", "D1", "https://drive/1"]]
    out_path = tmp_path / "out.xlsx"

    write_workbook(categorias_rows, informes_rows, out_path)

    wb = load_workbook(out_path)
    assert wb.sheetnames == ["Categorías", "Informes relacionados"]

    ws1 = wb["Categorías"]
    assert [c.value for c in ws1[1]] == [
        "Categoría", "Pregunta guía", "Qué se sabe", "Cómo se mide", "Fuentes de datos",
    ]
    assert [c.value for c in ws1[2]] == ["Demografía y Población", "q", "s", "m", "f"]

    ws2 = wb["Informes relacionados"]
    assert [c.value for c in ws2[1]] == ["Categoría", "Título", "Descripción", "Enlace"]
    assert [c.value for c in ws2[2]] == ["Educación", "T1", "D1", "https://drive/1"]
