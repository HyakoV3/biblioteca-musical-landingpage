"""Os textos de cada idioma (i18n/<codigo>.py) e as funções para usá-los nos moldes de HTML."""
import importlib
import re
from html import escape

from config import EMAIL, IDIOMAS


def carregar():
    """Os textos de cada idioma (i18n/<codigo>.py). O português é a referência; verificar_traducoes.py confere as chaves."""
    return {l: importlib.import_module(f"i18n.{l}").TEXTOS for l in IDIOMAS}


DIC = carregar()
_TOKEN = re.compile(r"\[\[([\w.-]+)\]\]")


def tr(lang, chave, **params):
    """Texto de uma chave no idioma, com os {parametros} preenchidos (o e-mail de contato sempre vai como {email})."""
    texto = DIC[lang][chave]
    for nome, valor in {"email": EMAIL, **params}.items():
        texto = texto.replace("{" + nome + "}", str(valor))
    return texto


def tx(lang, chave, **params):
    """O texto da chave já escapado para HTML."""
    return escape(tr(lang, chave, **params))


def preencher(lang, molde):
    """Troca cada [[chave]] do molde pelo texto escapado da chave no idioma."""
    return _TOKEN.sub(lambda m: tx(lang, m.group(1)), molde)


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
