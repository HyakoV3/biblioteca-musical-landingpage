#!/usr/bin/env python3
"""Lê o CHANGELOG.md do app e grava novidades_tecnico.py: os detalhes técnicos de cada versão (a segunda camada da página Novidades).

Uso:  python3 importar_changelog.py ../BibliotecaMusical/CHANGELOG.md     # depois: python3 gerar.py

Só entram as versões que estão em novidades_dados.py. "Novidades" e "Correções" ficam de fora porque são a primeira camada, escrita à mão e traduzida;
o bloco "Code Quality" também (não é mudança). Os itens ficam em português, como no CHANGELOG.
"""
import pprint
import re
import sys
from pathlib import Path

from novidades_dados import VERSOES

PRIMEIRA_CAMADA = {"Novidades", "Correções"}


def ler(caminho):
    """{versao: [(secao, [itens])]} de tudo o que não é a primeira camada."""
    saida, versao, secao = {}, None, None
    for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
        if m := re.match(r"## \[([\d.]+)\]", linha):
            versao, secao = m.group(1), None
        elif linha.startswith("### "):
            secao = None  # "### Mudanças" abre as seções; "### 🔬 Code Quality" e afins não contam
        elif m := re.match(r"#### (.+)", linha):
            secao = m.group(1).strip()
            if versao and secao not in PRIMEIRA_CAMADA:
                saida.setdefault(versao, []).append((secao, []))
        elif linha.startswith("* ") and versao and secao and secao not in PRIMEIRA_CAMADA:
            saida[versao][-1][1].append(linha[2:].strip())
    return saida


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    tudo = ler(sys.argv[1])
    escolhidas = {v["versao"]: tudo.get(v["versao"], []) for v in VERSOES}
    destino = Path(__file__).resolve().parent / "novidades_tecnico.py"
    destino.write_text('"""Gerado por importar_changelog.py a partir do CHANGELOG.md do app: não edite à mão."""\nTECNICO = ' + pprint.pformat(escolhidas, width=140) + "\n", encoding="utf-8")
    print("gravado:", destino.name, {v: sum(len(i) for _, i in s) for v, s in escolhidas.items()})


if __name__ == "__main__":
    main()
