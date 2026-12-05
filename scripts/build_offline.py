"""Gera casa-leorne-prototipo-offline.html: o index.html com todas as imagens embutidas.

O ficheiro resultante funciona sozinho, sem internet e em qualquer pré-visualização.
Com o Pillow instalado, as fotografias são reduzidas (máx. 900 px) e convertidas
para WebP, para o ficheiro ficar leve o suficiente para enviar por e-mail.
"""
import base64
import io
import mimetypes
import pathlib
import re

try:
    from PIL import Image
except ImportError:  # sem Pillow: embute os ficheiros originais
    Image = None

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_SIDE = 900
html = (ROOT / "index.html").read_text(encoding="utf-8")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("image/svg+xml", ".svg")

cache = {}


def encode(path):
    data = path.read_bytes()
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if Image and mime in ("image/png", "image/jpeg", "image/webp"):
        try:
            img = Image.open(io.BytesIO(data))
            img.thumbnail((MAX_SIDE, MAX_SIDE))
            if img.mode not in ("RGB", "RGBA"):
                img = img.convert("RGBA")
            buf = io.BytesIO()
            img.save(buf, "WEBP", quality=78, method=6)
            if buf.tell() < len(data):
                data, mime = buf.getvalue(), "image/webp"
        except Exception as exc:  # imagem estranha: fica a original
            print(f"Sem compressão para {path.name}: {exc}")
    return f"data:{mime};base64," + base64.b64encode(data).decode()


def inline(match):
    rel = match.group(0)
    if rel not in cache:
        path = ROOT / rel
        cache[rel] = encode(path) if path.is_file() else rel
    return cache[rel]


def inline_script(match):
    path = ROOT / match.group(1)
    if not path.is_file():
        return match.group(0)
    return "<script>\n" + path.read_text(encoding="utf-8") + "\n</script>"


html = re.sub(r'<script src="(data/[A-Za-z0-9_./-]+\.js)"></script>', inline_script, html)
out = re.sub(r"(?:assets|audio)/[A-Za-z0-9_./-]+\.(?:png|jpe?g|webp|svg|mp3)", inline, html)
target = ROOT / "casa-leorne-prototipo-offline.html"
target.write_text(out, encoding="utf-8")
embedded = sum(1 for v in cache.values() if v.startswith("data:"))
print(f"Imagens embutidas: {embedded} de {len(cache)} · {target.stat().st_size / 1e6:.1f} MB")
