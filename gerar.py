#!/usr/bin/env python3
"""Gera as 12 páginas do site (início, política de privacidade, novidades e 404 em pt-BR, en e es).

Uso:  python3 gerar.py          # reescreve index.html, en/, es/, privacidade/, novidades/, 404.html, sitemap.xml, robots.txt e llms.txt
O HTML gerado fica versionado (o deploy não tem build: o Dockerfile só copia os arquivos para o nginx).

Os textos ficam em i18n/pt.py (referência), i18n/en.py e i18n/es.py, com as mesmas chaves nos três (python3 verificar_traducoes.py
confere); as novidades por versão ficam em novidades_dados.py (à mão) e novidades_tecnico.py (gerado por importar_changelog.py). Para mudar um texto, edite as três e rode o gerar.py. Sem dependências além do Python 3.

O código está repartido em módulos na raiz: config (constantes), textos (i18n), svgs (ícones), midia (assets), layout (cabeçalho, topo e
rodapé), secoes (carrossel e vídeo), paginas (corpo das páginas) e saidas (gravação dos arquivos).
"""
from paginas import conferir_icones
from saidas import escrever_auxiliares, escrever_paginas


def main():
    conferir_icones()
    escrever_paginas()
    escrever_auxiliares()
    print("gerado: 12 páginas, sitemap.xml, robots.txt e llms.txt")


if __name__ == "__main__":
    main()
