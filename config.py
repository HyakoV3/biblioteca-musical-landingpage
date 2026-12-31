"""Constantes do site: endereços, datas e os caminhos de cada idioma."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SITE = "https://bibliotecamusical.app"
EMAIL = "contato@bibliotecamusical.app"
ATUALIZADO = "2026-12-08"
GITHUB = "https://github.com/HyakoV3/biblioteca-musical"
RELEASES = GITHUB + "/releases"
CONTRIBUIR = GITHUB + "/blob/main/CONTRIBUTING.md"
SPONSORS = "https://github.com/sponsors/HyakoV3"
PATROCINIO = False  # False tira o botão de dinheiro (Sponsors) do bloco Apoie e o link do rodapé
# Enquanto o app não está liberado ao público (na Google Play), a seção "Como instalar" e os botões "Baixar" que levam a ela ficam fora das páginas.
# True quando o app estiver na loja: o botão principal leva à Google Play (PLAY) e o APK do GitHub fica como opção secundária.
INSTALACAO_LIBERADA = True
PLAY = "https://play.google.com/store/apps/details?id=app.bibliotecamusical"
# Vídeo completo (não listado) no YouTube, um por idioma: só um link de texto, sem iframe nem script (nada do YouTube carrega até a pessoa clicar).
YOUTUBE = {
    "pt": "https://youtu.be/yKzonZAxCYc",
    "en": "https://youtu.be/5gf-RfCY9JE",
    "es": "https://youtu.be/POScnrKv1AI",
}
BAIXAR_PLAY = "/baixar/play"  # o nginx redireciona para a Google Play (o clique aparece no log, sem JavaScript de análise)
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
# (idioma) -> (caminho da página inicial, caminho da página Novidades)
CAMINHOS_NOVIDADES = {
    "pt": ("/", "/novidades/"),
    "en": ("/en/", "/en/whats-new/"),
    "es": ("/es/", "/es/novedades/"),
}

POR_PAGINA = 10  # versões por página na Novidades (a página 1 tem as mais novas)


def caminho_novidades(lang, pagina=1):
    """O endereço da página `pagina` da Novidades: a 1 é a base (/novidades/); as outras, base + número (/novidades/2/)."""
    base = CAMINHOS_NOVIDADES[lang][1]
    return base if pagina == 1 else f"{base}{pagina}/"
