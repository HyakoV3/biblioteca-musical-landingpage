"""O molde de uma entrada da página Novidades: cada texto vem como uma trinca (pt, en, es), para os três idiomas nunca saírem com quantidades diferentes."""
IDIOMAS = ("pt", "en", "es")


def versao(numero, data, tldr, itens):
    """`tldr` é uma trinca (pt, en, es); `itens`, uma lista de trincas. Devolve a entrada no formato de VERSOES."""
    return {
        "versao": numero,
        "data": data,
        "tldr": dict(zip(IDIOMAS, tldr)),
        "itens": {lang: [item[i] for item in itens] for i, lang in enumerate(IDIOMAS)},
    }
