import base64
from pathlib import Path

import pytest
import yaml

from build_mockup import (
    encode_image_as_data_uri,
    load_yaml,
    find_categoria,
    filter_informes,
    CATEGORY_ORDER,
    render_sidebar,
    render_fuentes,
    render_informe_cards,
)


def test_encode_image_as_data_uri_png(tmp_path):
    img_path = tmp_path / "tiny.png"
    img_path.write_bytes(b"\x89PNG\r\n\x1a\nFAKE_PNG_BYTES")
    result = encode_image_as_data_uri(img_path)
    assert result.startswith("data:image/png;base64,")
    encoded_part = result.split(",", 1)[1]
    assert base64.b64decode(encoded_part) == b"\x89PNG\r\n\x1a\nFAKE_PNG_BYTES"


def test_encode_image_as_data_uri_jpg(tmp_path):
    img_path = tmp_path / "tiny.jpg"
    img_path.write_bytes(b"FAKE_JPG_BYTES")
    result = encode_image_as_data_uri(img_path)
    assert result.startswith("data:image/jpeg;base64,")


def test_load_yaml_reads_list(tmp_path):
    yml_path = tmp_path / "data.yml"
    yml_path.write_text("- categoria: A\n- categoria: B\n", encoding="utf-8")
    data = load_yaml(yml_path)
    assert data == [{"categoria": "A"}, {"categoria": "B"}]


def test_find_categoria_returns_matching_dict():
    categorias = [
        {"categoria": "Salud", "pregunta_guia": "q1"},
        {"categoria": "Economía y Empleo", "pregunta_guia": "q2"},
    ]
    result = find_categoria(categorias, "Economía y Empleo")
    assert result == {"categoria": "Economía y Empleo", "pregunta_guia": "q2"}


def test_find_categoria_raises_when_missing():
    with pytest.raises(ValueError, match="No existe"):
        find_categoria([{"categoria": "Salud"}], "Economía y Empleo")


def test_filter_informes_keeps_only_matching_category():
    informes = [
        {"categoria": "Salud", "titulo": "T1"},
        {"categoria": "Economía y Empleo", "titulo": "T2"},
        {"categoria": "Economía y Empleo", "titulo": "T3"},
    ]
    result = filter_informes(informes, "Economía y Empleo")
    assert result == [
        {"categoria": "Economía y Empleo", "titulo": "T2"},
        {"categoria": "Economía y Empleo", "titulo": "T3"},
    ]


def test_category_order_has_17_entries_in_expected_order():
    assert len(CATEGORY_ORDER) == 17
    assert CATEGORY_ORDER[0] == "Demografía y Población"
    assert CATEGORY_ORDER[1] == "Economía y Empleo"
    assert CATEGORY_ORDER[-1] == "Otros"


def test_render_sidebar_marks_active_category():
    html = render_sidebar("Economía y Empleo")
    assert html.count("<li") == 17
    assert '<li class="active"><a href="#">Economía y Empleo</a></li>' in html
    assert '<li><a href="#">Salud</a></li>' in html


def test_render_fuentes_produces_one_card_per_fuente():
    fuentes = [
        {
            "nombre": "GEIH",
            "organizacion": "DANE",
            "url": "https://dane.gov.co",
            "que_ofrece": "Tasas de desempleo",
            "periodicidad": "Mensual",
        },
        {
            "nombre": "PIB departamental",
            "organizacion": "DANE",
            "url": "https://dane.gov.co/pib",
            "que_ofrece": "Cuentas departamentales",
            "periodicidad": "Anual",
        },
    ]
    html = render_fuentes(fuentes)
    assert html.count('class="fuente-card"') == 2
    assert "GEIH" in html
    assert 'href="https://dane.gov.co"' in html
    assert "Mensual" in html


def test_render_informe_cards_produces_one_card_per_informe():
    informes = [
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe A",
            "descripcion": "Descripción A",
            "enlace": "https://drive.google.com/a",
        },
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe B",
            "descripcion": "Descripción B",
            "enlace": "https://drive.google.com/b",
        },
    ]
    html = render_informe_cards(informes, "#FF8442")
    assert html.count('class="post-card"') == 2
    assert "Informe A" in html
    assert 'href="https://drive.google.com/a"' in html
    assert "background-color:#FF8442" in html
