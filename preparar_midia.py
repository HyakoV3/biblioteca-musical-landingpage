#!/usr/bin/env python3
"""Converte as capturas e o vídeo de demonstração para o site, com um hash no nome do arquivo.

Uso:  python3 preparar_midia.py /caminho/da/pasta/site

A pasta de origem tem (as pastas de idioma e o vídeo são opcionais; o que faltar é avisado e pulado):
  capturas/<pt|en|es>/<NN>-<nome>.png          capturas na proporção 9:16 (1080x1920), tema escuro
  capturas/<pt|en|es>/claro/<NN>-<nome>.png    as mesmas, no tema claro (opcional)
  video/demo-<pt|en|es>.mp4                    vídeo mudo de 15 a 25 s, tema escuro
  video/demo-<pt|en|es>-claro.mp4              o mesmo, no tema claro (opcional)

Saída (versionada, o deploy não tem build):
  assets/capturas/<idioma>[/claro]/<NN>-<nome>.<hash>-<largura>.webp   larguras 360, 540 e 720 (srcset)
  assets/video/demo-<idioma>[-claro].<hash>.webm e .mp4, e o poster demo-<idioma>[-claro].<hash>-<largura>x<altura>.webp (o gerar.py lê o tamanho do nome)

Também gera a imagem de compartilhamento (og:image, 1200x630) de cada idioma, com as três primeiras capturas:
  assets/og-<idioma>.<hash>.jpg

O hash entra no nome para o nginx poder mandar cache de 1 ano (immutable). Ele cobre o arquivo de origem **e** os parâmetros
de conversão (larguras, qualidade, fps): mudar qualquer um muda o nome. Tudo é gerado numa pasta temporária e só então troca
os arquivos antigos; se uma conversão falhar, nada em assets/ é alterado. Arquivos antigos de um idioma que não fazem parte do
novo conjunto são apagados. Depois, rode python3 gerar.py. Precisa de ffmpeg (libvpx-vp9 e libx264), ffprobe, cwebp e ImageMagick (convert).
"""
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
IDIOMAS = ("pt", "en", "es")
LARGURAS = (360, 540, 720)
LARGURA_VIDEO = 360  # o celular da página é pequeno: 360 px de largura bastam e mantêm o arquivo em ~1 a 2 MB
QUALIDADE_WEBP, CRF_VP9, CRF_H264, FPS = 80, 38, 30, 24
# Entra no hash: se um parâmetro muda, o nome muda (senão o cache imutável serviria o arquivo antigo).
PARAMETROS = repr((LARGURAS, LARGURA_VIDEO, QUALIDADE_WEBP, CRF_VP9, CRF_H264, FPS)).encode()
# O layout da og:image também entra no hash (largura, raio, fundo, qualidade, posições).
PARAMETROS_OG = repr((1200, 630, 340, 24, "#0b1220", 85, 60, 370, 26)).encode()
NOME_CAPTURA = re.compile(r"\d+-[a-z]+(?:-[a-z]+)*")  # o mesmo padrão que o gerar.py aceita


def falhar(msg):
    sys.exit(f"erro: {msg}")


def hash_de(caminho):
    return hashlib.sha256(caminho.read_bytes() + PARAMETROS).hexdigest()[:8]


