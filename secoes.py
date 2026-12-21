"""As seções de mídia da página inicial: o carrossel de capturas e o vídeo de demonstração."""
from config import YOUTUBE
from midia import midia_capturas, midia_video
from svgs import ICONE_ANT, ICONE_PROX
from textos import preencher, tx

CARROSSEL = """    <section class="section" id="telas">
      <h2>[[home.cap_titulo]]</h2>
      <div class="p-carousel" role="region" aria-roledescription="carousel" aria-label="[[home.cap_titulo]]"
           data-ir="[[home.carrossel_ir]]" data-pausar="[[home.carrossel_pausar]]" data-tocar="[[home.carrossel_tocar]]">
        <div class="p-carousel-content-container">
          <div class="p-carousel-content">
            <button class="p-carousel-prev-button" type="button" hidden aria-label="[[home.carrossel_ant]]">{ant}</button>
            <div class="p-carousel-viewport" tabindex="0">
              <div class="p-carousel-item-list" aria-live="off">
{lista}
              </div>
            </div>
            <button class="p-carousel-next-button" type="button" hidden aria-label="[[home.carrossel_prox]]">{prox}</button>
          </div>
        </div>
        <div class="p-carousel-footer"><ul class="p-carousel-indicator-list" hidden></ul></div>
      </div>
    </section>

"""

SLIDE = (
    '                <div class="p-carousel-item" role="group" aria-roledescription="slide" aria-label="{rotulo}">'
    '<figure class="tela">{imgs}</figure></div>'
)

VIDEO = """    <section class="section" aria-labelledby="video-titulo">
      <h2 id="video-titulo">[[home.video_titulo]]</h2>
      <div class="video-box">
{videos}        <button id="video-btn" class="video-btn" type="button" hidden data-pausar="[[home.video_pausar]]" data-tocar="[[home.video_tocar]]">[[home.video_tocar]]</button>
      </div>
      <p id="video-desc" class="hero-sub centro">[[home.video_desc]]</p>
      <p class="video-yt centro"><a href="{youtube}" target="_blank" rel="noopener noreferrer">[[home.video_youtube]]</a></p>
    </section>

"""

TAG_VIDEO = (
    '        <video id="{idv}" class="{cls}" muted loop playsinline controls preload="auto" poster="{poster}" width="{w}" height="{h}" aria-describedby="video-desc">\n'
    '          <source src="{webm}" type="video/webm">\n'
    '          <source src="{mp4}" type="video/mp4">\n'
    "        </video>\n"
)


SLIDES_IMEDIATOS = 3  # os slides visíveis na carga; os seguintes usam loading="lazy" (o carrossel tem 21 telas por idioma)


def img_captura(alt, tamanhos, classe, lazy=False):
    larguras = sorted(tamanhos)
    srcset = ", ".join(f"{tamanhos[w]} {w}w" for w in larguras)
    cls = f' class="{classe}"' if classe else ""
    # Os primeiros slides (SLIDES_IMEDIATOS) não usam loading="lazy" de propósito: as imagens dos dois temas baixam já (também a do tema
    # escondido, display: none), para a troca de tema ser instantânea. Os demais ficam fora da faixa visível e só baixam ao chegar perto.
    carga = ' loading="lazy"' if lazy else ""
    return (
        f'<img{cls} src="{tamanhos[larguras[-1]]}" srcset="{srcset}" sizes="240px" '
        f'width="360" height="640"{carga} decoding="async" alt="{alt}">'
    )


def _imgs_do_slide(lang, captura, claras, lazy):
    """A(s) imagem(ns) de um slide: com a versão clara do mesmo idioma, as duas (o CSS mostra a do tema atual); senão só a escura."""
    nome, tamanhos, origem = captura
    alt = tx(lang, f"home.cap.{nome}.alt")
    if nome in claras and claras[nome][1] == origem:
        return img_captura(alt, tamanhos, "so-escuro", lazy) + img_captura(alt, claras[nome][0], "so-claro", lazy)
    return img_captura(alt, tamanhos, "", lazy)


def _slides(lang, escuras, claras):
    total = len(escuras)
    return "\n".join(
        SLIDE.format(rotulo=tx(lang, "home.carrossel_slide", n=i, total=total), imgs=_imgs_do_slide(lang, captura, claras, i > SLIDES_IMEDIATOS))
        for i, captura in enumerate(escuras, 1)
    )


def secao_capturas(lang):
    """Carrossel de capturas no padrão do PrimeVue v4 (Carousel: botões anterior/próximo, viewport, indicadores, circular, autoplay), em HTML,
    CSS e JS puros. Sem JavaScript vira uma faixa com rolagem horizontal. Com as duas versões de tema, cada captura leva as duas imagens e o
    CSS mostra a do tema atual (html.dark-mode); sem a versão clara, mostra sempre a escura."""
    escuras = midia_capturas(lang)
    if not escuras:
        return ""
    # A versão clara só vale se vier do mesmo idioma da escura (senão o tema mudaria o idioma da captura).
    claras = {nome: (tam, origem) for nome, tam, origem in midia_capturas(lang, "claro")}
    html = CARROSSEL.format(ant=ICONE_ANT, prox=ICONE_PROX, lista=_slides(lang, escuras, claras))
    return preencher(lang, html)


def tag_video(v, idv, classe):
    webm, mp4, poster, w, h, _ = v
    cls = f"demo-video {classe}".strip()
    return TAG_VIDEO.format(idv=idv, cls=cls, poster=poster, w=w, h=h, webm=webm, mp4=mp4)


def secao_video(lang):
    escuro = midia_video(lang)
    if not escuro:
        return ""
    claro = midia_video(lang, "-claro")
    if claro and claro[5] != escuro[5]:
        claro = None  # a versão clara é de outro idioma que a escura: não mistura
    # Com os dois temas, há dois <video> (o do tema escondido não baixa nada); o js/video.js passa de um para o outro ao trocar o tema.
    videos = tag_video(escuro, "demo", "so-escuro" if claro else "")
    if claro:
        videos += tag_video(claro, "demo-claro", "so-claro")
    return preencher(lang, VIDEO.format(videos=videos, youtube=YOUTUBE[lang]))
