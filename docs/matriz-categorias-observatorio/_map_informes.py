# matriz-categorias/_map_informes.py  (throwaway script, not part of build_matriz.py)
import yaml

MAPPING = {
    "Economía y Empleo": ["Empleo y Emprendimiento"],
    "Presupuesto y Hacienda Pública": [
        "Presupuesto Municipal", "Presupuesto Participativo", "Presupuesto Participativo 2",
    ],
    "Cultura Ciudadana": ["Cultura ciudadana"],
    "Educación": ["Educación"],
    "Infancia y Adolescencia": ["Infancia y Adolsecencia"],
    "Juventud": ["Juventud"],
    "Medio Ambiente y Sostenibilidad": ["Medio ambiente y sostenibilidad"],
    "Movilidad y Transporte": ["Movilidad"],
    "Mujer y Género": ["Mujer y Género"],
    "Planeación y Ordenamiento Territorial": [
        "POT", "Planeación y Renovación Urbana", "Planes de Desarrollo Municipal",
    ],
    "Seguridad y Convivencia Ciudadana": ["Seguridad y Convivencia Ciudadana"],
    "Entes Descentralizados": ["Entes descentralizados"],
    "Vivienda y Hábitat": ["Vivienda y Hábitat"],
    "Otros": ["Otros"],
    # Demografía y Población, Salud, Servicios Públicos: no archive category maps here.
}

with open("C:/Users/user/Desktop/Página Web Fuentes de Ciudad/_data/produccion_academica.yml", encoding="utf-8") as f:
    docs = yaml.safe_load(f)

archive_to_new = {}
for new_cat, archive_cats in MAPPING.items():
    for archive_cat in archive_cats:
        archive_to_new[archive_cat] = new_cat

result = []
for doc in docs:
    doc_archive_cats = set(doc.get("categorias") or [])
    if doc.get("categoria_principal"):
        doc_archive_cats.add(doc["categoria_principal"])
    matched_new_cats = {archive_to_new[c] for c in doc_archive_cats if c in archive_to_new}
    for new_cat in matched_new_cats:
        result.append({
            "categoria": new_cat,
            "titulo": doc["titulo"],
            "descripcion": doc.get("descripcion") or "",
            "enlace": doc["drive_url"],
        })

with open("informes_relacionados.yml", "w", encoding="utf-8") as f:
    yaml.safe_dump(result, f, allow_unicode=True, sort_keys=False)

print(f"{len(result)} filas escritas")
counts = {}
for r in result:
    counts[r["categoria"]] = counts.get(r["categoria"], 0) + 1
for cat, n in sorted(counts.items()):
    print(f"  {cat}: {n}")
