# Capturas, vídeo e carrossel (detalhes)

Voltar ao [README](../README.md).

## Preparar as mídias

As imagens e o vídeo vêm de uma pasta de trabalho (fora do repositório) e passam pelo `preparar_midia.py`, que gera WebP em 3 larguras (360, 540 e 720 px), o vídeo em WebM e MP4 leves e o poster, **com um hash do conteúdo no nome**. O nginx manda cache de 1 ano (`immutable`) para esses arquivos: trocar uma imagem muda o nome, então ninguém fica com a antiga.

```bash
python3 preparar_midia.py /caminho/da/pasta/site   # capturas/<pt|en|es>/[claro/]*.png e video/demo-<idioma>[-claro].mp4
python3 gerar.py
```

Precisa de `ffmpeg` (com libvpx-vp9 e libx264), `ffprobe`, `cwebp` e ImageMagick (`convert`, para a `og:image`). O tema claro é opcional. Use só o pacote de exemplo (hinos de domínio público) nas capturas e no vídeo. O código está em `preparar_midia.py` e `midia_conversao.py`; quem lê os nomes gerados é o `midia.py`.

## Capturar as mídias (método)

O script `tools/capturar-midia.py` gera as capturas e os vídeos no emulador Android e grava a pasta de origem que o `preparar_midia.py` consome. Use sempre o **pacote de exemplo** (5 hinos de domínio público); nada do hinário completo, das partituras do hinário nem dos sons gravados é baixado. A letra do hino 1 do pacote de exemplo está em alemão (idioma original) em todos os idiomas; só os títulos e a interface mudam.

```
capturas/<pt|en|es>[/claro]/NN-nome.png     1080x1920, barra de status "9:41"
capturas/<idioma>[/claro]/extras/*.png        telas a mais (não entram no carrossel)
video/demo-<idioma>[-claro].mp4               mudo, h264, 1080x1920, ~21 s
```

Ordem das 10 telas (iguais nos 3 idiomas e nos 2 temas): `01-lista`, `02-letra-karaoke`, `03-partitura`, `04-afinador`, `05-metronomo`, `06-gravador`, `07-ouvir`, `08-contagem`, `09-primeiro-uso`, `10-ajustes`. A ordem e os nomes do carrossel estão em `CAPTURAS` no `midia.py`.

Dependências: `adb`, `ffmpeg` (libx264), `ffprobe`, Python 3 e um emulador Android 1080x1920 ligado (serial padrão `emulator-5554`), com o APK `x86_64` do app instalável (pacote `app.bibliotecamusical`).

```bash
python3 tools/capturar-midia.py --apk app-x86_64.apk --saida /caminho/da/pasta/site --idiomas pt,en,es --temas escuro,claro
python3 tools/capturar-midia.py --sem-preparar --so capturas ...   # só as capturas (ou --so video)
python3 preparar_midia.py /caminho/da/pasta/site && python3 gerar.py
```

Sem `--sem-preparar`, o script prepara o emulador e o restaura no fim: `wm size 1080x1920`, modo demonstração da barra de status (`settings put global sysui_demo_allowed 1` e `am broadcast -a com.android.systemui.demo`: `enter`, `clock hhmm 0941`, `battery level 100 plugged false`, `network wifi show level 4 fully true`, `network mobile hide`, `notifications visible false`) e `adb uninstall` + `adb install`. Com `--sem-preparar` ele **não** restaura: faça à mão (`adb shell am broadcast -a com.android.systemui.demo -e command exit`, `adb shell wm size reset`, `adb shell cmd uimode night auto`, `adb shell cmd locale set-app-locales app.bibliotecamusical --locales ""`).

Por rodada (idioma x tema):

