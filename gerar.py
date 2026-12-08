#!/usr/bin/env python3
"""Gera as 6 páginas do site (início e política de privacidade em pt-BR, en e es).

Uso:  python3 gerar.py          # reescreve index.html, en/, es/, privacidade/, sitemap.xml, robots.txt e llms.txt
O HTML gerado fica versionado (o deploy não tem build: o Dockerfile só copia os arquivos para o nginx).

Os textos ficam em i18n/pt.py (referência), i18n/en.py e i18n/es.py, com as mesmas chaves nos três (python3 verificar_traducoes.py
confere). Para mudar um texto, edite as três e rode o gerar.py. Sem dependências além do Python 3.
"""
import json
import re
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SITE = "https://bibliotecamusical.app"
EMAIL = "contato@bibliotecamusical.app"
ATUALIZADO = "2026-12-08"
GITHUB = "https://github.com/HyakoV3/biblioteca-musical"
RELEASES = GITHUB + "/releases"
BAIXAR = "/baixar/github"  # o nginx redireciona para os releases (o clique aparece no log, sem JavaScript de análise)

# (idioma) -> caminho da página inicial e da política
CAMINHOS = {
    "pt": ("/", "/privacidade/"),
    "en": ("/en/", "/en/privacy/"),
    "es": ("/es/", "/es/privacidad/"),
}
LANG_HTML = {"pt": "pt-BR", "en": "en", "es": "es"}
OG_LOCALE = {"pt": "pt_BR", "en": "en_US", "es": "es_419"}

def carregar():
    """Os textos de cada idioma (i18n/<codigo>.py). O português é a referência; verificar_traducoes.py confere as chaves."""
    import importlib
    return {l: importlib.import_module(f"i18n.{l}").TEXTOS for l in ("pt", "en", "es")}


DIC = carregar()

# Ícones: o subset do Iconify versionado em icones/subset.json (atualizado à mão por icones/atualizar_subset.py). Sem CDN e sem rede aqui:
# cada ícone vira um <svg> inline na página. Licenças: Lucide (ISC) e Simple Icons (CC0); ver o README.
SUBSET = json.loads((RAIZ / "icones" / "subset.json").read_text(encoding="utf-8"))


def icone(conjunto, nome, classe="icone"):
    """SVG inline de um ícone do subset. Decorativo (aria-hidden): o texto ao lado é quem nomeia."""
    c = SUBSET[conjunto]
    i = c["icons"][nome]
    w, h = i.get("width", c["width"]), i.get("height", c["height"])
    return (f'<svg class="{classe}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="1.25em" height="1.25em" '
            f'aria-hidden="true" focusable="false">{i["body"]}</svg>')


# Um ícone para cada cartão de recurso (home.rec.N), na ordem dos cartões.
ICONES_RECURSOS = ("mic-vocal", "music", "audio-lines", "audio-waveform", "metronome", "circle-dot")


def tr(lang, chave, **params):
    """Texto de uma chave no idioma, com os {parametros} preenchidos (o e-mail de contato sempre vai como {email})."""
    texto = DIC[lang][chave]
    for nome, valor in {"email": EMAIL, **params}.items():
        texto = texto.replace("{" + nome + "}", str(valor))
    return texto


def contar(molde):
    """Quantos itens numerados o português tem: molde 'home.rec.{}.titulo' conta 1, 2, 3... enquanto a chave existir."""
    n = 0
    while molde.format(n + 1) in DIC["pt"]:
        n += 1
    return n


def numerados(lang, prefixo):
    """Os valores de prefixo.1, prefixo.2... (as listas dos textos), na ordem."""
    n, saida = 1, []
    while f"{prefixo}.{n}" in DIC["pt"]:
        saida.append(tr(lang, f"{prefixo}.{n}"))
        n += 1
    return saida


# Confere cedo (com mensagem clara) que há um ícone para cada cartão e que todos estão no subset.
assert contar("home.rec.{}.titulo") == len(ICONES_RECURSOS), "ICONES_RECURSOS precisa ter um ícone para cada cartão home.rec.N"
for _nome in ICONES_RECURSOS:
    assert _nome in SUBSET["lucide"]["icons"], f"o ícone lucide:{_nome} não está em icones/subset.json (rode icones/atualizar_subset.py)"


