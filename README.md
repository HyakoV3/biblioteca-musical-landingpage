# biblioteca-musical-landingpage

Landing page do app [Biblioteca Musical](https://github.com/HyakoV3/biblioteca-musical), em **https://bibliotecamusical.app**: apresentação do app e **política de privacidade** (URL exigida pela Google Play), em pt-BR, en e es.

Site estático (HTML, CSS e JS puros) servido por nginx. O HTML é **gerado** por `gerar.py` a partir dos textos e fica versionado: o deploy não tem build.

## Começando

```bash
python3 gerar.py                 # reescreve as páginas (a Novidades vem paginada, 10 versões por página), o sitemap, o robots e o llms.txt
python3 -m http.server 8080      # abrir http://localhost:8080
# com o nginx de verdade (necessário para /baixar/github, que é um redirecionamento do nginx):
docker build -t bibliotecamusical-landing . && docker run --rm -p 8080:80 bibliotecamusical-landing
```

Só precisa de Python 3 (sem dependências). Mídia e ícones têm ferramentas próprias: veja [docs/midia.md](docs/midia.md).

## Editar o conteúdo

Os textos ficam em `i18n/pt.py` (referência), `en.py` e `es.py`, com as **mesmas chaves e os mesmos `{parâmetros}`** nos três.

```bash
# 1. edite os textos nos três idiomas
python3 verificar_traducoes.py   # confere chaves, parâmetros e textos vazios
python3 gerar.py                 # regenera o HTML
# 2. commite o HTML gerado junto: o CI roda o gerar.py e falha se as páginas versionadas não baterem
```

**Novidades por versão** (`/novidades/`, `/en/whats-new/`, `/es/novedades/`; **todas** as versões do CHANGELOG, paginadas de 10 em 10 — `POR_PAGINA` em `config.py` —, com o sumário das versões da página no topo e a paginação no topo e no fim; as páginas 2 em diante ficam em `/novidades/2/` etc., e o gerador apaga as que sobram). Duas camadas: o resumo e a lista em linguagem simples ficam à mão em `novidades_dados.py` (um texto por idioma); os "Detalhes técnicos" (accordion recolhido) vêm do `CHANGELOG.md` do app. A cada versão nova:

```bash
# 1. acrescente a versão no topo de VERSOES em novidades_dados.py com `versao(...)` (tldr e itens em trincas pt, en, es; os itens técnicos internos, como pesquisa de direitos, o importador deixa de fora)
python3 importar_changelog.py ../BibliotecaMusical/CHANGELOG.md   # grava novidades_tecnico.py (itens técnicos, em português)
python3 verificar_novidades.py                                     # mesma quantidade de itens nos 3 idiomas, ordem e datas
python3 gerar.py
```

**A política de privacidade precisa continuar verdadeira.** Se o app passar a coletar ou enviar qualquer dado, ou a pedir outra permissão, atualize a política (e `ATUALIZADO` em `config.py`) **antes** de lançar a versão. Os fatos vêm do `AndroidManifest.xml` e de `src-tauri/capabilities/default.json` do repositório do app.

**Instalação escondida.** Enquanto o app não está liberado, `INSTALACAO_LIBERADA = False` em `config.py` esconde a seção "Como instalar", os botões "Baixar" e a nota da Google Play (também no `llms.txt` e no JSON-LD). Para liberar: mude para `True` e rode `python3 gerar.py`.

**Adicionar um idioma:** copie `i18n/pt.py` para `i18n/<codigo>.py`, traduza só os valores, registre o código em `IDIOMAS`, `CAMINHOS`, `LANG_HTML` e `OG_LOCALE` do `config.py` e rode `python3 gerar.py`.

O site **não redireciona sozinho** por idioma (o Google desaconselha): se o idioma do aparelho difere do da página, aparece um aviso que a pessoa aceita ou fecha. A escolha fica salva no navegador (`bm:lang`, `bm:lang-aviso`); o tema, em `bm:theme` (claro e escuro, padrão escuro).

## Estrutura

```
gerar.py                  ponto de entrada do gerador (só chama o main)
config.py textos.py svgs.py midia.py layout.py secoes.py paginas.py novidades.py saidas.py
                          módulos do gerador: constantes, i18n, ícones, mídia, moldura, carrossel/vídeo, páginas e arquivos de saída
i18n/                     textos por idioma (pt, en, es)
novidades_dados.py        as versões (resumo e lista, à mão); novidades_tecnico.py vem do importar_changelog.py
index.html, en/, es/, privacidade/, ...   páginas geradas (não edite à mão)
robots.txt, sitemap.xml, llms.txt         gerados também
css/, js/                 estilo, tema, carrossel, vídeo e aviso de idioma
assets/                   logo, og:image por idioma e mídias com hash no nome
preparar_midia.py         converte capturas e vídeo para assets/
icones/                   subset do Iconify (sem CDN) e o script que o atualiza
nginx.conf, seguranca.conf, Dockerfile, docker-compose.yml   servidor e cabeçalhos de segurança
docs/                     roadmaps e detalhes de mídia
```

## Qualidade e CI

O CI (`.github/workflows/ci.yml`) confere as traduções, se as páginas versionadas batem com o `gerar.py`, os links internos, o `docker-compose.yml` e se a imagem do nginx sobe e responde. A `main` é protegida: só entra por PR, com o check do site verde e as conversas resolvidas. Cada PR é revisada pelo vandame-bot (`claude-code-review.yml`); o workflow manual `Vandame manual` testa os tokens e revisa o projeto inteiro. O código do gerador segue o perfil `standard` do Tezcat sem violações.

## Deploy

Imagem do `Dockerfile` (nginx) publicada pelo Dokploy a partir deste repositório. O **deploy é automático**: um webhook do GitHub (evento `push`) avisa o Dokploy a cada push. O endereço do webhook tem um token e fica só na configuração do webhook, **nunca neste repositório** (público); se um merge não publicar, veja *Settings → Webhooks*. O `docker-compose.yml` é o ponto de entrada (um serviço `nginx`, porta 80).

- Domínios: `bibliotecamusical.app` e `www` (o `nginx.conf` redireciona o `www` para o raiz), com TLS válido. O `.app` é **HSTS preloaded**: só abre por HTTPS, então confira o certificado antes de divulgar.
- Validar: `curl -sI https://bibliotecamusical.app/` (200) e `curl -sI https://www.bibliotecamusical.app/` (301 para o raiz).
- Os detalhes da infraestrutura (onde roda, DNS, acessos) não ficam aqui.

## Roadmap e contato

O que foi feito, o que falta e as ideias: [implementadas](docs/roadmap-implementadas.md), [pendências](docs/roadmap-pendencias.md) e [ideias](docs/roadmap-ideas.md) (o que foi superado vai para `docs/archive/`).

Contato público: `contato@bibliotecamusical.app` (política e rodapé); a caixa precisa existir para receber e responder.
