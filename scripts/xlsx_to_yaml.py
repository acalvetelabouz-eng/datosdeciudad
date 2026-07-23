#!/usr/bin/env python3
"""Convierte 'Repositorio Documentos Observatorio.xlsx' (hoja 'Repositorio')
en _data/produccion_academica.yml, preservando las categorías originales del archivo.
"""
import openpyxl
import yaml

SRC = "Observatorio Polítcas Públicas CLAUDE/Repositorio Documentos Observatorio.xlsx"
DST = "_data/produccion_academica.yml"


def main():
    wb = openpyxl.load_workbook(SRC, data_only=True)
    ws = wb["Repositorio"]

    docs = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        (doc_id, titulo, descripcion, categorias_raw, categoria_principal,
         tipo, anio, duplicado, requiere_ocr, estado, tamano_mb,
         nombre_archivo, ubicaciones, nota, drive_url) = row

        if doc_id is None:
            continue

        categorias = [c.strip() for c in (categorias_raw or "").split(",") if c.strip()]

        docs.append({
            "id": int(doc_id),
            "titulo": titulo,
            "descripcion": descripcion or "",
            "categorias": categorias,
            "categoria_principal": categoria_principal,
            "tipo": tipo,
            "anio": int(anio) if anio else None,
            "estado": estado,
            "nombre_archivo": nombre_archivo,
            "nota": nota or "",
            "drive_url": drive_url or "",
        })

    with open(DST, "w", encoding="utf-8") as f:
        yaml.dump(docs, f, allow_unicode=True, sort_keys=False, width=1000)

    print(f"Escritos {len(docs)} documentos en {DST}")


if __name__ == "__main__":
    main()