ICONE_PARA_CLARO = '<svg class="icon-to-light" width="1.2rem" height="1.2rem" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/></g></svg>'
ICONE_PARA_ESCURO = '<svg class="icon-to-dark" width="1.2rem" height="1.2rem" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'


def json_ld(lang):
    """MobileApplication (subtipo de SoftwareApplication) da página inicial. Sem aggregateRating nem review (não há avaliações e não vamos inventar): vale só como dado semântico."""
    dados = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": tr(lang, "site.nome"),
        "description": tr(lang, "site.descricao"),
        "operatingSystem": "Android",
        "applicationCategory": "MultimediaApplication",
        "inLanguage": ["pt-BR", "en", "es"],
        "isAccessibleForFree": True,
        "license": "https://opensource.org/license/mit",
        "downloadUrl": RELEASES,
        "url": SITE + CAMINHOS[lang][0],
        "image": SITE + "/assets/logo-512.png",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    return json.dumps(dados, ensure_ascii=False, indent=2).replace("</", "<\\/")


CAPTURAS = ("lista", "letra-karaoke", "partitura", "afinador", "metronomo", "gravador")  # a ordem da faixa (a primeira é a do topo)


def midia_capturas(lang, sub=""):
    """As capturas do idioma (assets/capturas/<lang>[/claro]/, geradas pelo preparar_midia.py): [(nome, {largura: caminho}, idioma de origem)] na ordem do carrossel.
    sub="" é o tema escuro e sub="claro" o claro. O que faltar no idioma é completado com as do português (o texto alternativo continua
    no idioma da página). Se sobrar mais de um conjunto do mesmo nome (arquivo copiado à mão), vale o mais novo."""
    por_nome = {}
    for origem in ("pt", lang) if lang != "pt" else ("pt",):  # o idioma da página sobrescreve o português
        grupos = {}
        for arq in sorted((RAIZ / "assets" / "capturas" / origem / sub).glob("*.webp")):
            m = re.fullmatch(r"(\d+)-([a-z]+(?:-[a-z]+)*)\.([0-9a-f]{8})-(\d+)", arq.stem)
            if m:
                caminho = "/".join(p for p in ("/assets/capturas", origem, sub, arq.name) if p)
                grupos.setdefault((m.group(2), m.group(3)), {})[int(m.group(4))] = (caminho, arq.stat().st_mtime)
        for (nome, _), tamanhos in sorted(grupos.items(), key=lambda kv: max(m for _, m in kv[1].values())):
            por_nome[nome] = ({w: caminho for w, (caminho, _) in tamanhos.items()}, origem)
    return [(n, *por_nome[n]) for n in CAPTURAS if n in por_nome]


def midia_video(lang, suf=""):
    """(webm, mp4, poster, largura, altura, idioma de origem) do vídeo do idioma (ou do português), ou None se ainda não há vídeo.
    suf="" é o tema escuro e suf="-claro" o claro."""
    for origem in (lang, "pt"):
        pasta = RAIZ / "assets" / "video"
        for poster in sorted(pasta.glob(f"demo-{origem}{suf}.*.webp")):
            m = re.fullmatch(rf"demo-{origem}{suf}\.([0-9a-f]{{8}})-(\d+)x(\d+)", poster.stem)
            if not m:
                continue
            base = f"/assets/video/demo-{origem}{suf}.{m.group(1)}"
            if (pasta / f"demo-{origem}{suf}.{m.group(1)}.mp4").is_file() and (pasta / f"demo-{origem}{suf}.{m.group(1)}.webm").is_file():
                return f"{base}.webm", f"{base}.mp4", f"/assets/video/{poster.name}", int(m.group(2)), int(m.group(3)), origem
    return None


ICONE_ANT = '<svg width="1.25rem" height="1.25rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4" d="M15 5l-7 7 7 7"/></svg>'
ICONE_PROX = '<svg width="1.25rem" height="1.25rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4" d="M9 5l7 7-7 7"/></svg>'


