"""Procura em assets/ as capturas, o vídeo e a imagem de compartilhamento de cada idioma (gerados pelo preparar_midia.py)."""
import re

from config import RAIZ
from textos import tx

CAPTURAS = (
    "letra-karaoke", "ouvir", "partitura", "partitura-grande", "andamento-tom", "contagem", "instrumentos", "ouvir-voz", "afinador", "afinador-instrumento",
    "metronomo", "gravador", "gravador-gravando", "lista", "busca", "letra-estilos", "aparencia", "alto-contraste", "primeiro-uso-voz", "primeiro-uso", "ajustes",
)  # a ordem da faixa (a primeira é a do topo)
_ARQ_CAPTURA = re.compile(r"(\d+)-([a-z]+(?:-[a-z]+)*)\.([0-9a-f]{8})-(\d+)")


def _grupos_da_origem(origem, sub):
    """{(nome, hash): {largura: (caminho, mtime)}} das capturas de uma pasta."""
    grupos = {}
    for arq in sorted((RAIZ / "assets" / "capturas" / origem / sub).glob("*.webp")):
        m = _ARQ_CAPTURA.fullmatch(arq.stem)
        if m:
            caminho = "/".join(p for p in ("/assets/capturas", origem, sub, arq.name) if p)
            grupos.setdefault((m.group(2), m.group(3)), {})[int(m.group(4))] = (caminho, arq.stat().st_mtime)
    return grupos


def _mais_novo(item):
    """A chave de ordenação de um grupo: o mtime mais recente entre os tamanhos."""
    return max(m for _, m in item[1].values())


def _nomes_da_origem(origem, sub):
    """{nome: ({largura: caminho}, origem)}; de dois conjuntos com o mesmo nome vale o mais novo."""
    grupos = _grupos_da_origem(origem, sub)
    return {
        nome: ({w: caminho for w, (caminho, _) in tamanhos.items()}, origem)
        for (nome, _), tamanhos in sorted(grupos.items(), key=_mais_novo)
    }


def midia_capturas(lang, sub=""):
    """As capturas do idioma (assets/capturas/<lang>[/claro]/, geradas pelo preparar_midia.py): [(nome, {largura: caminho}, idioma de origem)] na ordem do carrossel.
    sub="" é o tema escuro e sub="claro" o claro. O que faltar no idioma é completado com as do português (o texto alternativo continua
    no idioma da página). Se sobrar mais de um conjunto do mesmo nome (arquivo copiado à mão), vale o mais novo."""
    por_nome = {}
    for origem in dict.fromkeys(("pt", lang)):  # o idioma da página sobrescreve o português
        por_nome.update(_nomes_da_origem(origem, sub))
    return [(n, *por_nome[n]) for n in CAPTURAS if n in por_nome]


def _video_da_origem(origem, suf):
    """(webm, mp4, poster, largura, altura, origem) do vídeo de uma origem, ou None."""
    pasta = RAIZ / "assets" / "video"
    padrao = rf"demo-{origem}{suf}\.([0-9a-f]{{8}})-(\d+)x(\d+)"
    for poster in sorted(pasta.glob(f"demo-{origem}{suf}.*.webp")):
        m = re.fullmatch(padrao, poster.stem)
        nome = f"demo-{origem}{suf}.{m.group(1)}" if m else ""
        if m and (pasta / f"{nome}.mp4").is_file() and (pasta / f"{nome}.webm").is_file():
            base = f"/assets/video/{nome}"
            return f"{base}.webm", f"{base}.mp4", f"/assets/video/{poster.name}", int(m.group(2)), int(m.group(3)), origem
    return None


def midia_video(lang, suf=""):
    """(webm, mp4, poster, largura, altura, idioma de origem) do vídeo do idioma (ou do português), ou None se ainda não há vídeo.
    suf="" é o tema escuro e suf="-claro" o claro."""
    for origem in (lang, "pt"):
        video = _video_da_origem(origem, suf)
        if video:
            return video
    return None


def imagem_og(lang):
    """A imagem de compartilhamento do idioma (assets/og-<lang>.<hash>.jpg, feita pelo preparar_midia.py com capturas reais);
    sem ela, a og-image.jpg de antes. Só a de capturas leva tamanho e texto alternativo."""
    achadas = sorted((RAIZ / "assets").glob(f"og-{lang}.*.jpg"))
    if len(achadas) > 1:  # adivinhar pelo mtime não é determinístico (o git não o preserva)
        raise SystemExit(f"erro: mais de um og-{lang}.*.jpg em assets/: {[a.name for a in achadas]}. Apague os antigos.")
    if not achadas:
        return {"caminho": "/assets/og-image.jpg", "extra": ""}
    alt = tx(lang, "site.og_alt")
    extra = (
        '  <meta property="og:image:width" content="1200">\n  <meta property="og:image:height" content="630">\n'
        f'  <meta property="og:image:alt" content="{alt}">\n'
        f'  <meta name="twitter:image:alt" content="{alt}">\n'
    )
    return {"caminho": f"/assets/{achadas[0].name}", "extra": extra}
