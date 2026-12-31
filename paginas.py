"""O corpo das páginas: a inicial e a política de privacidade."""
from html import escape

from config import BAIXAR, BAIXAR_PLAY, CAMINHOS, CAMINHOS_NOVIDADES, CONTRIBUIR, IDIOMAS, INSTALACAO_LIBERADA, PATROCINIO, SPONSORS
from layout import Pagina, cabecalho, rodape, topo
from midia import midia_capturas, midia_video
from secoes import secao_capturas, secao_video
from svgs import ICONES_RECURSOS, SUBSET, icone
from textos import DIC, contar, numerados, preencher, tr

CARTAO = '''        <article class="card">
          <span class="card-icone">{icone}</span>
          <h3>[[home.rec.{i}.titulo]]</h3>
          <p>[[home.rec.{i}.texto]]</p>
        </article>'''

CTA_BAIXAR = '''        <a class="btn primary" href="{home}#baixar">[[home.cta_baixar]]</a>
'''

SECAO_BAIXAR = '''    <section id="baixar" class="section">
      <h2>[[home.baixar_titulo]]</h2>
      <ol class="steps">
{passos}
      </ol>
      <div class="cta">
        <a class="selo-play" href="{baixar_play}"><img src="/assets/selos/google-play-{lang}.png" alt="[[home.baixar_play]]" width="188" height="56"></a>
        <a class="btn" href="{baixar}">{icone_github}[[home.baixar_btn]]</a>
      </div>
      <details class="aviso-fonte">
        <summary>[[home.fonte_titulo]]</summary>
        <p>[[home.fonte_texto]]</p>
        <p>[[home.fonte_backup]]</p>
      </details>
    </section>
'''

HOME = '''  <main>
    <section class="hero">
      <img src="/assets/logo-512.png" alt="[[site.nome]]" class="hero-mark" width="180" height="180">
      <h1>[[home.h1]]</h1>
      <p class="hero-sub">[[home.sub]]</p>
      <div class="cta">
{cta_baixar}        <a class="btn" href="{privacidade}">[[home.cta_privacidade]]</a>
      </div>
      <ul class="provas">
{provas}
      </ul>
    </section>

{capturas}{video}    <section id="recursos" class="section">
      <h2>[[home.rec_titulo]]</h2>
      <div class="grid">
{cards}
      </div>
    </section>

    <section class="section">
      <h2>[[home.priv_titulo]]</h2>
      <p class="hero-sub centro">[[home.priv_texto]]</p>
      <div class="cta"><a class="btn" href="{privacidade}">[[home.priv_link]]</a></div>
    </section>

{secao_baixar}{apoio}  </main>

'''

APOIO = '''    <section id="apoio" class="section">
      <h2>[[{titulo}]]</h2>
      <p class="hero-sub centro">[[{texto}]]</p>
      <div class="cta">
{botoes}      </div>
    </section>
'''

BOTAO_SPONSORS = '''        <a class="btn primary" href="{sponsors}" rel="noopener">[[home.apoio_dinheiro]]</a>
'''
BOTAO_CODIGO = '''        <a class="btn{primario}" href="{contribuir}" rel="noopener">[[home.apoio_codigo]]</a>
'''

POLITICA = '''  <main>
    <article class="prose">
      <p><a href="{home}">[[site.voltar]]</a></p>
      <h1>[[politica.titulo]]</h1>
      <p class="meta">[[politica.meta]]</p>
{blocos}
    </article>
  </main>

'''


NAO_ENCONTRADA = '''  <main>
    <section class="hero">
      <h1>[[nf.h1]]</h1>
      <p class="hero-sub">[[nf.texto]]</p>
      <div class="cta">
        <a class="btn primary" href="{home}">[[nf.inicio]]</a>
        <a class="btn" href="{novidades}">[[site.nav_novidades]]</a>
      </div>
    </section>
  </main>

'''


def conferir_icones():
    """Confere cedo (com mensagem clara) que há um ícone para cada cartão e que todos estão no subset."""
    if contar("home.rec.{}.titulo") != len(ICONES_RECURSOS):
        raise SystemExit("ICONES_RECURSOS precisa ter um ícone para cada cartão home.rec.N")
    for nome in ICONES_RECURSOS:
        if nome not in SUBSET["lucide"]["icons"]:
            raise SystemExit(f"o ícone lucide:{nome} não está em icones/subset.json (rode icones/atualizar_subset.py)")


