#!/usr/bin/env python3
"""Converte as capturas e o vídeo de demonstração para o site, com um hash no nome do arquivo.

Uso:  python3 preparar_midia.py /caminho/da/pasta/site

A pasta de origem tem (as pastas de idioma e o vídeo são opcionais; o que faltar é avisado e pulado):
  capturas/<pt|en|es>/<NN>-<nome>.png          capturas na proporção 9:16 (1080x1920), tema escuro
  capturas/<pt|en|es>/claro/<NN>-<nome>.png    as mesmas, no tema claro (opcional)
  video/demo-completo-<pt|en|es>.mp4         vídeo completo, mudo, de ~40 a 60 s, tema escuro
  video/demo-completo-<pt|en|es>-claro.mp4   o mesmo, no tema claro (opcional)

Saída (versionada, o deploy não tem build):
  assets/capturas/<idioma>[/claro]/<NN>-<nome>.<hash>-<largura>.webp   larguras 360, 540 e 720 (srcset)
  assets/video/demo-<idioma>[-claro].<hash>.webm e .mp4, e o poster demo-<idioma>[-claro].<hash>-<largura>x<altura>.webp (o midia.py lê o tamanho do nome)

Também gera a imagem de compartilhamento (og:image, 1200x630) de cada idioma, com as três primeiras capturas:
  assets/og-<idioma>.<hash>.jpg

O hash entra no nome para o nginx poder mandar cache de 1 ano (immutable). Ele cobre o arquivo de origem **e** os parâmetros
de conversão (larguras, qualidade, fps): mudar qualquer um muda o nome. Tudo é gerado numa pasta temporária e só então troca
os arquivos antigos; se uma conversão falhar, nada em assets/ é alterado. Arquivos antigos de um idioma que não fazem parte do
novo conjunto são apagados. Depois, rode python3 gerar.py. Precisa de ffmpeg (libvpx-vp9 e libx264), ffprobe, cwebp e ImageMagick (convert).
"""
import shutil
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple

from midia_conversao import (IDIOMAS, LARGURAS, LARGURA_VIDEO, QUALIDADE_WEBP, NOME_CAPTURA, RAIZ, SEGUNDO_POSTER,
                             comando_og, comandos_video, falhar, hash_de, hash_og, rodar, tamanho_de, trocar)


class Contexto(NamedTuple):
    """A pasta de origem das mídias e a pasta temporária onde as conversões são feitas antes da troca."""
    origem: Path
    tmp: Path


def avisar_sem_capturas(lang, sub, pasta):
    if not sub:
        print(f"aviso: sem capturas em {pasta}, pulado")
    elif (RAIZ / "assets" / "capturas" / lang / sub).is_dir():
        print(f"aviso: {lang}: não há capturas claras na origem, mas assets/capturas/{lang}/{sub}/ tem arquivos antigos (apague-os se não valem mais)")


def validar_captura(png):
    if not NOME_CAPTURA.fullmatch(png.stem):
        falhar(f"nome fora do padrão <NN>-<nome> (minúsculas e hífen): {png}")
    if png.stat().st_size == 0:
        falhar(f"arquivo vazio: {png}")
    w, h = tamanho_de(png)
    if abs(w / h - 9 / 16) > 0.01:
        falhar(f"{png} tem {w}x{h}; a página espera a proporção 9:16 (1080x1920)")
    if w < max(LARGURAS):
        falhar(f"{png} tem só {w} px de largura; precisa de pelo menos {max(LARGURAS)} (senão a imagem seria ampliada)")


def converter_captura(png, destino):
    validar_captura(png)
    h8 = hash_de(png)
    saidas = []
    for largura in LARGURAS:
        saida = destino / f"{png.stem}.{h8}-{largura}.webp"
        saida.parent.mkdir(parents=True, exist_ok=True)
        rodar("cwebp", "-q", QUALIDADE_WEBP, "-m", "6", "-resize", largura, 0, png, "-o", saida)
        saidas.append(saida)
    return saidas


def avisar_temas_diferentes(origem, lang, pngs):
    """O tema claro precisa ter as mesmas capturas do escuro, senão aquela tela fica escura no tema claro."""
    escuras = {q.stem for q in (origem / "capturas" / lang).glob("*.png")}
    if escuras != {q.stem for q in pngs}:
        print(f"aviso: {lang}: as capturas do tema claro ({sorted(q.stem for q in pngs)}) não batem com as do escuro ({sorted(escuras)})")


def capturas_do_idioma(ctx, lang, sub):
    origem = ctx.origem
    pasta = origem / "capturas" / lang / sub
    pngs = sorted(pasta.glob("*.png"))
    if not pngs:
        avisar_sem_capturas(lang, sub, pasta)
        return 0
    novos = []
    for png in pngs:
        novos += converter_captura(png, ctx.tmp / lang / sub)
    trocar(RAIZ / "assets" / "capturas" / lang / sub, novos, "*.*-*.webp")
    if sub:
        avisar_temas_diferentes(origem, lang, pngs)
    return len(novos)


