# Capturas, vídeo e carrossel (detalhes)

Voltar ao [README](../README.md).

## Preparar as mídias

As imagens e o vídeo vêm de uma pasta de trabalho (fora do repositório) e passam pelo `preparar_midia.py`, que gera WebP em 3 larguras (360, 540 e 720 px), o vídeo em WebM e MP4 leves e o poster, **com um hash do conteúdo no nome**. O nginx manda cache de 1 ano (`immutable`) para esses arquivos: trocar uma imagem muda o nome, então ninguém fica com a antiga.

```bash
python3 preparar_midia.py /caminho/da/pasta/site   # capturas/<pt|en|es>/[claro/]*.png e video/demo-<idioma>[-claro].mp4
python3 gerar.py
```

Precisa de `ffmpeg` (com libvpx-vp9 e libx264), `ffprobe`, `cwebp` e ImageMagick (`convert`, para a `og:image`). O tema claro é opcional. Use só o pacote de exemplo (hinos de domínio público) nas capturas e no vídeo. O código está em `preparar_midia.py` e `midia_conversao.py`; quem lê os nomes gerados é o `midia.py`.

## Tema claro e escuro

Cada captura e o vídeo aceitam uma versão clara (`capturas/<idioma>/claro/` e `demo-<idioma>-claro.mp4` na pasta de origem). O CSS mostra a versão do tema atual e, no vídeo, a troca continua do mesmo ponto. Sem as versões claras, o site mostra sempre as escuras. A imagem de compartilhamento (`og:image`) de cada idioma também sai do `preparar_midia.py`.

## Carrossel de capturas

O `gerar.py` monta o carrossel sozinho quando há capturas em `assets/` (sem elas, a seção não aparece; o que faltar num idioma é completado com o português). É um clone do Carousel do PrimeVue v4 (classes `p-carousel-*`): setas, indicadores, circular e autoplay de 4 s.

- `srcset` 360/540/720 e **sem `loading="lazy"`, de propósito**: as imagens dos dois temas baixam logo (WebP de 19 a 55 KB; por tema, as 6 somam ~90 KB em tela 1x e ~150 KB em 2x), para a troca de tema e a volta do carrossel serem instantâneas.
- `js/carousel.js` pausa com o mouse ou o foco dentro, com a aba oculta ou fora da tela; tem botão de pausa e **não gira sozinho com `prefers-reduced-motion`**.
- Sem JavaScript, vira uma faixa com rolagem horizontal.
- Textos: `home.cap.*` e `home.carrossel_*`.

## Vídeo de demonstração

`js/video.js`: mudo e em loop, só começa a tocar ao entrar na tela, respeita `prefers-reduced-motion` e sempre tem botão de pausa; sem JavaScript, fica com os controles do navegador. Usa `preload="auto"`: baixa na carga (~185 a 230 KB por arquivo, só o do idioma da página). `display: none` não impede o download, então, com os dois temas, a mídia soma cerca de 0,85 MB em tela 2x. Textos: `home.video_*`.

## Medir downloads sem rastreadores

Quando `INSTALACAO_LIBERADA` for `True`, o botão de download aponta para `/baixar/github`, que o nginx redireciona (302) para os releases. O clique aparece no log do nginx, e o GoAccess conta sem JavaScript de análise. `/baixar/` está no `Disallow` do `robots.txt`.

## Ícones

Os ícones (um por cartão de recurso, mais o logo do GitHub) vêm do [Iconify](https://iconify.design), **sem CDN**: `icones/subset.json` está versionado e o gerador embute cada ícone como `<svg>` inline. A página não faz nenhuma requisição externa por causa deles, o que mantém o "sem rastreadores" e a CSP.

```bash
python3 icones/atualizar_subset.py   # só à mão, com internet, ao trocar ou acrescentar um ícone (lista ICONES no script)
python3 gerar.py
```

Créditos: **Lucide** (ISC, © Lucide Contributors; o ícone `music` vem do Feather, MIT, © Cole Bemis; textos completos em `icones/LICENSE-lucide.txt`) e **Simple Icons** (CC0 1.0) para o logo do GitHub, cuja marca continua sendo do GitHub. Não se usa o logo da Google Play nem da App Store: o da Play só entra como selo oficial quando o app for publicado (pendência **P2**), e não há app para iOS.
