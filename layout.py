"""A moldura de cada página: cabeçalho (<head>), topo e rodapé."""
import json
from dataclasses import dataclass

from config import CAMINHOS, CAMINHOS_NOVIDADES, EMAIL, GITHUB, IDIOMAS, INSTALACAO_LIBERADA, LANG_HTML, OG_LOCALE, PATROCINIO, PLAY, SITE, SPONSORS
from midia import imagem_og
from svgs import ICONE_PARA_CLARO, ICONE_PARA_ESCURO, icone
from textos import preencher, tr


@dataclass(frozen=True)
class Pagina:
    """O que o cabeçalho precisa saber da página. titulo e descricao são chaves dos textos; outras é {idioma: caminho desta página}."""
    lang: str
    tipo: str
    titulo: str
    descricao: str
    canonico: str
    outras: dict


CABECALHO = '''<!DOCTYPE html>
<html lang="{lang_html}" data-rotulo-claro="[[site.tema_claro]]" data-rotulo-escuro="[[site.tema_escuro]]" data-lang-pt="{pt}" data-lang-en="{en}" data-lang-es="{es}" data-sugestao-pt="[[site.sugestao.pt]]" data-sugestao-en="[[site.sugestao.en]]" data-sugestao-es="[[site.sugestao.es]]" data-sugestao-fechar="[[site.sugestao_fechar]]">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>[[{titulo}]]</title>
  <script src="/js/theme-init.js"></script>
  <script src="/js/lang.js"></script>
  <meta name="description" content="[[{descricao}]]">
  <link rel="canonical" href="{canonico}">
{hreflangs}

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="[[site.nome]]">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:title" content="[[{titulo}]]">
  <meta property="og:description" content="[[{descricao}]]">
  <meta property="og:url" content="{canonico}">
  <meta property="og:image" content="{og_imagem}">
{og_extra}  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="/assets/favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="stylesheet" href="/css/style.css">
{ld}</head>
<body>
'''

TOPO = '''  <header class="topbar">
    <a href="{home}" class="brand">
      <img src="/assets/logo-72.png" alt="" class="brand-mark" width="36" height="36">
      <span>[[site.nome]]</span>
    </a>
    <nav class="topbar-nav" aria-label="[[site.nome]]">
      <a href="{home}#recursos">[[site.nav_recursos]]</a>
{nav_baixar}      <a href="{novidades}">[[site.nav_novidades]]</a>
      <a href="{privacidade}">[[site.nav_privacidade]]</a>
      <span class="lang" role="group" aria-label="[[site.lang_rotulo]]">{seletor}</span>
    </nav>
  </header>

  <button id="theme-toggle" class="theme-toggle" type="button" aria-label="[[site.tema_aria]]" title="[[site.tema_claro]]">
    {icone_claro}
    {icone_escuro}
  </button>

'''

RODAPE = '''  <footer class="footer">
    <p class="footer-aviso">[[site.rodape_dev]]<br>[[site.rodape_aviso]]<br>[[site.rodape_marca]]</p>
    <nav class="footer-links" aria-label="[[site.rodape_links]]">
      <a href="{privacidade}">[[site.nav_privacidade]]</a>
      <a href="{GITHUB}">{icone_github}GitHub</a>
{sponsors}      <a href="mailto:{EMAIL}">[[site.rodape_contato]]: {EMAIL}</a>
    </nav>
  </footer>

  <script src="/js/theme.js"></script>
{extra}</body>
</html>
'''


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
        **({"downloadUrl": PLAY} if INSTALACAO_LIBERADA else {}),
        "url": SITE + CAMINHOS[lang][0],
        "image": SITE + "/assets/logo-512.png",
        **({"offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}} if INSTALACAO_LIBERADA else {}),
    }
    return json.dumps(dados, ensure_ascii=False, indent=2).replace("</", "<\\/")


def _hreflangs(outras):
    """Os <link rel="alternate"> dos três idiomas mais o x-default (português)."""
    linhas = [f'  <link rel="alternate" hreflang="{LANG_HTML[l]}" href="{SITE}{outras[l]}">' for l in IDIOMAS]
    linhas.append(f'  <link rel="alternate" hreflang="x-default" href="{SITE}{outras["pt"]}">')
    return "\n".join(linhas)


def cabecalho(pagina):
    lang, outras = pagina.lang, pagina.outras
    og = imagem_og(lang)
    ld = f'  <script type="application/ld+json">\n{json_ld(lang)}\n  </script>\n' if pagina.tipo == "home" else ""
    html = CABECALHO.format(
        lang_html=LANG_HTML[lang], pt=outras["pt"], en=outras["en"], es=outras["es"],
        titulo=pagina.titulo, descricao=pagina.descricao, canonico=SITE + pagina.canonico,
        hreflangs=_hreflangs(outras), og_locale=OG_LOCALE[lang], og_imagem=SITE + og["caminho"], og_extra=og["extra"], ld=ld,
    )
    if pagina.tipo == "404":  # uma 404 não tem endereço próprio: nada de canonical, hreflang nem og:url, e fica fora do índice
        linhas = [l for l in html.split("\n") if 'rel="canonical"' not in l and 'rel="alternate"' not in l and 'og:url' not in l]
        html = "\n".join(linhas).replace('  <meta name="description"', '  <meta name="robots" content="noindex">\n  <meta name="description"', 1)
    return preencher(lang, html)


def _seletor(lang, outras):
    """Os links de idioma do topo (o atual leva aria-current)."""
    atual = lambda l: ' aria-current="true"' if l == lang else ""  # noqa: E731
    return " ".join(
        f'<a href="{outras[l]}" hreflang="{LANG_HTML[l]}" lang="{LANG_HTML[l]}"{atual(l)}>{l.upper()}</a>' for l in IDIOMAS
    )


def topo(lang, outras, home_path):
    html = TOPO.format(
        home=home_path, privacidade=CAMINHOS[lang][1], novidades=CAMINHOS_NOVIDADES[lang][1], seletor=_seletor(lang, outras),
        nav_baixar='      <a href="{}#baixar">[[site.nav_baixar]]</a>\n'.format(home_path) if INSTALACAO_LIBERADA else "",
        icone_claro=ICONE_PARA_CLARO, icone_escuro=ICONE_PARA_ESCURO,
    )
    return preencher(lang, html)


def rodape(lang, com_video=False, com_carrossel=False):
    extra = ('  <script src="/js/carousel.js"></script>\n' if com_carrossel else "") + ('  <script src="/js/video.js"></script>\n' if com_video else "")
    html = RODAPE.format(
        privacidade=CAMINHOS[lang][1], GITHUB=GITHUB, sponsors=f'      <a href="{SPONSORS}" rel="noopener">Sponsors</a>\n' if PATROCINIO else "", EMAIL=EMAIL, extra=extra,
        icone_github=icone("simple-icons", "github", "icone icone-link"),
    )
    return preencher(lang, html)