def rodar(*args):
    """Roda um programa (sem shell); se falhar, mostra o comando e o que ele disse."""
    r = subprocess.run([str(a) for a in args], stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if r.returncode:
        falhar(f"falhou: {' '.join(str(a) for a in args)}\n{r.stderr[-2000:]}")
    return r.stdout


def tamanho_de(arquivo):
    """(largura, altura) do primeiro vídeo/imagem do arquivo, lido com o ffprobe (no arquivo já convertido, não calculado)."""
    saida = rodar("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", arquivo).strip()
    try:
        w, h = (int(x) for x in saida.split(",")[:2])
    except ValueError:
        falhar(f"sem imagem de vídeo legível em {arquivo}")
    return w, h


def trocar(destino, novos, padrao):
    """Põe os arquivos novos em destino e apaga os antigos que casam com o padrão e não fazem parte do novo conjunto."""
    destino.mkdir(parents=True, exist_ok=True)
    nomes = {n.name for n in novos}
    for antigo in destino.glob(padrao):
        if antigo.name not in nomes:
            antigo.unlink()
    for n in novos:
        shutil.move(str(n), destino / n.name)


def capturas(origem, tmp, sub=""):
    """sub="" é o tema escuro; sub="claro" é o claro (subpasta). O tema claro é opcional: sem a pasta, pula em silêncio."""
    n = 0
    for lang in IDIOMAS:
        pasta = origem / "capturas" / lang / sub
        pngs = sorted(pasta.glob("*.png"))
        if not pngs:
            if not sub:
                print(f"aviso: sem capturas em {pasta}, pulado")
            elif (RAIZ / "assets" / "capturas" / lang / sub).is_dir():
                print(f"aviso: {lang}: não há capturas claras na origem, mas assets/capturas/{lang}/{sub}/ tem arquivos antigos (apague-os se não valem mais)")
            continue
        novos = []
        for png in pngs:
            if not NOME_CAPTURA.fullmatch(png.stem):
                falhar(f"nome fora do padrão <NN>-<nome> (minúsculas e hífen): {png}")
            if png.stat().st_size == 0:
                falhar(f"arquivo vazio: {png}")
            w, h = tamanho_de(png)
            if abs(w / h - 9 / 16) > 0.01:
                falhar(f"{png} tem {w}x{h}; a página espera a proporção 9:16 (1080x1920)")
            if w < max(LARGURAS):
                falhar(f"{png} tem só {w} px de largura; precisa de pelo menos {max(LARGURAS)} (senão a imagem seria ampliada)")
            h8 = hash_de(png)
            for largura in LARGURAS:
                saida = tmp / lang / sub / f"{png.stem}.{h8}-{largura}.webp"
                saida.parent.mkdir(parents=True, exist_ok=True)
                rodar("cwebp", "-q", QUALIDADE_WEBP, "-m", "6", "-resize", largura, 0, png, "-o", saida)
                novos.append(saida)
        trocar(RAIZ / "assets" / "capturas" / lang / sub, novos, "*.*-*.webp")
        if sub:  # o tema claro precisa ter as mesmas capturas do escuro, senão aquela tela fica escura no tema claro
            escuras = {q.stem for q in (origem / "capturas" / lang).glob("*.png")}
            if escuras != {q.stem for q in pngs}:
                print(f"aviso: {lang}: as capturas do tema claro ({sorted(q.stem for q in pngs)}) não batem com as do escuro ({sorted(escuras)})")
        n += len(novos)
    return n


def og_imagens(origem, tmp):
    """og:image de cada idioma: as três primeiras capturas lado a lado (cortadas embaixo) sobre o fundo do tema escuro."""
    n = 0
    for lang in IDIOMAS:
        pngs = sorted((origem / "capturas" / lang).glob("*.png"))[:3]
        if len(pngs) < 3:
            print(f"aviso: {lang} tem menos de 3 capturas, a imagem de compartilhamento dele não foi refeita")
            continue
        h = hashlib.sha256(b"".join(p.read_bytes() for p in pngs) + PARAMETROS_OG).hexdigest()[:8]
        saida = tmp / f"og-{lang}.{h}.jpg"
        comando = ["convert", "-size", "1200x630", "xc:#0b1220"]
        for i, png in enumerate(pngs):
            # 340 px de largura (604 de altura, a 26 px do topo: cabe exatamente) com os quatro cantos arredondados.
            # str(png.resolve()) começa com "/": o convert não confunde o caminho com um prefixo de formato (msl:, @arquivo).
            comando += ["(", str(png.resolve()), "-resize", "340x", "-alpha", "set", "(", "+clone", "-alpha", "extract", "-draw",
                        "fill black polygon 0,0 0,24 24,0 fill white circle 24,24 24,0",
                        "(", "+clone", "-flip", ")", "-compose", "Multiply", "-composite", "(", "+clone", "-flop", ")", "-compose", "Multiply", "-composite", ")",
                        "-alpha", "off", "-compose", "CopyOpacity", "-composite", ")",
                        "-gravity", "NorthWest", "-geometry", f"+{60 + i * 370}+26", "-compose", "over", "-composite"]
        comando += ["-quality", "85", "-strip", str(saida)]
        rodar(*comando)
        trocar(RAIZ / "assets", [saida], f"og-{lang}.*.jpg")
        n += 1
    return n


def videos(origem, tmp, suf=""):
    """suf="" é o tema escuro; suf="-claro" é o claro (opcional: sem o arquivo, pula em silêncio)."""
    n = 0
    for lang in IDIOMAS:
        mp4 = origem / "video" / f"demo-{lang}{suf}.mp4"
        if not mp4.is_file():
            if not suf:
                print(f"aviso: sem {mp4}, pulado")
            elif list((RAIZ / "assets" / "video").glob(f"demo-{lang}{suf}.*")):
                print(f"aviso: {lang}: não há vídeo claro na origem, mas assets/video/ tem arquivos antigos demo-{lang}{suf}.* (apague-os se não valem mais)")
            continue
        if mp4.stat().st_size == 0:
            falhar(f"arquivo vazio: {mp4}")
        h = hash_de(mp4)
        d = RAIZ / "assets" / "video"
        prontos = [d / f"demo-{lang}{suf}.{h}.webm", d / f"demo-{lang}{suf}.{h}.mp4", *d.glob(f"demo-{lang}{suf}.{h}-*x*.webp")]
        if len(prontos) == 3 and all(p.is_file() and p.stat().st_size > 0 for p in prontos):
            print(f"{lang}: vídeo já convertido com esta origem e estes parâmetros, mantido (o WebM não sai idêntico a cada execução)")
            continue
        base = tmp / f"demo-{lang}{suf}.{h}"
        filtro = f"scale={LARGURA_VIDEO}:-2,fps={FPS}"  # -2: altura par; sem áudio (-an)
        rodar("ffmpeg", "-y", "-i", mp4, "-an", "-vf", filtro, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", CRF_VP9, "-row-mt", "1", f"{base}.webm")
        rodar("ffmpeg", "-y", "-i", mp4, "-an", "-vf", filtro, "-c:v", "libx264", "-preset", "slow", "-crf", CRF_H264, "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{base}.mp4")
        largura, altura = tamanho_de(Path(f"{base}.mp4"))
        quadro = tmp / f"_poster-{lang}{suf}.png"
        # Um segundo depois do início; se o vídeo for mais curto que isso, pega o primeiro quadro.
        rodar("ffmpeg", "-y", "-ss", "1", "-i", mp4, "-frames:v", "1", "-vf", f"scale={LARGURA_VIDEO}:-2", quadro)
        if not quadro.exists():
            rodar("ffmpeg", "-y", "-i", mp4, "-frames:v", "1", "-vf", f"scale={LARGURA_VIDEO}:-2", quadro)
        poster = tmp / f"demo-{lang}{suf}.{h}-{largura}x{altura}.webp"
        rodar("cwebp", "-q", QUALIDADE_WEBP, quadro, "-o", poster)
        quadro.unlink()
        trocar(RAIZ / "assets" / "video", [Path(f"{base}.webm"), Path(f"{base}.mp4"), poster], f"demo-{lang}{suf}.*")
        n += 1
    return n


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for programa in ("ffmpeg", "ffprobe", "cwebp", "convert"):
        if not shutil.which(programa):
            falhar(f"{programa} não está instalado (veja o topo deste arquivo)")
    origem = Path(sys.argv[1])
    if not origem.is_dir():
        falhar(f"pasta não encontrada: {origem}")
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        c = capturas(origem, tmp) + capturas(origem, tmp, "claro")
        v = videos(origem, tmp) + videos(origem, tmp, "-claro")
        o = og_imagens(origem, tmp)
    if not (c or v):
        falhar("nada encontrado: esperava capturas/<idioma>/*.png ou video/demo-<idioma>.mp4")
    print(f"{c} imagens, {o} imagens de compartilhamento e {v} vídeos gerados em assets/. Rode python3 gerar.py.")


if __name__ == "__main__":
    main()