def _cartoes():
    return "\n".join(
        CARTAO.format(icone=icone("lucide", ICONES_RECURSOS[i - 1], "icone"), i=i)
        for i in range(1, contar("home.rec.{}.titulo") + 1)
    )


def _itens(lang, prefixo):
    return "\n".join(f"        <li>{escape(p)}</li>" for p in numerados(lang, prefixo))


def _apoio():
    """O bloco Apoie: contribuir com código e, com PATROCINIO ligado, doar pelo GitHub Sponsors (o texto muda junto)."""
    botoes = (BOTAO_SPONSORS.format(sponsors=SPONSORS) if PATROCINIO else "") + BOTAO_CODIGO.format(contribuir=CONTRIBUIR, primario="" if PATROCINIO else " primary")
    sufixo = "_dinheiro" if PATROCINIO else ""
    return APOIO.format(titulo=f"home.apoio_titulo{sufixo}", texto=f"home.apoio_texto{sufixo}", botoes=botoes)


def pagina_inicial(lang):
    home, privacidade = CAMINHOS[lang]
    outras = {l: CAMINHOS[l][0] for l in CAMINHOS}
    corpo = HOME.format(
        home=home, privacidade=privacidade, baixar=BAIXAR, cards=_cartoes(),
        provas=_itens(lang, "home.prova"),
        cta_baixar=CTA_BAIXAR.format(home=home) if INSTALACAO_LIBERADA else "",
        secao_baixar=SECAO_BAIXAR.format(baixar=BAIXAR, baixar_play=BAIXAR_PLAY, lang=lang, passos=_itens(lang, "home.passo"), icone_github=icone("simple-icons", "github", "icone icone-btn")) if INSTALACAO_LIBERADA else "",
        apoio=_apoio(), capturas=secao_capturas(lang), video=secao_video(lang),
    )
    pagina = Pagina(lang, "home", "site.titulo", "site.descricao", home, outras)
    com_video, com_carrossel = bool(midia_video(lang)), bool(midia_capturas(lang))
    return cabecalho(pagina) + topo(lang, outras, home) + preencher(lang, corpo) + rodape(lang, com_video, com_carrossel)


def blocos_da_secao(lang, n):
    """Os blocos de uma seção da política, na ordem: parágrafo (politica.N.b.M) ou lista (politica.N.b.M.li.K)."""
    saida, m = [], 1
    while f"politica.{n}.b.{m}" in DIC["pt"] or f"politica.{n}.b.{m}.li.1" in DIC["pt"]:
        saida.append(_bloco(lang, n, m))
        m += 1
    return saida


def _bloco(lang, n, m):
    """Uma lista (se existir politica.N.b.M.li.1) ou um parágrafo."""
    if f"politica.{n}.b.{m}.li.1" not in DIC["pt"]:
        return f"      <p>{tr(lang, f'politica.{n}.b.{m}')}</p>"
    itens = numerados(lang, f"politica.{n}.b.{m}.li")
    return "      <ul>\n" + "\n".join(f"        <li>{li}</li>" for li in itens) + "\n      </ul>"


def _secoes_politica(lang):
    return "\n".join(
        f"      <h2>{escape(tr(lang, f'politica.{n}.titulo'))}</h2>\n" + "\n".join(blocos_da_secao(lang, n))
        for n in range(1, contar("politica.{}.titulo") + 1)
    )


def pagina_politica(lang):
    home, politica = CAMINHOS[lang]
    outras = {l: CAMINHOS[l][1] for l in CAMINHOS}
    pagina = Pagina(lang, "politica", "politica.titulo_pag", "politica.descricao", politica, outras)
    corpo = preencher(lang, POLITICA.format(home=home, blocos=_secoes_politica(lang)))
    return cabecalho(pagina) + topo(lang, outras, home) + corpo + rodape(lang)


def pagina_nao_encontrada(lang):
    """A página 404 (o nginx escolhe o idioma pelo prefixo do endereço, ver nginx.conf). Sem canonical nem hreflang, com noindex; o seletor de idioma leva ao início."""
    home = CAMINHOS[lang][0]
    outras = {l: CAMINHOS[l][0] for l in CAMINHOS}
    corpo = preencher(lang, NAO_ENCONTRADA).format(home=home, novidades=CAMINHOS_NOVIDADES[lang][1])
    pagina = Pagina(lang, "404", "nf.titulo_pag", "nf.texto", home, outras)
    return cabecalho(pagina) + topo(lang, outras, home) + corpo + rodape(lang)
