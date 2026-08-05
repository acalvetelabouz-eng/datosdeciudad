# matriz-categorias/check_matrix_links.py
import re
import sys
import urllib.request
from openpyxl import load_workbook

URL_RE = re.compile(r"https?://\S+")


def extract_urls(path):
    wb = load_workbook(path)
    urls = set()
    ws1 = wb["Categorías"]
    for row in ws1.iter_rows(min_row=2, values_only=True):
        fuentes_cell = row[4] or ""
        urls.update(URL_RE.findall(fuentes_cell))
    ws2 = wb["Informes relacionados"]
    for row in ws2.iter_rows(min_row=2, values_only=True):
        enlace = row[3] or ""
        if enlace:
            urls.update(URL_RE.findall(enlace))
    return sorted(urls)


def check(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status < 400
    except Exception:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                return resp.status < 400
        except Exception as e:
            print(f"  FAIL {url}: {e}")
            return False


def main():
    urls = extract_urls("matriz-categorias-observatorio.xlsx")
    print(f"Verificando {len(urls)} URLs únicas...")
    failures = [u for u in urls if not check(u)]
    if failures:
        print(f"\n{len(failures)} enlaces rotos:")
        for u in failures:
            print(f"  - {u}")
        sys.exit(1)
    print("Todos los enlaces responden.")


if __name__ == "__main__":
    main()
