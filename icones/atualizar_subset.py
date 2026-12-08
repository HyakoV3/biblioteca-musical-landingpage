#!/usr/bin/env python3
"""Atualiza icones/subset.json com os ícones usados no site, a partir da API do Iconify.

Só roda à mão, quando se troca ou acrescenta um ícone (precisa de internet). O gerar.py **não** usa rede: lê o subset.json já versionado
e embute cada ícone como SVG inline nas páginas, então o site não faz nenhuma requisição a CDN.

Para usar um ícone novo, acrescente "conjunto:nome" em ICONES, rode este script e use icone("conjunto", "nome") (svgs.py) nos módulos de páginas.
"""
import json
import os
import urllib.request
from pathlib import Path

ICONES = {
    "lucide": ["mic-vocal", "music", "audio-lines", "audio-waveform", "metronome", "circle-dot"],  # ISC (o "music" vem do Feather: MIT); ver LICENSE-lucide.txt
    "simple-icons": ["github"],  # CC0 (logo do GitHub; a marca continua sendo do GitHub)
}
API = "https://api.iconify.design"
DESTINO = Path(__file__).resolve().parent / "subset.json"


def baixar(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": "icones-subset/1.0"})  # a API recusa o user-agent padrão do Python
    with urllib.request.urlopen(pedido, timeout=30) as r:  # noqa: S310 (URL fixa, só leitura)
        return json.load(r)


def buscar_conjunto(prefixo, nomes):
    conjunto = baixar(f"{API}/{prefixo}.json?icons={','.join(nomes)}")
    faltando = [n for n in nomes if n not in conjunto.get("icons", {})]
    if faltando:
        raise SystemExit(f"erro: {prefixo} não tem {faltando}")
    return conjunto


def montar_entrada(prefixo, conjunto, info):
    return {
        "prefix": prefixo,
        "info": {"name": info["name"], "author": info.get("author", {}), "license": info.get("license", {})},
        "width": conjunto.get("width", info.get("width", 24)),
        "height": conjunto.get("height", info.get("height", 24)),
        "icons": conjunto["icons"],
    }


def gravar_atomico(saida):
    # Escrita atômica: se o script morrer no meio, o subset.json anterior continua inteiro.
    tmp = DESTINO.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, DESTINO)


def main():
    saida = {}
    for prefixo, nomes in ICONES.items():
        conjunto = buscar_conjunto(prefixo, nomes)
        info = baixar(f"{API}/collections?prefixes={prefixo}")[prefixo]
        saida[prefixo] = montar_entrada(prefixo, conjunto, info)
    gravar_atomico(saida)
    print(f"{sum(len(c['icons']) for c in saida.values())} ícones em {DESTINO}")


if __name__ == "__main__":
    main()