def img_captura(lang, nome, tamanhos, classe):
    larguras = sorted(tamanhos)
    srcset = ", ".join(f"{tamanhos[w]} {w}w" for w in larguras)
    cls = f' class="{classe}"' if classe else ""
    # Sem loading="lazy" de propósito: as imagens dos dois temas baixam já (também a do tema escondido, display: none), para a
    # troca de tema e a volta do carrossel serem instantâneas, sem caixa vazia. São WebP de ~20 a 50 KB cada.
    return (
        f'<img{cls} src="{tamanhos[larguras[-1]]}" srcset="{srcset}" sizes="240px" '
        f'width="360" height="640" decoding="async" alt="{escape(tr(lang, f"home.cap.{nome}.alt"))}">'
    )


def secao_capturas(lang):
    """Carrossel de capturas no padrão do PrimeVue v4 (Carousel: botões anterior/próximo, viewport, indicadores, circular, autoplay), em HTML,
    CSS e JS puros. Sem JavaScript vira uma faixa com rolagem horizontal. Com as duas versões de tema, cada captura leva as duas imagens e o
    CSS mostra a do tema atual (html.dark-mode); sem a versão clara, mostra sempre a escura."""
    escuras = midia_capturas(lang)
    if not escuras:
        return ""
    # A versão clara só vale se vier do mesmo idioma da escura (senão o tema mudaria o idioma da captura).
    claras = {nome: (tam, origem) for nome, tam, origem in midia_capturas(lang, "claro")}
    itens = []
    total = len(escuras)
    for i, (nome, tamanhos, origem) in enumerate(escuras, 1):
        if nome in claras and claras[nome][1] == origem:
            imgs = img_captura(lang, nome, tamanhos, "so-escuro") + img_captura(lang, nome, claras[nome][0], "so-claro")
        else:
            imgs = img_captura(lang, nome, tamanhos, "")
        rotulo = escape(tr(lang, "home.carrossel_slide", n=i, total=total))
        itens.append(
            f'                <div class="p-carousel-item" role="group" aria-roledescription="slide" aria-label="{rotulo}">'
            f'<figure class="tela">{imgs}</figure></div>'
        )
    t = lambda chave: escape(tr(lang, chave))  # noqa: E731
    lista = "\n".join(itens)
    return f"""    <section class="section" id="telas">
      <h2>{t("home.cap_titulo")}</h2>
      <div class="p-carousel" role="region" aria-roledescription="carousel" aria-label="{t("home.cap_titulo")}"
           data-ir="{t("home.carrossel_ir")}" data-pausar="{t("home.carrossel_pausar")}" data-tocar="{t("home.carrossel_tocar")}">
        <div class="p-carousel-content-container">
          <div class="p-carousel-content">
            <button class="p-carousel-prev-button" type="button" hidden aria-label="{t("home.carrossel_ant")}">{ICONE_ANT}</button>
            <div class="p-carousel-viewport" tabindex="0">
              <div class="p-carousel-item-list" aria-live="off">
{lista}
              </div>
            </div>
            <button class="p-carousel-next-button" type="button" hidden aria-label="{t("home.carrossel_prox")}">{ICONE_PROX}</button>
          </div>
        </div>
        <div class="p-carousel-footer"><ul class="p-carousel-indicator-list" hidden></ul></div>
      </div>
    </section>

"""


def tag_video(v, idv, classe, descricao_id):
    webm, mp4, poster, w, h, _ = v
    cls = f"demo-video {classe}".strip()
    return (
        f'        <video id="{idv}" class="{cls}" muted loop playsinline controls preload="auto" poster="{poster}" width="{w}" height="{h}" aria-describedby="{descricao_id}">\n'
        f'          <source src="{webm}" type="video/webm">\n'
        f'          <source src="{mp4}" type="video/mp4">\n'
        f"        </video>\n"
    )


def secao_video(lang):
    escuro = midia_video(lang)
    if not escuro:
        return ""
    claro = midia_video(lang, "-claro")
    if claro and claro[5] != escuro[5]:
        claro = None  # a versão clara é de outro idioma que a escura: não mistura
    # Com os dois temas, há dois <video> (o do tema escondido não baixa nada); o js/video.js passa de um para o outro ao trocar o tema.
    videos = tag_video(escuro, "demo", "so-escuro" if claro else "", "video-desc")
    if claro:
        videos += tag_video(claro, "demo-claro", "so-claro", "video-desc")
    return f"""    <section class="section" aria-labelledby="video-titulo">
      <h2 id="video-titulo">{escape(tr(lang, "home.video_titulo"))}</h2>
      <div class="video-box">
{videos}        <button id="video-btn" class="video-btn" type="button" hidden data-pausar="{escape(tr(lang, "home.video_pausar"))}" data-tocar="{escape(tr(lang, "home.video_tocar"))}">{escape(tr(lang, "home.video_tocar"))}</button>
      </div>
      <p id="video-desc" class="hero-sub centro">{escape(tr(lang, "home.video_desc"))}</p>
    </section>

"""


