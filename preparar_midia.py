#!/usr/bin/env python3
"""Converte as capturas e o vídeo de demonstração para o site, com um hash do conteúdo no nome do arquivo.

Uso:  python3 preparar_midia.py /caminho/da/pasta/site

A pasta de origem tem (as pastas de idioma e o vídeo são opcionais, o que faltar é pulado):
  capturas/<pt|en|es>/<NN>-<nome>.png     capturas 1080x1920 (só tema escuro)
  video/demo-<pt|en|es>.mp4               vídeo mudo de 15 a 25 s

Saída (versionada, o deploy não tem build):
  assets/capturas/<idioma>/<NN>-<nome>.<hash>-<largura>.webp   larguras 360, 540 e 720 (srcset)
  assets/video/demo-<idioma>.<hash>.webm e .mp4, e o poster demo-<idioma>.<hash>-<largura>x<altura>.webp (o gerar.py lê o tamanho do nome)

O hash entra no nome para o nginx poder mandar cache de 1 ano: trocar uma imagem muda o nome. Arquivos antigos do mesmo
nome-base são apagados. Depois, rode python3 gerar.py. Precisa de ffmpeg (libvpx-vp9 e libx264) e cwebp.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
IDIOMAS = ("pt", "en", "es")
LARGURAS = (360, 540, 720)
LARGURA_VIDEO = 360  # o celular da página é pequeno: 360 px de largura bastam e mantêm o arquivo em ~1 a 2 MB


def hash_de(caminho):
    return hashlib.sha256(caminho.read_bytes()).hexdigest()[:8]


def tamanho_reduzido(video):
    """Largura e altura do vídeo depois do scale=360:-2 (altura par), para o <video> reservar o espaço certo."""
    saida = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(video)],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    w, h = (int(x) for x in saida.split(",")[:2])
    return LARGURA_VIDEO, 2 * round(h * LARGURA_VIDEO / w / 2)


def rodar(*args):
    subprocess.run([str(a) for a in args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def limpar(pasta, padrao):
    for antigo in pasta.glob(padrao):
        antigo.unlink()


def capturas(origem):
    n = 0
    for lang in IDIOMAS:
        for png in sorted((origem / "capturas" / lang).glob("*.png")):
            destino = RAIZ / "assets" / "capturas" / lang
            destino.mkdir(parents=True, exist_ok=True)
            limpar(destino, f"{png.stem}.*.webp")
            h = hash_de(png)
            for largura in LARGURAS:
                rodar("cwebp", "-q", "80", "-m", "6", "-resize", largura, 0, png, "-o", destino / f"{png.stem}.{h}-{largura}.webp")
                n += 1
    return n


def videos(origem):
    n = 0
    for lang in IDIOMAS:
        mp4 = origem / "video" / f"demo-{lang}.mp4"
        if not mp4.is_file():
            continue
        destino = RAIZ / "assets" / "video"
        destino.mkdir(parents=True, exist_ok=True)
        limpar(destino, f"demo-{lang}.*")
        h = hash_de(mp4)
        base = destino / f"demo-{lang}.{h}"
        escala = f"scale={LARGURA_VIDEO}:-2"
        largura, altura = tamanho_reduzido(mp4)
        # Sem áudio (-an), 24 fps, para o arquivo ficar pequeno.
        rodar("ffmpeg", "-y", "-i", mp4, "-an", "-vf", f"{escala},fps=24", "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "38", "-row-mt", "1", f"{base}.webm")
        rodar("ffmpeg", "-y", "-i", mp4, "-an", "-vf", f"{escala},fps=24", "-c:v", "libx264", "-preset", "slow", "-crf", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{base}.mp4")
        quadro = destino / "_poster.png"
        rodar("ffmpeg", "-y", "-ss", "1", "-i", mp4, "-frames:v", "1", "-vf", escala, quadro)
        rodar("cwebp", "-q", "80", quadro, "-o", f"{destino}/demo-{lang}.{h}-{largura}x{altura}.webp")
        quadro.unlink()
        n += 1
    return n


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    origem = Path(sys.argv[1])
    if not origem.is_dir():
        sys.exit(f"pasta não encontrada: {origem}")
    c, v = capturas(origem), videos(origem)
    if not (c or v):
        sys.exit("nada encontrado: esperava capturas/<idioma>/*.png ou video/demo-<idioma>.mp4")
    print(f"{c} imagens e {v} vídeos gerados em assets/. Rode python3 gerar.py.")


if __name__ == "__main__":
    main()
