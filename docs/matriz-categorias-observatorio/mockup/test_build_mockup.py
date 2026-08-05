import base64

import pytest

from build_mockup import (
    encode_image_as_data_uri,
    load_yaml,
    find_categoria,
    filter_informes,
    CATEGORY_ORDER,
    render_sidebar,
    render_fuentes,
    render_informe_cards,
    render_paragraphs,
    render_paragraphs_with_toggle,
    render_accordion,
    build_html,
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


def test_render_paragraphs_splits_on_newlines():
    text = "Primer párrafo.\nSegundo párrafo.\n\nTercer párrafo."
    html = render_paragraphs(text)
    assert html == "<p>Primer párrafo.</p>\n<p>Segundo párrafo.</p>\n<p>Tercer párrafo.</p>"


def test_build_html_includes_all_required_pieces():
    categoria_data = {
        "categoria": "Economía y Empleo",
        "pregunta_guia": "¿Pregunta de prueba?",
        "que_se_sabe": "Texto de qué se sabe.",
        "como_se_mide": "Texto de cómo se mide.",
        "fuentes": [
            {
                "nombre": "Fuente X",
                "organizacion": "Org X",
                "url": "https://example.com/x",
                "que_ofrece": "Ofrece X",
                "periodicidad": "Anual",
            }
        ],
    }
    informes = [
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe de prueba",
            "descripcion": "Descripción de prueba",
            "enlace": "https://drive.google.com/test",
        }
    ]
    images = {"logo_concejo": "data:image/png;base64,AAAA"}

    html = build_html(categoria_data, informes, images)

    assert html.startswith("<!DOCTYPE html>")
    assert "<html" in html and "</html>" in html
    assert "Economía y Empleo" in html
    assert "¿Pregunta de prueba?" in html
    assert "Texto de qué se sabe." in html
    assert "Texto de cómo se mide." in html
    assert "Fuente X" in html
    assert "Informe de prueba" in html
    assert 'href="https://drive.google.com/test"' in html
    assert "data:image/png;base64,AAAA" in html
    assert html.count("<li") == 17


def test_render_paragraphs_with_toggle_shows_first_two_and_hides_rest():
    text = "Uno.\nDos.\nTres.\nCuatro."
    html = render_paragraphs_with_toggle(text, visible_count=2)
    assert "<p>Uno.</p>" in html
    assert "<p>Dos.</p>" in html
    assert '<div class="ver-mas-content" id="que-se-sabe-more">' in html
    assert "<p>Tres.</p>" in html
    assert "<p>Cuatro.</p>" in html
    assert 'class="ver-mas-btn"' in html
    assert 'data-target="que-se-sabe-more"' in html


def test_render_paragraphs_with_toggle_no_button_when_within_limit():
    text = "Uno.\nDos."
    html = render_paragraphs_with_toggle(text, visible_count=2)
    assert "<p>Uno.</p>" in html
    assert "<p>Dos.</p>" in html
    assert "ver-mas-btn" not in html
    assert "ver-mas-content" not in html


def test_render_accordion_produces_expected_structure():
    html = render_accordion("mi-seccion", "Mi T&iacute;tulo", "<p>Contenido de prueba.</p>")
    assert 'class="accordion-header"' in html
    assert 'data-target="mi-seccion"' in html
    assert 'aria-expanded="false"' in html
    assert 'id="mi-seccion"' in html
    assert "hidden" in html
    assert "Mi T&iacute;tulo" in html
    assert "<p>Contenido de prueba.</p>" in html


from build_mockup import build_html_interactive


def test_build_html_interactive_includes_all_required_pieces():
    categoria_data = {
        "categoria": "Economía y Empleo",
        "pregunta_guia": "¿Pregunta de prueba?",
        "que_se_sabe": "Uno.\nDos.\nTres.\nCuatro.",
        "como_se_mide": "Texto de cómo se mide.",
        "fuentes": [
            {
                "nombre": "Fuente X",
                "organizacion": "Org X",
                "url": "https://example.com/x",
                "que_ofrece": "Ofrece X",
                "periodicidad": "Anual",
            }
        ],
    }
    informes = [
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe de prueba",
            "descripcion": "Descripción de prueba",
            "enlace": "https://drive.google.com/test",
        }
    ]
    images = {"logo_concejo": "data:image/png;base64,AAAA"}

    html = build_html_interactive(categoria_data, informes, images)

    assert html.startswith("<!DOCTYPE html>")
    assert "<p>Uno.</p>" in html
    assert "<p>Dos.</p>" in html
    assert '<div class="ver-mas-content"' in html
    assert 'class="ver-mas-btn"' in html
    assert 'data-target="como-se-mide"' in html
    assert 'data-target="fuentes-datos"' in html
    assert 'data-target="informes-relacionados"' in html
    assert "toggleVerMas" in html
    assert "toggleAccordion" in html
    assert "text-align: justify" in html
    assert html.count("<li") == 17


from build_mockup import (
    CATEGORY_SLUGS,
    CATEGORY_COLORS,
    render_sidebar_linked,
    build_category_page,
)


def test_category_slugs_has_17_unique_entries_matching_category_order():
    assert set(CATEGORY_SLUGS.keys()) == set(CATEGORY_ORDER)
    assert len(set(CATEGORY_SLUGS.values())) == 17


def test_category_colors_has_17_entries_matching_category_order():
    assert set(CATEGORY_COLORS.keys()) == set(CATEGORY_ORDER)


def test_render_sidebar_linked_produces_hrefs_and_active_class():
    html = render_sidebar_linked("Salud", CATEGORY_SLUGS)
    assert html.count("<li") == 17
    assert '<li class="active"><a href="salud.html">Salud</a></li>' in html
    assert '<li><a href="economia-empleo.html">Economía y Empleo</a></li>' in html


def test_build_category_page_handles_empty_fuentes_and_informes():
    categoria_data = {
        "categoria": "Otros",
        "pregunta_guia": "¿Pregunta de prueba?",
        "que_se_sabe": "Uno.\nDos.",
        "como_se_mide": "Texto de cómo se mide.",
        "fuentes": [],
    }
    images = {"logo_concejo": "data:image/png;base64,AAAA"}

    html = build_category_page(categoria_data, [], images, CATEGORY_SLUGS)

    assert html.startswith("<!DOCTYPE html>")
    assert "No hay fuentes de datos" in html
    assert "No hay informes hist" in html
    assert html.count("<li") == 17


def test_build_category_page_renders_real_content_when_present():
    categoria_data = {
        "categoria": "Salud",
        "pregunta_guia": "¿Pregunta de prueba?",
        "que_se_sabe": "Uno.\nDos.",
        "como_se_mide": "Texto de cómo se mide.",
        "fuentes": [
            {
                "nombre": "Fuente X",
                "organizacion": "Org X",
                "url": "https://example.com/x",
                "que_ofrece": "Ofrece X",
                "periodicidad": "Anual",
            }
        ],
    }
    informes = [
        {
            "categoria": "Salud",
            "titulo": "Informe de prueba",
            "descripcion": "Descripción de prueba",
            "enlace": "https://drive.google.com/test",
        }
    ]
    images = {"logo_concejo": "data:image/png;base64,AAAA"}

    html = build_category_page(categoria_data, informes, images, CATEGORY_SLUGS)

    assert "Fuente X" in html
    assert "Informe de prueba" in html
    assert "No hay fuentes de datos" not in html
    assert "No hay informes hist" not in html
