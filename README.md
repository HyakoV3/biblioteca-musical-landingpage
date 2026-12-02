# biblioteca-musical-landingpage

Landing page do app [Biblioteca Musical](https://github.com/HyakoV3/biblioteca-musical), em **https://bibliotecamusical.app**: apresentação, como instalar e a **política de privacidade** (URL exigida pela Google Play), em pt-BR, en e es.

Site estático (HTML, CSS e JS puros), servido por nginx, no mesmo molde do `qtzl-landing`. O tema (claro e escuro, padrão escuro) segue o padrão do `driit-site` e as cores vêm do próprio app.

## Estrutura

```
gerar.py                  gera as páginas a partir do texto (pt, en, es); o HTML gerado fica versionado
index.html                início (pt-BR)        privacidade/index.html     política (pt-BR)
en/index.html             início (en)           en/privacy/index.html      política (en)
es/index.html             início (es)           es/privacidad/index.html   política (es)
css/style.css, js/theme.js, js/theme-init.js     estilo e toggle de tema (padrão escuro, chave bm:theme)
assets/                   ícone do app (derivados) e og-image
nginx.conf, Dockerfile    servidor (cabeçalhos de segurança, www vai para o domínio raiz)
robots.txt, sitemap.xml, llms.txt   gerados pelo gerar.py
```

## Editar o conteúdo

Os textos ficam no `gerar.py` (dicionários `T` e `POLITICA`). Depois de mexer:

```bash
python3 gerar.py        # reescreve as 6 páginas, o sitemap, o robots e o llms.txt
```

O CI roda o `gerar.py` e falha se o HTML versionado não bate com o gerado: sempre commite as páginas junto do texto.

**A política de privacidade precisa continuar verdadeira.** Se o app passar a coletar ou enviar qualquer dado, ou a pedir outra permissão, atualize a política (e a data `ATUALIZADO`) **antes** de lançar a versão. Os fatos dela vêm do `AndroidManifest.xml` e de `src-tauri/capabilities/default.json` do repositório do app.

## Capturas e vídeo

As imagens e o vídeo vêm de uma pasta de trabalho (fora do repositório) e passam pelo `preparar_midia.py`, que gera WebP em 3 larguras (360, 540 e 720 px), o vídeo em WebM e MP4 leves e o poster, **com um hash do conteúdo no nome**. O nginx manda cache de 1 ano para eles (`immutable`); trocar uma imagem muda o nome, então ninguém fica com a antiga.

```bash
python3 preparar_midia.py /caminho/da/pasta/site   # capturas/<pt|en|es>/*.png e video/demo-<idioma>.mp4
python3 gerar.py
```

O `gerar.py` monta sozinho a **faixa de capturas** (rolagem horizontal, todas com `loading="lazy"` (a faixa fica abaixo do topo) e `srcset` 360/540/720) e a **seção do vídeo** quando os arquivos existem em `assets/`; sem os arquivos, essas seções não aparecem. O que faltar num idioma é completado com o do português (o texto alternativo continua no idioma da página). Os textos ficam em `home.cap.*` e `home.video_*`. O vídeo (`js/video.js`) é mudo e em loop, só começa ao entrar na tela, **não toca sozinho com `prefers-reduced-motion`** e tem sempre um botão de pausa; sem JavaScript, fica com os controles do navegador.

Precisa de `ffmpeg` (com libvpx-vp9 e libx264) e `cwebp`. Só o tema escuro, só o pacote de exemplo (hinos de domínio público).

## Medir downloads sem rastreadores

O botão de download da seção "Como instalar" aponta para `/baixar/github`, que o nginx redireciona (302) para os releases. O clique aparece no log do nginx, e o GoAccess conta sem JavaScript de análise. O `/baixar/` está no `Disallow` do `robots.txt`.

## Rodar local

```bash
python3 -m http.server 8080      # abrir http://localhost:8080
# (o botão de download, /baixar/github, é um redirecionamento do nginx: só funciona com o nginx de verdade)
# ou, com o nginx de verdade:
docker build -t bibliotecamusical-landing . && docker run --rm -p 8080:80 bibliotecamusical-landing
```

## Deploy

Imagem do `Dockerfile` (nginx), publicada por uma plataforma de deploy a partir deste repositório. O `docker-compose.yml` é o ponto de entrada do deploy (um serviço `nginx`, porta 80); os labels do proxy e a rede ficam por conta da plataforma.

1. Domínios: `bibliotecamusical.app` e `www.bibliotecamusical.app`, com certificado TLS válido. O `.app` é **HSTS preloaded**: só abre por HTTPS, então confira o certificado antes de divulgar.
2. O `www` é redirecionado para o domínio raiz pelo próprio `nginx.conf`.
3. Validar: `curl -sI https://bibliotecamusical.app/` (200) e `curl -sI https://www.bibliotecamusical.app/` (301 para o raiz).

Os detalhes da infraestrutura (onde roda, DNS, acessos) **não ficam neste repositório**, que é público.

## Idiomas (i18n)

Mesmo padrão do app: um dicionário por idioma em `i18n/` (`pt.py` é a referência, `en.py` e `es.py`), chaves por área (`site.*`, `home.*`, `politica.*`) e parâmetros `{entre chaves}` preservados na tradução. `python3 verificar_traducoes.py` confere que os três têm as mesmas chaves e os mesmos parâmetros (o CI também). O site **não redireciona sozinho** (o Google desaconselha o redirecionamento automático por idioma): se o idioma do aparelho é um dos três e difere do da página, aparece um **aviso** que a pessoa aceita ou fecha; a escolha no seletor ou no aviso fica salva (`bm:lang`, e `bm:lang-aviso` quando fecha o aviso).

Para **adicionar um idioma**: copie `i18n/pt.py` para `i18n/<codigo>.py`, traduza só os valores, registre o código em `CAMINHOS`, `LANG_HTML` e `OG_LOCALE` do `gerar.py` e rode `python3 gerar.py`.

## Contato

O e-mail público é `contato@bibliotecamusical.app` (na política de privacidade e no rodapé). Para receber e responder é preciso que a caixa exista.
