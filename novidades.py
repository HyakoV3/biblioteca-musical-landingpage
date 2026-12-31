"""A página Novidades (o que mudou em cada versão), gerada de novidades_dados.py nos três idiomas."""
import re
from datetime import date
from html import escape

from config import CAMINHOS_NOVIDADES, GITHUB, POR_PAGINA, RELEASES, caminho_novidades
from layout import Pagina, cabecalho, rodape, topo
from novidades_dados import VERSOES
from novidades_tecnico import TECNICO
from textos import preencher, tr, tx

PAGINA = '''  <main>
    <article class="prose novidades">
      <p><a href="{home}">[[site.voltar]]</a></p>
      <h1>[[novidades.h1]]</h1>
      <p class="meta">[[novidades.sub]] {posicao}</p>
{sumario}{paginacao}{versoes}
{paginacao}      <p class="note"><a href="{releases}">[[novidades.todas]]</a></p>
    </article>
  </main>

'''

SUMARIO = '''      <nav class="sumario" aria-label="[[novidades.sumario]]">
        <p class="sumario-titulo">[[novidades.sumario]]</p>
        <ul>
{links}
        </ul>
      </nav>
'''

PAGINACAO = '''      <nav class="paginacao" aria-label="[[novidades.paginacao]]">
{anterior}        <ul>
{numeros}
        </ul>
{proxima}      </nav>
'''

VERSAO = '''      <section class="versao" id="v{id}">
        <header class="versao-cab">
          <h2>[[novidades.versao]] {versao}</h2>
          <time datetime="{iso}">{data}</time>
        </header>
        <div class="tldr">
          <span class="tldr-rotulo">[[novidades.resumo]]</span>
          <p>{tldr}</p>
        </div>
        <ul class="versao-itens">
{itens}
        </ul>
{tecnico}      </section>'''

TECNICO_BLOCO = '''        <details class="tecnico">
          <summary>[[novidades.tecnico]]</summary>
          <p class="tecnico-nota">[[novidades.tecnico_nota]]</p>
{grupos}
        </details>
'''

GRUPO = '''          <h3>{titulo}</h3>
          <ul lang="pt-BR">
{itens}
          </ul>'''

# Nome de cada seção técnica do CHANGELOG (em português) nos três idiomas; seção desconhecida cai no nome original.
SECOES = {
    "Código": {"en": "Code", "es": "Código"},
    "Conteúdo": {"en": "Content", "es": "Contenido"},
    "Documentação": {"en": "Documentation", "es": "Documentación"},
    "Dependências": {"en": "Dependencies", "es": "Dependencias"},
    "Migração": {"en": "Migration", "es": "Migración"},
    "Testes": {"en": "Tests", "es": "Pruebas"},
    "Manutenção": {"en": "Maintenance", "es": "Mantenimiento"},
    "Automação": {"en": "Automation", "es": "Automatización"},
    "Desempenho": {"en": "Performance", "es": "Rendimiento"},
    "Outras mudanças": {"en": "Other changes", "es": "Otros cambios"},
}
PR = re.compile(r"(?<![\w&])#(\d+)\b")

MESES = {
    "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
}


def data_por_extenso(lang, iso):
    d = date.fromisoformat(iso)
    mes = MESES[lang][d.month - 1]
    return {"pt": f"{d.day} de {mes} de {d.year}", "en": f"{mes} {d.day}, {d.year}", "es": f"{d.day} de {mes} de {d.year}"}[lang]


def _item_tecnico(texto):
    """O texto escapado, com cada #123 virando link para a PR no GitHub."""
    return PR.sub(lambda m: f'<a href="{GITHUB}/pull/{m.group(1)}">#{m.group(1)}</a>', escape(texto))


def _tecnico(lang, versao):
    secoes = TECNICO.get(versao, [])
    if not any(itens for _, itens in secoes):
        return ""
    grupos = "\n".join(
        GRUPO.format(titulo=escape(SECOES.get(nome, {}).get(lang, nome)), itens="\n".join(f"            <li>{_item_tecnico(i)}</li>" for i in itens))
        for nome, itens in secoes if itens
    )
    return preencher(lang, TECNICO_BLOCO).format(grupos=grupos)


