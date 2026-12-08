"""Ícones SVG inline: o subset do Iconify (icones/subset.json) e os SVGs fixos da página."""
import json

from config import RAIZ

# Ícones: o subset do Iconify versionado em icones/subset.json (atualizado à mão por icones/atualizar_subset.py). Sem CDN e sem rede aqui:
# cada ícone vira um <svg> inline na página. Licenças: Lucide (ISC) e Simple Icons (CC0); ver o README.
SUBSET = json.loads((RAIZ / "icones" / "subset.json").read_text(encoding="utf-8"))

# Um ícone para cada cartão de recurso (home.rec.N), na ordem dos cartões.
ICONES_RECURSOS = ("mic-vocal", "music", "audio-lines", "audio-waveform", "metronome", "circle-dot")

ICONE_PARA_CLARO = '<svg class="icon-to-light" width="1.2rem" height="1.2rem" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/></g></svg>'
ICONE_PARA_ESCURO = '<svg class="icon-to-dark" width="1.2rem" height="1.2rem" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
ICONE_ANT = '<svg width="1.25rem" height="1.25rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4" d="M15 5l-7 7 7 7"/></svg>'
ICONE_PROX = '<svg width="1.25rem" height="1.25rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4" d="M9 5l7 7-7 7"/></svg>'


def icone(conjunto, nome, classe="icone"):
    """SVG inline de um ícone do subset. Decorativo (aria-hidden): o texto ao lado é quem nomeia."""
    c = SUBSET[conjunto]
    i = c["icons"][nome]
    w, h = i.get("width", c["width"]), i.get("height", c["height"])
    return (f'<svg class="{classe}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="1.25em" height="1.25em" '
            f'aria-hidden="true" focusable="false">{i["body"]}</svg>')
