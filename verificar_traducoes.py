#!/usr/bin/env python3
"""Confere os textos do site em i18n/*.py, no mesmo molde do verificar-traducoes.py do app.

Uso:  python3 verificar_traducoes.py     # sai com código 1 se achar algum problema

Verifica, tendo o português (i18n/pt.py) como referência:
  - todo idioma tem exatamente as mesmas chaves (nenhuma faltando, nenhuma sobrando);
  - os parâmetros {entre chaves} de cada texto são os mesmos do português;
  - nenhum texto está vazio.
"""
import importlib
import re
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "i18n"
REFERENCIA = "pt"


def codigos():
    """Só arquivos cujo nome é um código de idioma (pt, en, es, pt-BR...); ignora __init__.py."""
    return sorted(p.stem for p in PASTA.glob("*.py") if re.fullmatch(r"[a-z]{2,3}", p.stem))


def parametros(texto):
    return sorted(re.findall(r"\{(\w+)\}", texto))


def main():
    sys.path.insert(0, str(PASTA.parent))
    dic = {c: importlib.import_module(f"i18n.{c}").TEXTOS for c in codigos()}
    ref = dic[REFERENCIA]
    problemas = []
    for c, d in dic.items():
        if c == REFERENCIA:
            continue
        problemas += [f"{c}: falta a chave {k!r}" for k in sorted(set(ref) - set(d))]
        problemas += [f"{c}: chave {k!r} não existe em {REFERENCIA}" for k in sorted(set(d) - set(ref))]
        for k, v in ref.items():
            if k in d and parametros(v) != parametros(d[k]):
                problemas.append(f"{c}: {k!r} tem parâmetros {parametros(d[k])}, esperado {parametros(v)}")
    for c, d in dic.items():
        problemas += [f"{c}: {k!r} está vazio" for k, v in d.items() if not v.strip()]
    print(f"idiomas: {', '.join(dic)} | chaves por idioma: " + ", ".join(f"{c} {len(d)}" for c, d in dic.items()))
    if problemas:
        print(f"\n{len(problemas)} problema(s):")
        print("\n".join(f"  - {p}" for p in problemas))
        sys.exit(1)
    print("Traduções consistentes.")


if __name__ == "__main__":
    main()
