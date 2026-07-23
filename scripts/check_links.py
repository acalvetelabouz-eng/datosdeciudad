#!/usr/bin/env python3
"""Verifica que las URLs de un archivo _data/*.yml respondan con un status HTTP exitoso.

Uso:
    python scripts/check_links.py _data/fuentes.yml url
    python scripts/check_links.py _data/produccion_academica.yml drive_url
"""
import sys
import yaml
import requests


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}


def check_urls(path, url_field, timeout=10):
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f) or []

    broken = []
    for entry in data:
        url = entry.get(url_field)
        if not url:
            continue
        label = entry.get("id", entry.get("nombre", "?"))
        try:
            resp = requests.head(url, allow_redirects=True, timeout=timeout, headers=HEADERS)
            if resp.status_code >= 400:
                resp = requests.get(url, allow_redirects=True, timeout=timeout, headers=HEADERS)
            if resp.status_code >= 400:
                broken.append((label, url, resp.status_code))
        except requests.RequestException as exc:
            broken.append((label, url, str(exc)))
    return data, broken


def main():
    if len(sys.argv) < 3:
        print("Uso: python scripts/check_links.py <archivo.yml> <campo_url>")
        sys.exit(2)

    path, url_field = sys.argv[1], sys.argv[2]
    data, broken = check_urls(path, url_field)

    checked = sum(1 for e in data if e.get(url_field))
    print(f"Revisados {checked} enlaces en {path} (campo '{url_field}').")

    if broken:
        print(f"{len(broken)} enlace(s) con problemas:")
        for label, url, status in broken:
            print(f"  - [{label}] {url} -> {status}")
        sys.exit(1)

    print("Todos los enlaces respondieron correctamente.")


if __name__ == "__main__":
    main()
