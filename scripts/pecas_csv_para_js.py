"""Converte o inventário de peças (CSV) em data/pecas.js.

Uso:  python3 scripts/pecas_csv_para_js.py caminho/para/pecas.csv

O CSV segue data/pecas-modelo.csv: separador ";", primeira linha com os nomes
das colunas, modelos compatíveis separados por "|", preço vazio = sob consulta.
As categorias existentes em data/pecas.js são mantidas; categorias novas no CSV
são acrescentadas com o próprio id como nome (pode editá-lo depois).
"""
import csv
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DESTINO = ROOT / "data" / "pecas.js"
ESTADOS = {"nova", "usada"}
DISPONIBILIDADE = {"sob-encomenda", "em-stock", "consultar"}


def categorias_atuais():
    texto = DESTINO.read_text(encoding="utf-8") if DESTINO.exists() else ""
    return [{"id": i, "nome": n} for i, n in re.findall(r'\{\s*id:\s*"([^"]+)",\s*nome:\s*"([^"]+)"\s*\}', texto)]


def ler(caminho):
    itens, erros = [], []
    with open(caminho, newline="", encoding="utf-8-sig") as f:
        for n, linha in enumerate(csv.DictReader(f, delimiter=";"), start=2):
            nome = (linha.get("nome") or "").strip()
            if not nome:
                continue
            estado = (linha.get("estado") or "nova").strip().lower()
            disp = (linha.get("disponibilidade") or "consultar").strip().lower()
            if estado not in ESTADOS:
                erros.append(f"linha {n}: estado '{estado}' inválido")
            if disp not in DISPONIBILIDADE:
                erros.append(f"linha {n}: disponibilidade '{disp}' inválida")
            preco = (linha.get("preco") or "").strip().replace("€", "").replace(",", ".")
            itens.append({
                "ref": (linha.get("ref") or "").strip() or None,
                "nome": nome,
                "estado": estado,
                "origem": (linha.get("origem") or ("Original Ligier" if estado == "nova" else "Usada selecionada")).strip(),
                "categoria": (linha.get("categoria") or "manutencao").strip(),
                "compativel": [m.strip() for m in (linha.get("compativel") or "").split("|") if m.strip()] or ["Consultar"],
                "disponibilidade": disp,
                "prazo": (linha.get("prazo") or "Consultar").strip(),
                "preco": float(preco) if preco else None,
                "foto": (linha.get("foto") or "").strip() or None,
            })
    return itens, erros


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    itens, erros = ler(sys.argv[1])
    if erros:
        sys.exit("Corrija o CSV:\n" + "\n".join(erros))
    cats = categorias_atuais()
    conhecidas = {c["id"] for c in cats}
    for item in itens:
        if item["categoria"] not in conhecidas:
            cats.append({"id": item["categoria"], "nome": item["categoria"]})
            conhecidas.add(item["categoria"])
    dados = {"atualizado": datetime.date.today().isoformat(), "exemplo": False, "categorias": cats, "itens": itens}
    cabecalho = DESTINO.read_text(encoding="utf-8").split("window.CL_PECAS")[0] if DESTINO.exists() else ""
    DESTINO.write_text(cabecalho + "window.CL_PECAS = " + json.dumps(dados, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
    print(f"{len(itens)} peças gravadas em {DESTINO.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
