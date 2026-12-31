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
# Itens técnicos que não vão para uma página pública: trabalho interno (pesquisa de direitos autorais, óbitos de autores, divulgação) e iOS (o app só é oferecido para Android).
INTERNO = re.compile(r"I-72|I-74|óbito|risco|direitos|domínio público|divulga|\biOS\b|iPhone|\.ipa", re.IGNORECASE)


DATAS = {}  # versão -> data do CHANGELOG (para conferir a de novidades_dados.py)
PULADOS = []  # itens técnicos internos que ficaram de fora


def ler(caminho):
    """{versao: [(secao, [itens])]} de tudo o que não é a primeira camada."""
    try:
        linhas = Path(caminho).read_text(encoding="utf-8").splitlines()
    except OSError as erro:
        raise SystemExit(f"não consegui ler {caminho}: {erro}")
    saida, versao, secao, em_mudancas = {}, None, None, False
    DATAS.clear()
    for linha in linhas:
        if linha.startswith("## "):  # todo "## " encerra a versão atual; "## [Unreleased]" e afins não casam e ficam sem versão
            m = re.match(r"## \[([^\]]+)\]", linha)
            versao, secao, em_mudancas = (m.group(1) if m else None), None, False
            if m and (d := re.search(r"\((\d{4}-\d{2}-\d{2})\)", linha)):
                DATAS[versao] = d.group(1)
        elif linha.startswith("### "):
            em_mudancas, secao = linha.strip() == "### Mudanças", None  # só "### Mudanças" tem as seções; "### 🔬 Code Quality" fica de fora
        elif m := re.match(r"#### (.+)", linha):
            secao = m.group(1).strip()
            if versao and em_mudancas and secao not in PRIMEIRA_CAMADA:
                saida.setdefault(versao, []).append((secao, []))
        elif re.match(r"[*+-] ", linha) and versao and em_mudancas and secao and secao not in PRIMEIRA_CAMADA:
            item = linha[2:].strip()
            if INTERNO.search(item):
                PULADOS.append(item)
            else:
                saida[versao][-1][1].append(item)
    return saida


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    tudo = ler(sys.argv[1])
    erradas = [f'{v["versao"]}: {v["data"]} (CHANGELOG: {DATAS.get(v["versao"])})' for v in VERSOES if DATAS.get(v["versao"]) != v["data"]]
    if erradas:  # a data da página tem de ser a do CHANGELOG
        raise SystemExit("data diferente do CHANGELOG em: " + "; ".join(erradas))
    faltando = [v["versao"] for v in VERSOES if v["versao"] not in tudo]
    if faltando:  # pode ser só uma versão sem itens técnicos, ou um erro de digitação em novidades_dados.py: o bloco "Detalhes técnicos" some nela
        print("aviso: sem itens técnicos no CHANGELOG para:", ", ".join(faltando), file=sys.stderr)
    escolhidas = {v["versao"]: tudo.get(v["versao"], []) for v in VERSOES}
    destino = Path(__file__).resolve().parent / "novidades_tecnico.py"
    destino.write_text('"""Gerado por importar_changelog.py a partir do CHANGELOG.md do app: não edite à mão."""\nTECNICO = ' + pprint.pformat(escolhidas, width=140) + "\n", encoding="utf-8")
    print(f"itens internos deixados de fora: {len(PULADOS)}")
    print("gravado:", destino.name, {v: sum(len(i) for _, i in s) for v, s in escolhidas.items()})


if __name__ == "__main__":
    main()
