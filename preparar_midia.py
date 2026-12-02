#!/usr/bin/env python3
"""Converte as capturas e o vídeo de demonstração para o site, com um hash no nome do arquivo.

Uso:  python3 preparar_midia.py /caminho/da/pasta/site

A pasta de origem tem (as pastas de idioma e o vídeo são opcionais; o que faltar é avisado e pulado):
  capturas/<pt|en|es>/<NN>-<nome>.png     capturas na proporção 9:16 (1080x1920), só tema escuro
  video/demo-<pt|en|es>.mp4               vídeo mudo de 15 a 25 s

Saída (versionada, o deploy não tem build):
  assets/capturas/<idioma>/<NN>-<nome>.<hash>-<largura>.webp   larguras 360, 540 e 720 (srcset)
  assets/video/demo-<idioma>.<hash>.webm e .mp4, e o poster demo-<idioma>.<hash>-<largura>x<altura>.webp (o gerar.py lê o tamanho do nome)

O hash entra no nome para o nginx poder mandar cache de 1 ano (immutable). Ele cobre o arquivo de origem **e** os parâmetros
de conversão (larguras, qualidade, fps): mudar qualquer um muda o nome. Tudo é gerado numa pasta temporária e só então troca
os arquivos antigos; se uma conversão falhar, nada em assets/ é alterado. Arquivos antigos de um idioma que não fazem parte do
novo conjunto são apagados. Depois, rode python3 gerar.py. Precisa de ffmpeg (libvpx-vp9 e libx264), ffprobe e cwebp.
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


def capturas(origem, tmp):
    n = 0
    for lang in IDIOMAS:
        pngs = sorted((origem / "capturas" / lang).glob("*.png"))
        if not pngs:
            print(f"aviso: sem capturas em {origem / 'capturas' / lang}, pulado")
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
                saida = tmp / lang / f"{png.stem}.{h8}-{largura}.webp"
                saida.parent.mkdir(parents=True, exist_ok=True)
                rodar("cwebp", "-q", QUALIDADE_WEBP, "-m", "6", "-resize", largura, 0, png, "-o", saida)
                novos.append(saida)
        trocar(RAIZ / "assets" / "capturas" / lang, novos, "*.*-*.webp")
        n += len(novos)
    return n


def videos(origem, tmp):
    n = 0
    for lang in IDIOMAS:
        mp4 = origem / "video" / f"demo-{lang}.mp4"
        if not mp4.is_file():
            print(f"aviso: sem {mp4}, pulado")
            continue
        if mp4.stat().st_size == 0:
            falhar(f"arquivo vazio: {mp4}")
        h = hash_de(mp4)
        base = tmp / f"demo-{lang}.{h}"
        filtro = f"scale={LARGURA_VIDEO}:-2,fps={FPS}"  # -2: altura par; sem áudio (-an)
        rodar("ffmpeg", "-y", "-i", mp4, "-an", "-vf", filtro, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", CRF_VP9, "-row-mt", "1", f"{base}.webm")
        rodar("ffmpeg", "-y", "-i", mp4, "-an", "-vf", filtro, "-c:v", "libx264", "-preset", "slow", "-crf", CRF_H264, "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{base}.mp4")
        largura, altura = tamanho_de(Path(f"{base}.mp4"))
        quadro = tmp / f"_poster-{lang}.png"
        # Um segundo depois do início; se o vídeo for mais curto que isso, pega o primeiro quadro.
        rodar("ffmpeg", "-y", "-ss", "1", "-i", mp4, "-frames:v", "1", "-vf", f"scale={LARGURA_VIDEO}:-2", quadro)
        if not quadro.exists():
            rodar("ffmpeg", "-y", "-i", mp4, "-frames:v", "1", "-vf", f"scale={LARGURA_VIDEO}:-2", quadro)
        poster = tmp / f"demo-{lang}.{h}-{largura}x{altura}.webp"
        rodar("cwebp", "-q", QUALIDADE_WEBP, quadro, "-o", poster)
        quadro.unlink()
        trocar(RAIZ / "assets" / "video", [Path(f"{base}.webm"), Path(f"{base}.mp4"), poster], f"demo-{lang}.*")
        n += 1
    return n


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for programa in ("ffmpeg", "ffprobe", "cwebp"):
        if not shutil.which(programa):
            falhar(f"{programa} não está instalado (veja o topo deste arquivo)")
    origem = Path(sys.argv[1])
    if not origem.is_dir():
        falhar(f"pasta não encontrada: {origem}")
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        c, v = capturas(origem, tmp), videos(origem, tmp)
    if not (c or v):
        falhar("nada encontrado: esperava capturas/<idioma>/*.png ou video/demo-<idioma>.mp4")
    print(f"{c} imagens e {v} vídeos gerados em assets/. Rode python3 gerar.py.")


if __name__ == "__main__":
    main()
