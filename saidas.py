"""Grava os arquivos gerados: as páginas, o sitemap.xml, o robots.txt e o llms.txt."""
from config import ATUALIZADO, CAMINHOS, CAMINHOS_NOVIDADES, GITHUB, INSTALACAO_LIBERADA, PLAY, RAIZ, SITE, YOUTUBE
from novidades import pagina_novidades
from novidades_dados import VERSOES
from paginas import pagina_inicial, pagina_nao_encontrada, pagina_politica

INSTALAR = ", como instalar" if INSTALACAO_LIBERADA else ""
LLMS = (
    "# Biblioteca Musical\n\n> App gratuito para Android: estude hinos voz a voz, com letra no ritmo (karaokê), partitura por instrumento, afinador, metrônomo e gravador. Sem anúncios, sem conta, sem rastreadores. Interface em português, inglês e espanhol; código livre (MIT).\n\n"
    f"Esta página ({SITE}) é a landing do app: recursos{INSTALAR}, as novidades de cada versão e a política de privacidade (pt-BR, en e es). O app não coleta dados pessoais; a única conexão com a internet é o download opcional do hinário, das partituras e dos sons, pelo GitHub.\n\n"
    f"- Política de privacidade: {SITE}/privacidade/\n- Novidades (o que mudou em cada versão): {SITE}/novidades/\n- Google Play: {PLAY}\n- Código e releases (APK): {GITHUB}\n"
    f"- Vídeo completo no YouTube (não listado): pt {YOUTUBE['pt']}, en {YOUTUBE['en']}, es {YOUTUBE['es']}\n"
)
ROBOTS = f"User-agent: *\nAllow: /\nDisallow: /baixar/\n\nSitemap: {SITE}/sitemap.xml\n"
URL_SITEMAP = "  <url>\n    <loc>{site}{path}</loc>\n    <lastmod>{data}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{prio}</priority>\n  </url>\n"


def escrever(caminho, conteudo):
    destino = RAIZ / caminho.lstrip("/")
    if destino.suffix != ".html":
        destino = destino / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(conteudo, encoding="utf-8")


def escrever_paginas():
    for lang, (home, politica) in CAMINHOS.items():
        escrever(home, pagina_inicial(lang))
        escrever(politica, pagina_politica(lang))
        escrever(CAMINHOS_NOVIDADES[lang][1], pagina_novidades(lang))
        escrever(home + "404.html", pagina_nao_encontrada(lang))


def sitemap():
    urls = []
    for lang, (home, politica) in CAMINHOS.items():
        urls.append((home, "1.0" if lang == "pt" else "0.8", ATUALIZADO))
        urls.append((politica, "0.5", ATUALIZADO))
        urls.append((CAMINHOS_NOVIDADES[lang][1], "0.6", VERSOES[0]["data"]))  # a data da versão mais recente
    cabeca = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    corpo = "".join(URL_SITEMAP.format(site=SITE, path=path, data=data, prio=prio) for path, prio, data in urls)
    return cabeca + corpo + "</urlset>\n"


def escrever_auxiliares():
    (RAIZ / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (RAIZ / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    (RAIZ / "llms.txt").write_text(LLMS, encoding="utf-8")
