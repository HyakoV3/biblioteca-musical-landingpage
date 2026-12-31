# Handoff: página "Novidades" (o que mudou em cada versão)

Feita em 2026-12-29 na `biblioteca-musical-landingpage` (PR #51, `6cf9dd3`, no ar em `/novidades/`, `/en/whats-new/` e `/es/novedades/`). Este documento existe para levar a mesma página a outros sites estáticos (SignWorkHub, Quetzalcóatl, Nicska e quem mais vier) sem refazer as decisões.

## A ideia em duas camadas

Inspirada no "Diário" do `gr3valparaiso` (`release-notes.html`, gerado do `git log`), mas adaptada a um site **público**: o diário do gr3 é interno (atrás de login) e cita cliente e bug real; numa landing, `git log` bruto não diz nada a quem usa o app.

1. **Primeira camada (sempre visível), escrita à mão:** por versão, a data, um quadro **Resumo** (TL;DR de uma ou duas frases) e a lista do que mudou **em linguagem de quem usa o produto**. É curadoria: nada de refactor, dependência, teste ou nome interno.
2. **Segunda camada (recolhida, `<details>` "Detalhes técnicos"):** vem do `CHANGELOG.md` do projeto por um importador, agrupada por seção (Código, Conteúdo, Documentação, Dependências, Migração...), com cada `#123` virando link para a PR. Fica em português; a página avisa isso numa nota dentro do bloco.

Por que duas camadas: quem só quer saber das novidades lê a primeira e para; quem acompanha o desenvolvimento abre a segunda. É o desenho mais próximo do gr3 sem expor o que não deve ser público.

## O que existe na landing (arquivos)

| Arquivo | Papel |
|---|---|
| `novidades_dados.py` | `VERSOES`: uma entrada por versão (`versao`, `data`, `tldr{pt,en,es}`, `itens{pt,en,es}`), da mais nova para a mais antiga. É onde se escreve à mão |
| `importar_changelog.py` | lê o `CHANGELOG.md` do app e grava `novidades_tecnico.py` (só as seções técnicas das versões que estão em `VERSOES`; avisa no stderr quando falta versão) |
| `novidades_tecnico.py` | gerado, não editar à mão |
| `novidades.py` | monta o HTML (resumo, lista, `<details>`), data por extenso em cada idioma, links das PRs |
| `config.py` | `CAMINHOS_NOVIDADES` (um caminho por idioma) |
| `layout.py` | link "Novidades" no topo |
| `saidas.py` | grava as 3 páginas, entra no `sitemap.xml` (com a data da versão mais recente) e no `llms.txt` |
| `i18n/*.py` | 8 chaves `novidades.*` e `site.nav_novidades` nos 3 idiomas |
| `css/style.css` | bloco `.novidades` (quadro do resumo, `<details>`), mais o `flex-wrap` do menu estreito |
| `Dockerfile` | `COPY novidades/ ...` (sem isso a imagem responde 404) |
| `.github/workflows/ci.yml` | as 3 URLs novas na checagem da imagem do nginx |

Fluxo a cada versão (já no README da landing): acrescentar a versão no topo de `VERSOES`, `python3 importar_changelog.py <CHANGELOG.md do app>`, `python3 gerar.py`, PR.

## Como levar para outro projeto

1. **Veja se o site é gerado ou escrito à mão.** Na landing do BibliotecaMusical há um gerador Python (`gerar.py`) com textos em `i18n/`. Se o site do projeto também é gerado, copie `novidades.py`, `novidades_dados.py`, `importar_changelog.py` e adapte. Se é HTML escrito à mão (`qtzl-landing`, `swh-landing`), o mais barato é um gerador pequeno só para esta página, que escreve um `novidades/index.html` reaproveitando o `<head>`, o topo e o rodapé do site.
2. **Adapte o importador ao formato do CHANGELOG do projeto.** O do BibliotecaMusical e o do Nicska têm `## [1.3.6] (data)`, `### Mudanças` e `#### Novidades/Correções/Código/...`. O do SignWorkHub é release-please (`## [0.19.0](link) (data)`, `### Features`, itens com `**escopo:**` e links de PR em Markdown). O do Quetzalcóatl é git-chglog (`## [v0.2.0](link)`, `### Feat`, `### Docs`). Só o `ler()` do importador muda.
3. **Escolha o que é primeira camada** para aquele público (em SignWorkHub são administradores; em Quetzalcóatl são quem integra formulário; em Nicska, atiradores).
4. **Idiomas:** só os que o site já tem. Se o site é só em português, a página é só em português e some a parte de tradução (o `lang="pt-BR"` do bloco técnico deixa de ser necessário).
5. **Rodar o CI/checagens do projeto** (links internos, imagem do nginx) e ver no navegador, no celular e nos dois temas.

## Armadilhas já pagas (não repetir)

- **Dockerfile com `COPY` por pasta:** pasta nova precisa de `COPY` própria, senão o site no ar dá 404 (foi o que derrubou o primeiro CI da PR #51). Acrescente também as URLs novas à checagem do CI.
- **Preencher os moldes antes dos dados:** o `preencher()` troca `[[chave]]` por texto; se rodar depois de inserir o CHANGELOG, um `[[x]]` dentro de um item vira chave (KeyError ou troca silenciosa). Faça `preencher(lang, MOLDE).format(...)`.
- **Versão sem número no CHANGELOG** (`## [Unreleased]`): todo `## ` encerra a versão atual, senão os itens vazam para a versão anterior.
- **Bloco "Code Quality" / Tezcat do CHANGELOG** não é mudança: só aceitar `####` dentro de `### Mudanças`.
- **`#123` virando link:** exigir que não haja caractere de palavra antes do `#` (`C#7` não é PR).
- **Seção técnica vazia** não pode renderizar `<details>` só com a nota: checar `any(itens ...)`.
- **Sitemap:** a `lastmod` das Novidades é a data da versão mais recente, não a data da política.
- **Menu do topo no celular:** um link a mais estoura a largura a 320 px; `flex-wrap` e alvo de 44 px no bloco de 520 px.
- **Chrome não recarrega só com troca de `#`:** para ver a página nova, navegue para outra URL (por exemplo `?v=2`).
- **Shell zsh:** não use `path` como nome de variável (é amarrada ao `PATH`; o `gh` some) e não use `pkill -f` com o nome do processo na mesma linha (mata o próprio shell).

## Decisões em aberto (cada projeto resolve a sua)

- Começar em qual versão (no BibliotecaMusical, na 1.3.5: as de teste fechado 1.3.3 e 1.3.4 não entram).
- A página nasce pública ou só depois de o produto estar liberado?
- Os itens técnicos citam coisas internas (ex.: "I-72")? Revisar antes de publicar.
- Traduzir os itens técnicos? No BibliotecaMusical ficou só em português, com aviso.

## Verificação mínima antes de publicar

`python3 verificar_traducoes.py` (se houver i18n), `python3 gerar.py` sem diff inesperado, links internos ok, imagem do nginx responde 200 nas URLs novas, resumo e itens em cada idioma lidos por uma pessoa.
