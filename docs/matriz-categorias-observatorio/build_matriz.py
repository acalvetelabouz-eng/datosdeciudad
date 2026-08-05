CATEGORY_ORDER = [
    "Demografía y Población",
    "Economía y Empleo",
    "Presupuesto y Hacienda Pública",
    "Cultura Ciudadana",
    "Educación",
    "Infancia y Adolescencia",
    "Juventud",
    "Medio Ambiente y Sostenibilidad",
    "Movilidad y Transporte",
    "Mujer y Género",
    "Planeación y Ordenamiento Territorial",
    "Salud",
    "Seguridad y Convivencia Ciudadana",
    "Servicios Públicos",
    "Entes Descentralizados",
    "Vivienda y Hábitat",
    "Otros",
]

CATEGORIAS_HEADERS = ["Categoría", "Pregunta guía", "Qué se sabe", "Cómo se mide", "Fuentes de datos"]
INFORMES_HEADERS = ["Categoría", "Título", "Descripción", "Enlace"]


def format_fuentes_cell(fuentes):
    lines = [
        "• {nombre} | {organizacion} | {url} | {que_ofrece} ({periodicidad})".format(**f)
        for f in fuentes
    ]
    return "\n".join(lines)


def build_categorias_rows(categorias):
    by_name = {c["categoria"]: c for c in categorias}
    rows = []
    for name in CATEGORY_ORDER:
        c = by_name[name]
        rows.append([
            c["categoria"],
            c["pregunta_guia"].strip(),
            c["que_se_sabe"].strip(),
            c["como_se_mide"].strip(),
            format_fuentes_cell(c.get("fuentes", [])),
        ])
    return rows


def build_informes_rows(informes):
    order_index = {name: i for i, name in enumerate(CATEGORY_ORDER)}
    ordered = sorted(informes, key=lambda x: order_index[x["categoria"]])
    return [[i["categoria"], i["titulo"], i["descripcion"], i["enlace"]] for i in ordered]


from pathlib import Path
import yaml
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment


def write_workbook(categorias_rows, informes_rows, out_path):
    wb = Workbook()
    ws1 = wb.active
    ws1.title = "Categorías"
    ws1.append(CATEGORIAS_HEADERS)
    for row in categorias_rows:
        ws1.append(row)

    ws2 = wb.create_sheet("Informes relacionados")
    ws2.append(INFORMES_HEADERS)
    for row in informes_rows:
        ws2.append(row)

    widths = {"Categorías": [28, 40, 60, 50, 70], "Informes relacionados": [28, 50, 60, 50]}
    for ws in (ws1, ws2):
        for cell in ws[1]:
            cell.font = Font(bold=True)
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        for col_letter, width in zip("ABCDEFG", widths[ws.title]):
            ws.column_dimensions[col_letter].width = width

    for ws in (ws1, ws2):
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions

    wb.save(out_path)


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    base = Path(__file__).parent
    reused = load_yaml(base / "reused_categorias.yml")
    research_dir = base / "research"
    researched = [load_yaml(p) for p in sorted(research_dir.glob("*.yml"))]
    categorias = reused + researched
    informes = load_yaml(base / "informes_relacionados.yml")

    categorias_rows = build_categorias_rows(categorias)
    informes_rows = build_informes_rows(informes)
    write_workbook(categorias_rows, informes_rows, base / "matriz-categorias-observatorio.xlsx")
    print(f"Categorías: {len(categorias_rows)} filas. Informes: {len(informes_rows)} filas.")


if __name__ == "__main__":
    main()