1. `am force-stop` + `pm clear` (primeiro uso de novo) e `pm grant` de `RECORD_AUDIO` e `POST_NOTIFICATIONS` (sem diálogo do sistema).
2. **Idioma do app** (não do sistema): `cmd locale set-app-locales app.bibliotecamusical --locales pt-BR|en-US|es-419`. **Tema**: `cmd uimode night yes|no` (o app está em Aparência "Automático").
3. Primeiro uso com as opções padrão (tom Dó, voz "prefiro não dizer"), **sem baixar** ("Agora não" no passo 3). O passo 1 vira `09-primeiro-uso`.
4. Gravador: 3 gravações de 3,5 s com o microfone virtual; renomeia a mais nova e favorita a segunda (`06`).
5. Hino 1: Ouvir/Tocar, Letra (`02`), Partitura (`03`); Ouvir com laço e Acelerar (`07`); Andamento e Tom aberto com contagem e clique ligados e o ⓘ (`08`).
6. Lista, Afinador (referência tocando e "Qual nota é essa?" aberto, que mostra "Meu instrumento"; `04`), Metrônomo em 6/8 tocando (`05`), Ajustes com Conteúdo aberto (`10`; Aparência fica em `extras/10b`) e a lista com o hino 1 realçado (`01`).
7. Vídeo (`--so video`): lista (2 s), abre o hino, Tocar com contagem, Letra com karaokê (5 s), Ouvir (3 s) e Partitura (5 s), gravado com `adb shell screenrecord --size 1080x1920 --bit-rate 8000000` e convertido com `ffmpeg -an -c:v libx264 -pix_fmt yuv420p -crf 23` (filtro `scale=1080:1920,fps=30`). A partitura é aquecida antes para o vídeo não mostrar "Carregando a partitura…".

Coordenadas (tela 1080x1920): abas de baixo em y=1790 (Hinos/Afinador/Gravador/Metrônomo em x=135/405/675/945; Ouvir/Letra/Partitura em x=180/540/900), Voltar (80,142), engrenagem (975,137), hino 1 da lista (500,520). Os botões de diálogos e de Ajustes vêm do `uiautomator dump` (a árvore do WebView **vem vazia logo depois de abrir o app**, por isso a busca tenta 4 vezes); diálogos e teclado nunca usam coordenadas fixas. Em outro tamanho de tela, ou se o layout do app mudar, refaça as coordenadas (`adb exec-out screencap -p`).

Limitações:

- **Afinador sem microfone**: o emulador não injeta áudio real; a captura mostra a nota de referência tocando e o seletor "Meu instrumento", sem leitura de nota ou cents ao vivo. Não se promete cents nas imagens.
- **Gravador**: o microfone virtual grava silêncio; as gravações existem (nome, duração, tamanho, favorita), mas o som não tem valor. Os nomes padrão carregam a data e a hora reais do emulador, que não batem com o "9:41"; por isso a 1ª gravação é renomeada.
- **Ajustes**: em Ajustes há um aviso institucional; as capturas só saem depois de dispensá-lo ("Concordo"), e o texto das capturas nunca cita instituição.
- **07-ouvir** cabe pouco: a aba é mais alta que a tela (Instrumentos fica fora, por rolagem). Os cartões são um acordeão: com Andamento e Tom aberto, Vozes fecha, por isso `08` mostra transposição e contagem e `07` mostra as vozes.
- O botão redondo de troca rápida flutua sobre o conteúdo em várias telas, como no app; o diálogo de primeiro uso escurece o fundo (é a tela real).

## Tema claro e escuro

Cada captura e o vídeo aceitam uma versão clara (`capturas/<idioma>/claro/` e `demo-<idioma>-claro.mp4` na pasta de origem). O CSS mostra a versão do tema atual e, no vídeo, a troca continua do mesmo ponto. Sem as versões claras, o site mostra sempre as escuras. A imagem de compartilhamento (`og:image`) de cada idioma também sai do `preparar_midia.py`.

## Carrossel de capturas

O `gerar.py` monta o carrossel sozinho quando há capturas em `assets/` (sem elas, a seção não aparece; o que faltar num idioma é completado com o português). É um clone do Carousel do PrimeVue v4 (classes `p-carousel-*`): setas, indicadores, circular e autoplay de 4 s.

- `srcset` 360/540/720. O carrossel tem 10 telas por idioma: as 3 primeiras (`SLIDES_IMEDIATOS` no `secoes.py`) **sem `loading="lazy"`, de propósito** (as imagens dos dois temas baixam logo, para a troca de tema ser instantânea); da 4ª em diante, `loading="lazy"`, e só baixam ao chegar perto da faixa visível.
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
