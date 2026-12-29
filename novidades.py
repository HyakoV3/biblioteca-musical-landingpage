"""A página Novidades (o que mudou em cada versão), gerada de novidades_dados.py nos três idiomas."""
import re
from datetime import date
from html import escape

from config import CAMINHOS_NOVIDADES, GITHUB, RELEASES
from layout import Pagina, cabecalho, rodape, topo
from novidades_dados import VERSOES
from novidades_tecnico import TECNICO
from textos import preencher, tr

PAGINA = '''  <main>
    <article class="prose novidades">
      <p><a href="{home}">[[site.voltar]]</a></p>
      <h1>[[novidades.h1]]</h1>
      <p class="meta">[[novidades.sub]]</p>
{versoes}
      <p class="note"><a href="{releases}">[[novidades.todas]]</a></p>
    </article>
  </main>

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


def pagina_novidades(lang):
    home = CAMINHOS_NOVIDADES[lang][0]
    outras = {l: CAMINHOS_NOVIDADES[l][1] for l in CAMINHOS_NOVIDADES}
    # Os moldes são preenchidos (chaves [[...]]) ANTES de receber os dados: um "[[x]]" vindo do CHANGELOG não pode virar chave de texto.
    corpo = preencher(lang, PAGINA).format(home=home, releases=RELEASES, versoes="\n".join(_versao(lang, v) for v in VERSOES))
    pagina = Pagina(lang, "novidades", "novidades.titulo_pag", "novidades.descricao", outras[lang], outras)
    return cabecalho(pagina) + topo(lang, outras, home) + corpo + rodape(lang)
