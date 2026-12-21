"""Parte comum do preparar_midia.py: constantes, hash, execução dos programas externos e comandos de conversão."""
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

from config import IDIOMAS, RAIZ

LARGURAS = (360, 540, 720)
LARGURA_VIDEO = 360  # o celular da página é pequeno: 360 px de largura bastam e mantêm o arquivo em ~1 a 2 MB
QUALIDADE_WEBP, CRF_VP9, CRF_H264, FPS = 80, 38, 30, 24
SEGUNDO_POSTER = 20  # o quadro do poster: no vídeo completo, aos 20 s a letra do hino está aberta com o karaokê (o início é a busca com o teclado)
# Entra no hash: se um parâmetro muda, o nome muda (senão o cache imutável serviria o arquivo antigo).
PARAMETROS = repr((LARGURAS, LARGURA_VIDEO, QUALIDADE_WEBP, CRF_VP9, CRF_H264, FPS, SEGUNDO_POSTER)).encode()
# O layout da og:image também entra no hash (largura, raio, fundo, qualidade, posições).
PARAMETROS_OG = repr((1200, 630, 340, 24, "#0b1220", 85, 60, 370, 26)).encode()
NOME_CAPTURA = re.compile(r"\d+-[a-z]+(?:-[a-z]+)*")  # o mesmo nome que o midia.py (_ARQ_CAPTURA) aceita


def falhar(msg):
    sys.exit(f"erro: {msg}")


def hash_de(caminho):
    return hashlib.sha256(caminho.read_bytes() + PARAMETROS).hexdigest()[:8]


def hash_og(pngs):
    return hashlib.sha256(b"".join(p.read_bytes() for p in pngs) + PARAMETROS_OG).hexdigest()[:8]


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


def moldura_og(png, i):
    """Uma captura na og:image: 340 px de largura (604 de altura, a 26 px do topo: cabe exatamente) com os quatro cantos arredondados.
    str(png.resolve()) começa com "/": o convert não confunde o caminho com um prefixo de formato (msl:, @arquivo)."""
    return ["(", str(png.resolve()), "-resize", "340x", "-alpha", "set", "(", "+clone", "-alpha", "extract", "-draw",
            "fill black polygon 0,0 0,24 24,0 fill white circle 24,24 24,0",
            "(", "+clone", "-flip", ")", "-compose", "Multiply", "-composite", "(", "+clone", "-flop", ")", "-compose", "Multiply", "-composite", ")",
            "-alpha", "off", "-compose", "CopyOpacity", "-composite", ")",
            "-gravity", "NorthWest", "-geometry", f"+{60 + i * 370}+26", "-compose", "over", "-composite"]


def comando_og(pngs, saida):
    comando = ["convert", "-size", "1200x630", "xc:#0b1220"]
    for i, png in enumerate(pngs):
        comando += moldura_og(png, i)
    return comando + ["-quality", "85", "-strip", str(saida)]


def comandos_video(mp4, base):
    """Os dois ffmpeg (WebM e MP4) que convertem o vídeo; sem áudio (-an), -2 deixa a altura par."""
    filtro = f"scale={LARGURA_VIDEO}:-2,fps={FPS}"
    return [("ffmpeg", "-y", "-i", mp4, "-an", "-vf", filtro, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", CRF_VP9, "-row-mt", "1", f"{base}.webm"),
            ("ffmpeg", "-y", "-i", mp4, "-an", "-vf", filtro, "-c:v", "libx264", "-preset", "slow", "-crf", CRF_H264, "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{base}.mp4")]