def imagem_og(lang):
    """A imagem de compartilhamento do idioma (assets/og-<lang>.<hash>.jpg, feita pelo preparar_midia.py com capturas reais);
    sem ela, a og-image.jpg de antes. Só a de capturas leva tamanho e texto alternativo."""
    achadas = sorted((RAIZ / "assets").glob(f"og-{lang}.*.jpg"))
    if len(achadas) > 1:  # adivinhar pelo mtime não é determinístico (o git não o preserva)
        raise SystemExit(f"erro: mais de um og-{lang}.*.jpg em assets/: {[a.name for a in achadas]}. Apague os antigos.")
    if not achadas:
        return {"caminho": "/assets/og-image.jpg", "extra": ""}
    extra = (
        '  <meta property="og:image:width" content="1200">\n  <meta property="og:image:height" content="630">\n'
        f'  <meta property="og:image:alt" content="{escape(tr(lang, "site.og_alt"))}">\n'
        f'  <meta name="twitter:image:alt" content="{escape(tr(lang, "site.og_alt"))}">\n'
    )
    return {"caminho": f"/assets/{achadas[0].name}", "extra": extra}


def cabecalho(lang, titulo, descricao, pagina, canonico_path, outras):
    hreflangs = "\n".join(f'  <link rel="alternate" hreflang="{LANG_HTML[l]}" href="{SITE}{outras[l]}">' for l in ("pt", "en", "es"))
    hreflangs += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{outras["pt"]}">'
    og = imagem_og(lang)
    ld = f'  <script type="application/ld+json">\n{json_ld(lang)}\n  </script>\n' if pagina == "home" else ""
    return f'''<!DOCTYPE html>
<html lang="{LANG_HTML[lang]}" data-rotulo-claro="{escape(tr(lang, "site.tema_claro"))}" data-rotulo-escuro="{escape(tr(lang, "site.tema_escuro"))}" data-lang-pt="{outras["pt"]}" data-lang-en="{outras["en"]}" data-lang-es="{outras["es"]}" data-sugestao-pt="{escape(tr(lang, "site.sugestao.pt"))}" data-sugestao-en="{escape(tr(lang, "site.sugestao.en"))}" data-sugestao-es="{escape(tr(lang, "site.sugestao.es"))}" data-sugestao-fechar="{escape(tr(lang, "site.sugestao_fechar"))}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(titulo)}</title>
  <script src="/js/theme-init.js"></script>
  <script src="/js/lang.js"></script>
  <meta name="description" content="{escape(descricao)}">
  <link rel="canonical" href="{SITE}{canonico_path}">
{hreflangs}

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{escape(tr(lang, "site.nome"))}">
  <meta property="og:locale" content="{OG_LOCALE[lang]}">
  <meta property="og:title" content="{escape(titulo)}">
  <meta property="og:description" content="{escape(descricao)}">
  <meta property="og:url" content="{SITE}{canonico_path}">
  <meta property="og:image" content="{SITE}{og['caminho']}">
{og['extra']}  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="/assets/favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="stylesheet" href="/css/style.css">
{ld}</head>
<body>
'''


