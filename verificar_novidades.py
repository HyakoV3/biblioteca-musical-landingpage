#!/usr/bin/env python3
"""Confere novidades_dados.py: versões únicas e em ordem decrescente, datas válidas e o mesmo texto (não vazio) nos três idiomas, com a mesma quantidade de itens.

Roda no CI junto com verificar_traducoes.py. A data de cada versão contra o CHANGELOG do app é conferida por importar_changelog.py (que lê o arquivo do app).
"""
import sys
from datetime import date

from config import IDIOMAS
from novidades_dados import VERSOES


def _numero(versao):
    """(1, 5, 1) para "1.5.1"; None se a versão não tiver só números separados por ponto (sufixo, vazia...)."""
    try:
        return tuple(int(p) for p in str(versao).split("."))
    except ValueError:
        return None


def conferir():
    erros, anterior = ([] if VERSOES else ["VERSOES está vazia: a página Novidades precisa de ao menos uma versão"]), None
    vistas = set()
    for v in VERSOES:
        nome = v.get("versao", "?")
        if nome in vistas:
            erros.append(f"{nome}: versão repetida")
        vistas.add(nome)
        try:
            data = date.fromisoformat(v["data"])
        except (KeyError, ValueError):
            erros.append(f"{nome}: data inválida")
            data = None
        if _numero(nome) is None:
            erros.append(f"{nome}: número de versão inválido (use X.Y.Z)")
        elif anterior and _numero(anterior[0]) and (_numero(nome) >= _numero(anterior[0]) or (data and data > anterior[1])):
            erros.append(f"{nome}: fora de ordem (depois de {anterior[0]})")
        anterior = (nome, data or (anterior[1] if anterior else date.min))
        tldr, itens = v.get("tldr", {}), v.get("itens", {})
        for lang in IDIOMAS:
            if not str(tldr.get(lang, "")).strip():
                erros.append(f"{nome}: resumo vazio em {lang}")
            if not itens.get(lang) or not all(str(i).strip() for i in itens[lang]):
                erros.append(f"{nome}: itens vazios em {lang}")
        if len({len(itens.get(lang, [])) for lang in IDIOMAS}) != 1:
            erros.append(f"{nome}: quantidade de itens diferente entre os idiomas ({ {l: len(itens.get(l, [])) for l in IDIOMAS} })")
    return erros


if __name__ == "__main__":
    ruins = conferir()
    for e in ruins:
        print("erro:", e)
    print(f"{len(VERSOES)} versões conferidas." if not ruins else f"{len(ruins)} problema(s).")
    sys.exit(1 if ruins else 0)