def _versao(lang, v):
    return preencher(lang, VERSAO).format(
        id=v["versao"].replace(".", "-"), versao=v["versao"], iso=v["data"], data=data_por_extenso(lang, v["data"]),
        tldr=escape(v["tldr"][lang]), itens="\n".join(f"          <li>{escape(i)}</li>" for i in v["itens"][lang]), tecnico=_tecnico(lang, v["versao"]),
    )


def total_de_paginas():
    return max(1, -(-len(VERSOES) // POR_PAGINA))  # ao menos uma página: a /novidades/ base sempre existe


def versoes_da_pagina(numero):
    return VERSOES[(numero - 1) * POR_PAGINA : numero * POR_PAGINA]


def _sumario(lang, versoes):
    links = "\n".join(f'          <li><a href="#v{v["versao"].replace(".", "-")}">{v["versao"]}</a></li>' for v in versoes)
    return preencher(lang, SUMARIO).format(links=links)


def _paginacao(lang, atual, total):
    """Mais novas, os números e mais antigas; vazio se só há uma página."""
    if total < 2:
        return ""
    numeros = "\n".join(
        f'          <li><a href="{caminho_novidades(lang, n)}"{" aria-current=" + chr(34) + "page" + chr(34) if n == atual else ""} '
        f'aria-label="{tx(lang, "novidades.pagina", n=n, total=total)}">{n}</a></li>'
        for n in range(1, total + 1)
    )
    anterior = f'        <a class="pag-seta" rel="prev" href="{caminho_novidades(lang, atual - 1)}">&larr; [[novidades.mais_novas]]</a>\n' if atual > 1 else ""
    proxima = f'        <a class="pag-seta" rel="next" href="{caminho_novidades(lang, atual + 1)}">[[novidades.mais_antigas]] &rarr;</a>\n' if atual < total else ""
    return preencher(lang, PAGINACAO).format(anterior=preencher(lang, anterior), numeros=numeros, proxima=preencher(lang, proxima))


def _com_pagina(texto, lang, numero, total):
    """Acrescenta "(página N de T)" ao título (antes do " | nome do site") ou à descrição, para as páginas 2 em diante terem textos próprios."""
    marca = tr(lang, "novidades.pagina", n=numero, total=total)
    if " | " in texto:
        titulo, site = texto.rsplit(" | ", 1)
        return f"{titulo} ({marca.lower()}) | {site}"
    return f"{texto} {marca}."


def pagina_novidades(lang, numero=1):
    total = total_de_paginas()
    home = CAMINHOS_NOVIDADES[lang][0]
    outras = {l: caminho_novidades(l, numero) for l in CAMINHOS_NOVIDADES}
    versoes = versoes_da_pagina(numero)
    posicao = tx(lang, "novidades.pagina", n=numero, total=total) + "." if total > 1 else ""
    # Os moldes são preenchidos (chaves [[...]]) ANTES de receber os dados: um "[[x]]" vindo do CHANGELOG não pode virar chave de texto.
    corpo = preencher(lang, PAGINA).format(
        home=home, releases=RELEASES, versoes="\n".join(_versao(lang, v) for v in versoes), posicao=posicao,
        sumario=_sumario(lang, versoes), paginacao=_paginacao(lang, numero, total),
    )
    pagina = Pagina(lang, "novidades", "novidades.titulo_pag", "novidades.descricao", outras[lang], outras)
    cab = cabecalho(pagina)
    if numero > 1:
        for chave in ("novidades.titulo_pag", "novidades.descricao"):
            base = preencher(lang, f"[[{chave}]]")
            cab = cab.replace(base, escape(_com_pagina(tr(lang, chave), lang, numero, total)))
    return cab + topo(lang, outras, home) + corpo + rodape(lang)
