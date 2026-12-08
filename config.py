"""Constantes do site: endereços, datas e os caminhos de cada idioma."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SITE = "https://bibliotecamusical.app"
EMAIL = "contato@bibliotecamusical.app"
ATUALIZADO = "2026-12-08"
GITHUB = "https://github.com/HyakoV3/biblioteca-musical"
RELEASES = GITHUB + "/releases"
# Enquanto o app não está liberado ao público, a seção "Como instalar", os botões "Baixar" que levam a ela e a nota "Em breve na Google Play" ficam fora das páginas.
# Mude para True quando for liberar: os textos (home.baixar_*, home.passo.*, home.fonte_*, home.nota_play) continuam nos i18n.
INSTALACAO_LIBERADA = False
BAIXAR = "/baixar/github"  # o nginx redireciona para os releases (o clique aparece no log, sem JavaScript de análise)

IDIOMAS = ("pt", "en", "es")
# (idioma) -> caminho da página inicial e da política
CAMINHOS = {
    "pt": ("/", "/privacidade/"),
    "en": ("/en/", "/en/privacy/"),
    "es": ("/es/", "/es/privacidad/"),
}
LANG_HTML = {"pt": "pt-BR", "en": "en", "es": "es"}
OG_LOCALE = {"pt": "pt_BR", "en": "en_US", "es": "es_419"}