def capturas(ctx, sub=""):
    """sub="" é o tema escuro; sub="claro" é o claro (subpasta). O tema claro é opcional: sem a pasta, pula em silêncio."""
    return sum(capturas_do_idioma(ctx, lang, sub) for lang in IDIOMAS)


def og_do_idioma(ctx, lang):
    origem, tmp = ctx
    pngs = sorted((origem / "capturas" / lang).glob("*.png"))[:3]
    if len(pngs) < 3:
        print(f"aviso: {lang} tem menos de 3 capturas, a imagem de compartilhamento dele não foi refeita")
        return 0
    saida = tmp / f"og-{lang}.{hash_og(pngs)}.jpg"
    rodar(*comando_og(pngs, saida))
    trocar(RAIZ / "assets", [saida], f"og-{lang}.*.jpg")
    return 1


def og_imagens(ctx):
    """og:image de cada idioma: as três primeiras capturas lado a lado (cortadas embaixo) sobre o fundo do tema escuro."""
    return sum(og_do_idioma(ctx, lang) for lang in IDIOMAS)


def avisar_sem_video(lang, suf, mp4):
    if not suf:
        print(f"aviso: sem {mp4}, pulado")
    elif list((RAIZ / "assets" / "video").glob(f"demo-{lang}{suf}.*")):
        print(f"aviso: {lang}: não há vídeo claro na origem, mas assets/video/ tem arquivos antigos demo-{lang}{suf}.* (apague-os se não valem mais)")


def video_pronto(lang, suf, h):
    d = RAIZ / "assets" / "video"
    prontos = [d / f"demo-{lang}{suf}.{h}.webm", d / f"demo-{lang}{suf}.{h}.mp4", *d.glob(f"demo-{lang}{suf}.{h}-*x*.webp")]
    return len(prontos) == 3 and all(p.is_file() and p.stat().st_size > 0 for p in prontos)


def extrair_quadro(mp4, quadro):
    """O quadro em SEGUNDO_POSTER; se o vídeo for mais curto que isso, pega o primeiro quadro."""
    rodar("ffmpeg", "-y", "-ss", SEGUNDO_POSTER, "-i", mp4, "-frames:v", "1", "-vf", f"scale={LARGURA_VIDEO}:-2", quadro)
    if not quadro.exists():
        rodar("ffmpeg", "-y", "-i", mp4, "-frames:v", "1", "-vf", f"scale={LARGURA_VIDEO}:-2", quadro)


def converter_video(mp4, tmp, nome):
    """Converte para WebM e MP4 e gera o poster; devolve os três arquivos novos. `nome` é "<idioma>[-claro].<hash>"."""
    base = tmp / f"demo-{nome}"
    for comando in comandos_video(mp4, base):
        rodar(*comando)
    largura, altura = tamanho_de(Path(f"{base}.mp4"))
    quadro = tmp / f"_poster-{nome}.png"
    extrair_quadro(mp4, quadro)
    poster = tmp / f"demo-{nome}-{largura}x{altura}.webp"
    rodar("cwebp", "-q", QUALIDADE_WEBP, quadro, "-o", poster)
    quadro.unlink()
    return [Path(f"{base}.webm"), Path(f"{base}.mp4"), poster]


def video_do_idioma(ctx, lang, suf):
    mp4 = ctx.origem / "video" / f"demo-completo-{lang}{suf}.mp4"
    if not mp4.is_file():
        avisar_sem_video(lang, suf, mp4)
        return 0
    if mp4.stat().st_size == 0:
        falhar(f"arquivo vazio: {mp4}")
    h = hash_de(mp4)
    if video_pronto(lang, suf, h):
        print(f"{lang}: vídeo já convertido com esta origem e estes parâmetros, mantido (o WebM não sai idêntico a cada execução)")
        return 0
    trocar(RAIZ / "assets" / "video", converter_video(mp4, ctx.tmp, f"{lang}{suf}.{h}"), f"demo-{lang}{suf}.*")
    return 1


def videos(ctx, suf=""):
    """suf="" é o tema escuro; suf="-claro" é o claro (opcional: sem o arquivo, pula em silêncio)."""
    return sum(video_do_idioma(ctx, lang, suf) for lang in IDIOMAS)


def verificar_ambiente():
    """Sai com mensagem clara se faltar algum programa externo ou a pasta de origem; devolve a pasta."""
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for programa in ("ffmpeg", "ffprobe", "cwebp", "convert"):
        if not shutil.which(programa):
            falhar(f"{programa} não está instalado (veja o topo deste arquivo)")
    origem = Path(sys.argv[1])
    if not origem.is_dir():
        falhar(f"pasta não encontrada: {origem}")
    return origem


def main():
    origem = verificar_ambiente()
    with tempfile.TemporaryDirectory() as t:
        ctx = Contexto(origem, Path(t))
        c = capturas(ctx) + capturas(ctx, "claro")
        v = videos(ctx) + videos(ctx, "-claro")
        o = og_imagens(ctx)
    if not (c or v):
        falhar("nada encontrado: esperava capturas/<idioma>/*.png ou video/demo-completo-<idioma>.mp4")
    print(f"{c} imagens, {o} imagens de compartilhamento e {v} vídeos gerados em assets/. Rode python3 gerar.py.")


if __name__ == "__main__":
    main()
