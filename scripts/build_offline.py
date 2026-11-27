"""Gera casa-leorne-prototipo-offline.html: o index.html com todas as imagens embutidas.

O ficheiro resultante funciona sozinho, sem internet e em qualquer pré-visualização.
"""
import base64
import mimetypes
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("image/svg+xml", ".svg")

cache = {}


def inline(match):
    rel = match.group(0)
    if rel not in cache:
        path = ROOT / rel
        if not path.is_file():
            cache[rel] = rel
        else:
            mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            cache[rel] = f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()
    return cache[rel]


out = re.sub(r"assets/[A-Za-z0-9_./-]+\.(?:png|jpe?g|webp|svg)", inline, html)
embedded = sum(1 for k, v in cache.items() if v.startswith("data:"))
(ROOT / "casa-leorne-prototipo-offline.html").write_text(out, encoding="utf-8")
print(f"Imagens embutidas: {embedded} de {len(cache)}")