def topo(lang, outras, home_path):
    seletor = " ".join(
        f'<a href="{outras[l]}" hreflang="{LANG_HTML[l]}" lang="{LANG_HTML[l]}"' + (' aria-current="true"' if l == lang else "") + f">{l.upper()}</a>"
        for l in ("pt", "en", "es")
    )
    return f'''  <header class="topbar">
    <a href="{home_path}" class="brand">
      <img src="/assets/logo-72.png" alt="" class="brand-mark" width="36" height="36">
      <span>{escape(tr(lang, "site.nome"))}</span>
    </a>
    <nav class="topbar-nav" aria-label="{escape(tr(lang, "site.nome"))}">
      <a href="{home_path}#recursos">{escape(tr(lang, "site.nav_recursos"))}</a>
      <a href="{home_path}#baixar">{escape(tr(lang, "site.nav_baixar"))}</a>
      <a href="{CAMINHOS[lang][1]}">{escape(tr(lang, "site.nav_privacidade"))}</a>
      <span class="lang" role="group" aria-label="{escape(tr(lang, "site.lang_rotulo"))}">{seletor}</span>
    </nav>
  </header>

  <button id="theme-toggle" class="theme-toggle" type="button" aria-label="{escape(tr(lang, "site.tema_aria"))}" title="{escape(tr(lang, "site.tema_claro"))}">
    {ICONE_PARA_CLARO}
    {ICONE_PARA_ESCURO}
  </button>

'''


def rodape(lang, com_video=False, com_carrossel=False):
    extra = ('  <script src="/js/carousel.js"></script>\n' if com_carrossel else "") + ('  <script src="/js/video.js"></script>\n' if com_video else "")
    return f'''  <footer class="footer">
    <p class="footer-aviso">{escape(tr(lang, "site.rodape_dev"))}<br>{escape(tr(lang, "site.rodape_aviso"))}<br>{escape(tr(lang, "site.rodape_marca"))}</p>
    <nav class="footer-links" aria-label="{escape(tr(lang, "site.rodape_links"))}">
      <a href="{CAMINHOS[lang][1]}">{escape(tr(lang, "site.nav_privacidade"))}</a>
      <a href="{GITHUB}">{icone("simple-icons", "github", "icone icone-link")}GitHub</a>
      <a href="mailto:{EMAIL}">{escape(tr(lang, "site.rodape_contato"))}: {EMAIL}</a>
    </nav>
  </footer>

  <script src="/js/theme.js"></script>
{extra}</body>
</html>
'''


def pagina_inicial(lang):
    home, _ = CAMINHOS[lang]
    outras = {l: CAMINHOS[l][0] for l in CAMINHOS}
    cards = "\n".join(
        f'        <article class="card">\n          <span class="card-icone">{icone("lucide", ICONES_RECURSOS[i - 1], "icone")}</span>\n          <h3>{escape(tr(lang, f"home.rec.{i}.titulo"))}</h3>\n          <p>{escape(tr(lang, f"home.rec.{i}.texto"))}</p>\n        </article>'
        for i in range(1, contar("home.rec.{}.titulo") + 1)
    )
    provas = "\n".join(f"        <li>{escape(p)}</li>" for p in numerados(lang, "home.prova"))
    passos = "\n".join(f"        <li>{escape(p)}</li>" for p in numerados(lang, "home.passo"))
    return (
        cabecalho(lang, tr(lang, "site.titulo"), tr(lang, "site.descricao"), "home", home, outras)
        + topo(lang, outras, home)
        + f'''  <main>
    <section class="hero">
      <img src="/assets/logo-512.png" alt="{escape(tr(lang, "site.nome"))}" class="hero-mark" width="180" height="180">
      <h1>{escape(tr(lang, "home.h1"))}</h1>
      <p class="hero-sub">{escape(tr(lang, "home.sub"))}</p>
      <div class="cta">
        <a class="btn primary" href="{home}#baixar">{escape(tr(lang, "home.cta_baixar"))}</a>
        <a class="btn" href="{CAMINHOS[lang][1]}">{escape(tr(lang, "home.cta_privacidade"))}</a>
      </div>
      <p class="note">{escape(tr(lang, "home.nota_play"))}</p>
      <ul class="provas">
{provas}
      </ul>
    </section>

{secao_capturas(lang)}{secao_video(lang)}    <section id="recursos" class="section">
      <h2>{escape(tr(lang, "home.rec_titulo"))}</h2>
      <div class="grid">
{cards}
      </div>
    </section>

    <section class="section">
      <h2>{escape(tr(lang, "home.priv_titulo"))}</h2>
      <p class="hero-sub centro">{escape(tr(lang, "home.priv_texto"))}</p>
      <div class="cta"><a class="btn" href="{CAMINHOS[lang][1]}">{escape(tr(lang, "home.priv_link"))}</a></div>
    </section>

    <section id="baixar" class="section">
      <h2>{escape(tr(lang, "home.baixar_titulo"))}</h2>
      <ol class="steps">
{passos}
      </ol>
      <div class="cta"><a class="btn primary" href="{BAIXAR}">{icone("simple-icons", "github", "icone icone-btn")}{escape(tr(lang, "home.baixar_btn"))}</a></div>
      <aside class="aviso-fonte" aria-labelledby="fonte-titulo">
        <h3 id="fonte-titulo">{escape(tr(lang, "home.fonte_titulo"))}</h3>
        <p>{escape(tr(lang, "home.fonte_texto"))}</p>
        <p>{escape(tr(lang, "home.fonte_backup"))}</p>
      </aside>
    </section>
  </main>

'''
        + rodape(lang, com_video=bool(midia_video(lang)), com_carrossel=bool(midia_capturas(lang)))
    )


