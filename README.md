# biblioteca-musical-landingpage

Landing page do app [Biblioteca Musical](https://github.com/HyakoV3/biblioteca-musical), em **https://bibliotecamusical.app**: apresentação (a seção "Como instalar" fica escondida até o app ser liberado: `INSTALACAO_LIBERADA` em `config.py`) e a **política de privacidade** (URL exigida pela Google Play), em pt-BR, en e es.

Site estático (HTML, CSS e JS puros), servido por nginx, no mesmo molde do `qtzl-landing`. O tema (claro e escuro, padrão escuro) segue o padrão do `driit-site` e as cores vêm do próprio app.

## Estrutura

```
gerar.py                  gera as páginas a partir do texto (pt, en, es); o HTML gerado fica versionado
config.py, textos.py, svgs.py, midia.py, layout.py, secoes.py, paginas.py, saidas.py   módulos do gerador (o gerar.py só chama o main)
midia_conversao.py        comandos e nomes com hash do preparar_midia.py
index.html                início (pt-BR)        privacidade/index.html     política (pt-BR)
en/index.html             início (en)           en/privacy/index.html      política (en)
es/index.html             início (es)           es/privacidad/index.html   política (es)
css/style.css, js/theme.js, js/theme-init.js     estilo e toggle de tema (padrão escuro, chave bm:theme)
js/carousel.js, js/video.js, js/lang.js          carrossel de capturas, vídeo de demonstração e aviso de idioma
assets/                   ícone do app, og-image por idioma e as mídias (capturas/, video/), com hash no nome
preparar_midia.py         converte capturas e vídeo para assets/ (ver "Capturas e vídeo")
icones/                   subset.json (ícones do Iconify, sem CDN) e o script que o atualiza (ver "Ícones")
docs/                     roadmap-implementadas.md (sumário), roadmap-pendencias.md, roadmap-ideias.md e archive/
nginx.conf, Dockerfile    servidor (cabeçalhos de segurança, www vai para o domínio raiz)
robots.txt, sitemap.xml, llms.txt   gerados pelo gerar.py
```

## Editar o conteúdo

Os textos ficam em `i18n/pt.py`, `en.py` e `es.py` (as mesmas chaves nos três; `python3 verificar_traducoes.py` confere). Depois de mexer:

```bash
python3 gerar.py        # reescreve as 6 páginas, o sitemap, o robots e o llms.txt
```

O CI roda o `gerar.py` e falha se o HTML versionado não bate com o gerado: sempre commite as páginas junto do texto.

**A política de privacidade precisa continuar verdadeira.** Se o app passar a coletar ou enviar qualquer dado, ou a pedir outra permissão, atualize a política (e a data `ATUALIZADO`) **antes** de lançar a versão. Os fatos dela vêm do `AndroidManifest.xml` e de `src-tauri/capabilities/default.json` do repositório do app.

## Capturas e vídeo

As imagens e o vídeo vêm de uma pasta de trabalho (fora do repositório) e passam pelo `preparar_midia.py`, que gera WebP em 3 larguras (360, 540 e 720 px), o vídeo em WebM e MP4 leves e o poster, **com um hash do conteúdo no nome**. O nginx manda cache de 1 ano para eles (`immutable`); trocar uma imagem muda o nome, então ninguém fica com a antiga.

```bash
python3 preparar_midia.py /caminho/da/pasta/site   # capturas/<pt|en|es>/[claro/]*.png e video/demo-<idioma>[-claro].mp4
python3 gerar.py
```

O `gerar.py` monta sozinho o **carrossel de capturas** (clone do Carousel do PrimeVue v4, classes `p-carousel-*`: setas, indicadores, circular, autoplay de 4 s; `srcset` 360/540/720, **sem `loading="lazy"`** de propósito: as imagens dos dois temas baixam logo (WebP de 19 a 55 KB cada; por tema, as 6 somam ~90 KB em tela 1x e ~150 KB em 2x, e os dois temas juntos ~180 KB e ~300 KB), para a troca de tema e a volta do carrossel serem instantâneas; sem JavaScript vira uma faixa com rolagem horizontal) e a **seção do vídeo** quando os arquivos existem em `assets/`; sem os arquivos, essas seções não aparecem. O que faltar num idioma é completado com o do português. Os textos ficam em `home.cap.*`, `home.carrossel_*` e `home.video_*`. O carrossel (`js/carousel.js`) pausa com o mouse ou o foco dentro, com a aba oculta ou fora da tela, tem botão de pausa e **não gira sozinho com `prefers-reduced-motion`**. O vídeo (`js/video.js`) é mudo e em loop (`preload="auto"`: baixa na carga, ~185 a 230 KB por arquivo; só o do idioma da página. `display: none` não impede o download, então com os dois temas a carga de mídia soma cerca de 0,85 MB em tela 2x), só começa a tocar ao entrar na tela, também respeita `prefers-reduced-motion` e tem sempre um botão de pausa; sem JavaScript, fica com os controles do navegador.

**Tema claro e escuro:** cada captura e o vídeo aceitam uma versão clara (`capturas/<idioma>/claro/` e `demo-<idioma>-claro.mp4` na pasta de origem). O CSS mostra a versão do tema atual e, no vídeo, a troca continua do mesmo ponto. Sem as versões claras, o site mostra sempre as escuras. A imagem de compartilhamento (`og:image`) de cada idioma também sai do `preparar_midia.py`.

Precisa de `ffmpeg` (com libvpx-vp9 e libx264), `ffprobe`, `cwebp` e ImageMagick (`convert`, para a `og:image`). O tema claro é opcional. Só o pacote de exemplo (hinos de domínio público).

## Medir downloads sem rastreadores

Quando `INSTALACAO_LIBERADA` for `True`, o botão de download da seção "Como instalar" aponta para `/baixar/github`, que o nginx redireciona (302) para os releases. O clique aparece no log do nginx, e o GoAccess conta sem JavaScript de análise. O `/baixar/` está no `Disallow` do `robots.txt`.

## Rodar local

```bash
python3 -m http.server 8080      # abrir http://localhost:8080
# (o botão de download, /baixar/github, é um redirecionamento do nginx: só funciona com o nginx de verdade)
# ou, com o nginx de verdade:
docker build -t bibliotecamusical-landing . && docker run --rm -p 8080:80 bibliotecamusical-landing
```

## Deploy

Imagem do `Dockerfile` (nginx), publicada por uma plataforma de deploy (Dokploy) a partir deste repositório. O **deploy é automático**: um webhook do GitHub (evento `push`) avisa o Dokploy a cada push; o endereço do webhook tem um token e fica só na configuração do webhook, **nunca neste repositório** (público). Se um merge não publicar, veja as entregas em *Settings → Webhooks*. O `docker-compose.yml` é o ponto de entrada do deploy (um serviço `nginx`, porta 80); os labels do proxy e a rede ficam por conta da plataforma.

1. Domínios: `bibliotecamusical.app` e `www.bibliotecamusical.app`, com certificado TLS válido. O `.app` é **HSTS preloaded**: só abre por HTTPS, então confira o certificado antes de divulgar.
2. O `www` é redirecionado para o domínio raiz pelo próprio `nginx.conf`.
3. Validar: `curl -sI https://bibliotecamusical.app/` (200) e `curl -sI https://www.bibliotecamusical.app/` (301 para o raiz).

Os detalhes da infraestrutura (onde roda, DNS, acessos) **não ficam neste repositório**, que é público.

## Idiomas (i18n)

Mesmo padrão do app: um dicionário por idioma em `i18n/` (`pt.py` é a referência, `en.py` e `es.py`), chaves por área (`site.*`, `home.*`, `politica.*`) e parâmetros `{entre chaves}` preservados na tradução. `python3 verificar_traducoes.py` confere que os três têm as mesmas chaves e os mesmos parâmetros (o CI também). O site **não redireciona sozinho** (o Google desaconselha o redirecionamento automático por idioma): se o idioma do aparelho é um dos três e difere do da página, aparece um **aviso** que a pessoa aceita ou fecha; a escolha no seletor ou no aviso fica salva (`bm:lang`, e `bm:lang-aviso` quando fecha o aviso).

Para **adicionar um idioma**: copie `i18n/pt.py` para `i18n/<codigo>.py`, traduza só os valores, registre o código em `CAMINHOS`, `LANG_HTML` e `OG_LOCALE` do `gerar.py` e rode `python3 gerar.py`.

## Ícones

Os ícones (um por cartão de recurso, mais o logo do GitHub no botão de download e no rodapé) vêm do [Iconify](https://iconify.design), mas **sem CDN**: o `icones/subset.json` (formato Iconify, só com os 7 ícones usados) está versionado e o `gerar.py` o lê e embute cada ícone como `<svg>` inline. A página não faz nenhuma requisição externa por causa deles, o que mantém o "sem rastreadores" e a CSP.

```bash
python3 icones/atualizar_subset.py   # só à mão, com internet, ao trocar ou acrescentar um ícone (lista ICONES no script)
python3 gerar.py
```

Créditos e licenças: **Lucide** (ISC, © Lucide Contributors, <https://lucide.dev>; o ícone `music` vem do Feather, **MIT**, © Cole Bemis; os textos completos estão em `icones/LICENSE-lucide.txt`) para os ícones dos recursos; **Simple Icons** (CC0 1.0, <https://simpleicons.org>) para o logo do GitHub, cuja marca continua sendo do GitHub. **Não** se usa o logo da Google Play nem da App Store como ícone: o da Play só entra como o **selo oficial** quando o app for publicado (pendência **P2**), e não há app para iOS.

## Roadmap

O que foi feito, o que falta e as ideias ficam em `docs/`: [roadmap-implementadas.md](docs/roadmap-implementadas.md) (sumário do histórico), [roadmap-pendencias.md](docs/roadmap-pendencias.md) e [roadmap-ideias.md](docs/roadmap-ideias.md). O que foi superado vai para `docs/archive/`.

## Contato

O e-mail público é `contato@bibliotecamusical.app` (na política de privacidade e no rodapé). Para receber e responder é preciso que a caixa exista.