def blocos_da_secao(lang, n):
    """Os blocos de uma seção da política, na ordem: parágrafo (politica.N.b.M) ou lista (politica.N.b.M.li.K)."""
    saida, m = [], 1
    while f"politica.{n}.b.{m}" in DIC["pt"] or f"politica.{n}.b.{m}.li.1" in DIC["pt"]:
        if f"politica.{n}.b.{m}.li.1" in DIC["pt"]:
            itens = numerados(lang, f"politica.{n}.b.{m}.li")
            saida.append("      <ul>\n" + "\n".join(f"        <li>{li}</li>" for li in itens) + "\n      </ul>")
        else:
            saida.append(f"      <p>{tr(lang, f'politica.{n}.b.{m}')}</p>")
        m += 1
    return saida


def pagina_politica(lang):
    home, politica = CAMINHOS[lang]
    outras = {l: CAMINHOS[l][1] for l in CAMINHOS}
    blocos = []
    for n in range(1, contar("politica.{}.titulo") + 1):
        blocos.append(f"      <h2>{escape(tr(lang, f'politica.{n}.titulo'))}</h2>\n" + "\n".join(blocos_da_secao(lang, n)))
    return (
        cabecalho(lang, tr(lang, "politica.titulo_pag"), tr(lang, "politica.descricao"), "politica", politica, outras)
        + topo(lang, outras, home)
        + f'''  <main>
    <article class="prose">
      <p><a href="{home}">{escape(tr(lang, "site.voltar"))}</a></p>
      <h1>{escape(tr(lang, "politica.titulo"))}</h1>
      <p class="meta">{escape(tr(lang, "politica.meta"))}</p>
{chr(10).join(blocos)}
    </article>
  </main>

'''
        + rodape(lang)
    )


def escrever(caminho, conteudo):
    destino = RAIZ / caminho.lstrip("/")
    if destino.suffix != ".html":
        destino = destino / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(conteudo, encoding="utf-8")


def main():
    for lang, (home, politica) in CAMINHOS.items():
        escrever(home, pagina_inicial(lang))
        escrever(politica, pagina_politica(lang))
    urls = []
    for lang, (home, politica) in CAMINHOS.items():
        urls.append((home, "1.0" if lang == "pt" else "0.8"))
        urls.append((politica, "0.5"))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for path, prio in urls:
        sm += f"  <url>\n    <loc>{SITE}{path}</loc>\n    <lastmod>{ATUALIZADO}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{prio}</priority>\n  </url>\n"
    sm += "</urlset>\n"
    (RAIZ / "sitemap.xml").write_text(sm, encoding="utf-8")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /baixar/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (RAIZ / "llms.txt").write_text(
        "# Biblioteca Musical\n\n> App gratuito para Android: letra dos hinos com destaque no ritmo (karaokê), partituras por instrumento, afinador, metrônomo e gravador. Sem anúncios, sem conta, sem rastreadores.\n\n"
        f"Esta página ({SITE}) é a landing do app: recursos, como instalar e a política de privacidade (pt-BR, en e es). O app não coleta dados pessoais; a única conexão com a internet é o download opcional do hinário, das partituras e dos sons, pelo GitHub.\n\n"
        f"- Política de privacidade: {SITE}/privacidade/\n- Código e releases: {GITHUB}\n",
        encoding="utf-8",
    )
    print("gerado: 6 páginas, sitemap.xml, robots.txt e llms.txt")


if __name__ == "__main__":
    main()
