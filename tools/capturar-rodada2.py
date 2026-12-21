#!/usr/bin/env python3
"""Rodada 2 da mídia do Biblioteca Musical 1.3.0: capturas 11-22 e vídeo completo.

Reaproveita as funções de capturar-midia.py (mesma pasta; não o altera). Só o pacote de exemplo; nada é baixado.

Uso:  python3 capturar-rodada2.py [--apk X.apk] [--saida .] [--idiomas pt,en,es] [--temas escuro,claro]
                                  [--so capturas|video] [--sem-preparar]

Capturas (capturas/<idioma>[/claro]/NN-nome.png): 11-instrumentos 12-andamento-tom 13-afinador-instrumento
14-gravador-gravando 15-letra-estilos 16-busca 17-primeiro-uso-voz 18-aparencia 19-alto-contraste 21-partitura-grande
22-ouvir-voz. A 20-sobre NÃO é gerada: a tela Sobre cita uma instituição pelo nome (ver docs/midia.md).
Vídeo: video/demo-completo-<idioma>[-claro].mp4 (mudo, h264, 1080x1920, ~59 s).
"""
import argparse
import importlib.util
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("base", AQUI / "capturar-midia.py")
b = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(b)

# textos do que o roteiro procura, além dos de b.ESC
BUSCA = {"pt": "gra", "en": "gra", "es": "gra"}   # casa com "Maravilhosa Graça", "Amazing Grace", "Sublime Gracia"
HDR_VOZES = (540, 1319)
HDR_INSTR = (540, 1491)       # com Vozes fechada
# com a aba Ouvir rolada (swipe 1500->500): seletores de instrumento de Soprano..Baixo
SEL_INSTR = [(718, 792), (718, 952), (718, 1111), (718, 1271)]
DESTACAR = (190, 1148)
ZOOM_MAIS = (100, 325)
ZOOM_ZERO = (222, 325)
ZOOM_PASSOS = 1               # 1 passo: ~2 compassos por linha com a clave visível; 2 já corta e rola de lado
ALINHA_CENTRO = (856, 325)
DESTAQUE_LETRA = (838, 143)   # botão do marca-texto (karaokê liga/desliga)
ANDAMENTO_MENOS5 = (147, 1180)
ANDAMENTO_MAIS5 = (933, 1180)
TRANSP_MENOS = (147, 1412)
TRANSP_MAIS = (933, 1412)
ESTILO_X = {"normal": 220, "pergaminho": 540, "marinho": 850}
MODO_AUTO, MODO_ALTO = (150, 1035), (860, 1035)
ORGAO = re.compile(r"rg[aã]o|rgan", re.I)


def escolher_item_instrumento(ordem):
    """Abre o diálogo nativo de instrumento e toca no item `ordem` (0 = primeiro que não é órgão; -1 = último)."""
    time.sleep(0.8)
    itens = [(t, bnd) for t, d, bnd in b.nos() if t.startswith("    ") and not ORGAO.search(t)]
    if not itens:
        raise SystemExit("diálogo de instrumento sem itens")
    t, bnd = itens[ordem]
    b.tap(((bnd[0] + bnd[2]) // 2, (bnd[1] + bnd[3]) // 2), 0.9)


def primeiro_uso(rel, lang):
    e = b.ESC[lang]
    b.tap((540, 630), 0.6)          # tom Dó
    b.tapt(e["cont"], 1.2)
    b.tap((540, 748), 0.8)          # voz: a 1ª da lista (Soprano / Soprano / Soprano)
    b.shot(f"{rel}/17-primeiro-uso-voz.png")
    b.tapt(e["cont"], 1.2)
    b.tapt(e["agora"], 1.2)         # NÃO baixar o conteúdo


def busca(rel, lang):
    b.aba4("hinos", 1.0)
    b.tap((540, 333), 0.8)
    b.adb("shell", "input", "text", BUSCA[lang])
    time.sleep(1.2)
    b.adb("shell", "input", "keyevent", "4")   # fecha o teclado e mantém a busca
    time.sleep(1.0)
    b.shot(f"{rel}/16-busca.png")
    b.tap((975, 333), 0.8)                       # X: limpa a busca


def ouvir_cartoes(rel, lang):
    """22 (Só a minha voz em Destacar), 11 (instrumento por voz), 12 (andamento e tom)."""
    b.tap(b.HINO1, 2.0)
    b.aba3("ouvir", 1.0)
    b.tap(DESTACAR, 1.2)
    b.shot(f"{rel}/22-ouvir-voz.png")
    b.tap(HDR_VOZES, 1.0)                        # fecha Vozes (acordeão) e abre Instrumentos
    b.tap(HDR_INSTR, 1.2)
    b.swipe(540, 1500, 540, 500)
    for i, ordem in zip(range(4), (0, 1, -1, -1)):
        b.tap(SEL_INSTR[i], 0.8)
        escolher_item_instrumento(ordem)
    b.shot(f"{rel}/11-instrumentos.png")
    b.swipe(540, 600, 540, 1600, 300)            # volta ao topo
    b.tap(b.HDR_ANDAMENTO, 1.2)
    b.tap(ANDAMENTO_MENOS5, 0.5)
    b.tap(ANDAMENTO_MENOS5, 0.5)
    b.tap(TRANSP_MAIS, 0.5)
    b.tap(TRANSP_MAIS, 0.8)
    b.shot(f"{rel}/12-andamento-tom.png")
    b.tap(ANDAMENTO_MAIS5, 0.5)                  # desfaz (os cartões lembram por hino)
    b.tap(ANDAMENTO_MAIS5, 0.5)
    b.tap(TRANSP_MENOS, 0.5)
    b.tap(TRANSP_MENOS, 0.8)
    b.tap(b.VOLTAR, 1.2)


def gravando(rel):
    b.aba4("gravador", 1.0)
    b.tap(b.GRV_GRAVAR, 3.0)                     # uma gravação curta para a lista não ficar vazia
    b.tap(b.GRV_GRAVAR, 1.5)
    b.tap((603, 573), 0.6)                       # Reduzir ruído: Médio
    b.tap(b.GRV_GRAVAR, 2.6)                     # grava de novo; o cronômetro corre
    b.shot(f"{rel}/14-gravador-gravando.png")
    b.tap(b.GRV_GRAVAR, 1.2)
    b.tap((540, 573), 0.4)


def ajustes_abrir_aparencia(lang):
    e = b.ESC[lang]
    b.tap(b.ENGRENAGEM, 1.5)
    b.tapt(e["concordo"], 1.0, obrigatorio=False)   # dispensa o aviso (cita uma instituição)
    aberta = any(t in ("Modo", "Mode") for t, d, _ in b.nos())   # os cartões lembram se estavam abertos
    if not aberta:
        b.tapt(e["apar"], 1.0)


def ajustes_estilo(lang, estilo=None, modo=None, rel=None, nome=None):
    """Entra em Ajustes > Aparência, escolhe estilo e/ou modo, tira a captura `nome` (opcional) e volta."""
    ajustes_abrir_aparencia(lang)
    if modo:                                     # primeiro o modo: no Alto contraste o estilo não se aplica
        b.tap(modo, 1.2)
    if estilo:
        b.tap((ESTILO_X[estilo], 1265), 1.2)
    if nome:
        b.shot(f"{rel}/{nome}.png")
    b.tap(b.VOLTAR, 1.2)


def tocar_hino_na_aba(aba, depois=2.5):
    b.tap(b.HINO1, 2.0)
    b.aba3("ouvir", 1.0)
    b.tap(b.TOCAR, 3.0)
    b.aba3(aba, depois)


def sair_do_hino():
    b.aba3("ouvir", 1.0)
    b.tap(b.PARAR, 0.8)
    b.tap(b.VOLTAR, 1.2)


def letra_estilos(rel, lang):
    """15 (letra grande e centralizada, estilo Marinho e ouro, karaokê tocando) e 21 (partitura ampliada).
    O zoom da partitura é dado antes de tocar: com o hino tocando a tela rola atrás da nota e some a barra de zoom."""
    ajustes_estilo(lang, estilo="marinho")
    b.tap(b.HINO1, 2.0)
    b.aba3("partitura", 2.5)
    for _ in range(ZOOM_PASSOS):
        b.tap(ZOOM_MAIS, 0.9)
    b.aba3("ouvir", 1.0)
    b.tap(b.TOCAR, 3.0)
    b.aba3("letra", 2.0)
    for _ in range(3):
        b.tap(ZOOM_MAIS, 0.5)
    b.tap(ALINHA_CENTRO, 1.8)
    b.shot(f"{rel}/15-letra-estilos.png")
    b.tap(ZOOM_ZERO, 0.5)
    b.tap((733, 325), 0.5)                       # alinhamento à esquerda de novo
    b.aba3("partitura", 2.5)
    b.shot(f"{rel}/21-partitura-grande.png")
    b.aba3("ouvir", 1.0)
    b.tap(b.PARAR, 0.8)                          # parado, a barra de zoom volta ao topo
    b.aba3("partitura", 1.5)
    b.tap(ZOOM_ZERO, 0.8)
    b.aba3("ouvir", 0.8)
    b.tap(b.VOLTAR, 1.2)


def aparencia_e_contraste(rel, lang):
    ajustes_estilo(lang, estilo="pergaminho", rel=rel, nome="18-aparencia")
    ajustes_estilo(lang, modo=MODO_ALTO)
    tocar_hino_na_aba("letra", 2.2)
    b.shot(f"{rel}/19-alto-contraste.png")
    sair_do_hino()
    ajustes_estilo(lang, estilo="normal", modo=MODO_AUTO)


def afinador_instrumento(rel):
    b.aba4("afinador", 1.0)
    b.tap(b.AFN_REF, 1.5)
    b.tap(b.AFN_QUAL, 1.5)
    b.tap((727, 1247), 1.2)                      # Meu instrumento: Mi bemol (lê Lá4 quando soa Dó4)
    b.shot(f"{rel}/13-afinador-instrumento.png")
    b.tap((167, 1247), 0.8)                      # volta a Dó
    b.tap(b.AFN_REF, 0.8)


def rodada(lang, tema):
    rel = f"capturas/{lang}" + ("/claro" if tema == "claro" else "")
    print(f"== rodada 2 {lang} {tema}")
    b.iniciar_rodada(lang, tema)
    primeiro_uso(rel, lang)
    busca(rel, lang)
    ouvir_cartoes(rel, lang)
    gravando(rel)
    b.aba4("hinos", 1.0)
    letra_estilos(rel, lang)
    aparencia_e_contraste(rel, lang)
    afinador_instrumento(rel)


# ---------------------------------------------------------------- vídeo completo
SEG_REMOTO = "/sdcard/seg.mp4"


class Segmento:
    """Grava um trecho com `adb shell screenrecord` (limite do aparelho: 3 min por trecho; os nossos têm < 12 s)."""

    def __init__(self, destino):
        self.destino = destino

    def __enter__(self):
        b.adb("shell", "rm", "-f", SEG_REMOTO)
        self.p = subprocess.Popen(["adb", "-s", b.serial, "shell", "screenrecord", "--size", "1080x1920",
                                   "--bit-rate", "8000000", "--time-limit", "30", SEG_REMOTO])
        time.sleep(1.3)
        return self

    def __exit__(self, *a):
        b.adb("shell", "pkill", "-2", "screenrecord", check=False)   # só o screenrecord do aparelho
        self.p.wait(timeout=30)
        time.sleep(1.2)
        b.adb("pull", SEG_REMOTO, str(self.destino))


def preparar_video(lang):
    """Fora da gravação: primeiro uso (voz Soprano), aviso dispensado, contagem e clique ligados, partitura aquecida,
    duas gravações curtas para a lista do Gravador não ficar vazia."""
    e = b.ESC[lang]
    b.tap((540, 630), 0.6)
    b.tapt(e["cont"], 1.2)
    b.tap((540, 748), 0.8)
    b.tapt(e["cont"], 1.2)
    b.tapt(e["agora"], 1.2)
    b.aba4("gravador", 1.0)
    for _ in range(2):
        b.tap(b.GRV_GRAVAR, 3.0)
        b.tap(b.GRV_GRAVAR, 1.5)
    b.tap(b.ENGRENAGEM, 1.5)
    b.tapt(e["concordo"], 1.0, obrigatorio=False)
    b.tap(b.VOLTAR, 1.2)
    b.aba4("hinos", 1.0)
    b.tap(b.HINO1, 2.0)
    b.aba3("ouvir", 1.0)
    b.tap(b.HDR_ANDAMENTO, 1.0)
    b.swipe(540, 1500, 540, 500)
    b.tap((835, 612), 0.8)                     # contagem antes de tocar
    b.tap((835, 761), 0.8)                     # clique durante o hino
    b.aba3("partitura", 3.0)                   # aquece a partitura (evita o "Carregando" no vídeo)
    b.aba3("ouvir", 0.8)
    b.swipe(540, 600, 540, 1600, 300)          # volta ao topo
    b.tap(b.HDR_ANDAMENTO, 0.8)                # fecha Andamento e Tom (o vídeo o abre)
    b.tap(b.VOLTAR, 1.2)


def cena_lista():
    time.sleep(1.0)
    b.tap((540, 333), 0.7)
    b.adb("shell", "input", "text", "gra")
    time.sleep(1.4)
    b.adb("shell", "input", "keyevent", "4")
    time.sleep(1.3)
    b.tap((975, 333), 0.7)


def cena_abrir_ouvir():
    b.tap(b.HINO1, 1.8)                        # abre o hino (aba Ouvir)
    b.tap(DESTACAR, 1.4)                       # Só a minha voz: Destacar (a voz marcada é a do primeiro uso)
    b.tap(b.HDR_ANDAMENTO, 1.0)                # Andamento e Tom (só muda com o hino parado)
    b.tap(ANDAMENTO_MENOS5, 0.6)
    b.tap(ANDAMENTO_MENOS5, 0.6)
    b.tap(TRANSP_MAIS, 0.6)
    b.tap(TRANSP_MAIS, 1.4)


def cena_tocar():
    b.tap(b.TOCAR, 4.0)                        # contagem de entrada e clique; depois o som entra


def cena_letra():
    b.aba3("letra", 4.5)                       # karaokê


def cena_partitura():
    b.aba3("partitura", 4.2)


def cena_afinador():
    b.aba4("afinador", 0.9)
    b.tap(b.AFN_REF, 2.0)                      # nota de referência tocando
    b.tap(b.AFN_QUAL, 3.0)                     # Qual nota é essa? / Meu instrumento


def cena_metronomo():
    b.aba4("metronomo", 1.0)
    b.tap(b.MET_6, 0.9)                        # compasso 6/8
    b.tap(b.MET_INICIAR, 4.5)


def cena_gravador():
    b.aba4("gravador", 1.0)
    b.tap(b.GRV_GRAVAR, 4.0)                   # gravando, cronômetro correndo
    b.tap(b.GRV_GRAVAR, 2.4)                   # para: a gravação entra na lista


def cena_ajustes(lang):
    b.tap(b.ENGRENAGEM, 1.4)
    b.tapt(b.ESC[lang]["apar"], 1.4)
    b.tap((ESTILO_X["pergaminho"], 1265), 1.6)
    b.tap((ESTILO_X["marinho"], 1265), 1.6)
    b.tap((MODO_ALTO[0], MODO_ALTO[1]), 1.4)
    b.tap(MODO_AUTO, 0.6)
    b.tap((ESTILO_X["normal"], 1265), 1.4)


def video_completo(lang, tema):
    """Os trechos do screenrecord ficam numa pasta temporária, apagada mesmo se algo falhar no meio."""
    with tempfile.TemporaryDirectory(prefix="trechos-") as t:
        gravar_video_completo(lang, tema, Path(t))


def gravar_video_completo(lang, tema, tmp):
    nome = f"demo-completo-{lang}" + ("-claro" if tema == "claro" else "")
    print(f"== vídeo {nome}")
    destino = b.saida / "video"
    destino.mkdir(parents=True, exist_ok=True)
    b.iniciar_rodada(lang, tema)
    preparar_video(lang)
    cenas = [("01-lista", cena_lista), ("02-ouvir", cena_abrir_ouvir), ("03-tocar", cena_tocar),
             ("04-letra", cena_letra), ("05-partitura", cena_partitura), ("06-afinador", cena_afinador),
             ("07-metronomo", cena_metronomo), ("08-gravador", cena_gravador),
             ("09-ajustes", lambda: cena_ajustes(lang))]
    arquivos, durs = [], []
    for nome_cena, fn in cenas:
        if nome_cena == "06-afinador":              # fora da gravação: para o hino e volta à lista
            b.aba3("ouvir", 0.8)
            b.tap(b.PARAR, 0.8)
            b.tap(b.VOLTAR, 1.2)
        if nome_cena == "09-ajustes":
            b.aba4("hinos", 1.0)
        arq = tmp / f"{nome_cena}.mp4"
        t0 = time.time()
        with Segmento(arq):
            t0 = time.time()
            fn()
            durs.append(1.3 + time.time() - t0)
        arquivos.append(arq)
    # junta: corta 0,5 s do início de cada trecho (arranque do screenrecord) e recodifica em h264
    lista = tmp / "lista.txt"
    partes = []
    for arq, dur in zip(arquivos, durs):
        # o screenrecord só grava quando a tela muda: o trecho final parado some; repõe repetindo o último quadro
        real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                     "csv=p=0", str(arq)], capture_output=True, text=True).stdout)
        pad = max(0.0, dur - real)
        parte = arq.with_suffix(".ok.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.5", "-i", str(arq), "-an", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-vf", f"scale=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration={pad:.2f}", "-crf", "22", "-preset", "slow",
                        str(parte)], check=True)
        partes.append(parte)
    lista.write_text("".join(f"file '{p}'\n" for p in partes))
    final = destino / f"{nome}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", "-preset", "slow",
                    "-movflags", "+faststart", str(final)], check=True)
    b.tap(b.PARAR, 0.3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apk", default="app-1.3.0-x86_64.apk")
    ap.add_argument("--saida", default=".")
    ap.add_argument("--idiomas", default="pt,en,es")
    ap.add_argument("--temas", default="escuro,claro")
    ap.add_argument("--serial", default=b.serial)
    ap.add_argument("--sem-preparar", action="store_true")
    ap.add_argument("--so", choices=["capturas", "video", "21"], default=None)
    a = ap.parse_args()
    temas, idiomas = a.temas.split(","), a.idiomas.split(",")
    if not set(temas) <= {"escuro", "claro"}:
        ap.error(f"--temas aceita só escuro e claro (recebeu {a.temas!r})")
    if not set(idiomas) <= set(b.ESC):
        ap.error(f"--idiomas aceita só {','.join(b.ESC)} (recebeu {a.idiomas!r})")
    if not a.sem_preparar and not Path(a.apk).is_file():
        ap.error(f"APK não encontrado: {a.apk} (use --apk, ou --sem-preparar com o app já instalado)")
    b.serial = a.serial
    b.saida = Path(a.saida)
    if not a.sem_preparar:
        b.preparar_emulador(a.apk)
    try:
        for tema in temas:
            for lang in idiomas:
                if a.so == "21":                      # só refaz a 21 (zoom da partitura)
                    rel = f"capturas/{lang}" + ("/claro" if tema == "claro" else "")
                    b.iniciar_rodada(lang, tema)
                    primeiro_uso(rel, lang)
                    b.aba4("hinos", 1.0)
                    letra_estilos(rel, lang)
                    continue
                if a.so != "video":
                    rodada(lang, tema)
                if a.so not in ("capturas", "21"):
                    video_completo(lang, tema)
    finally:
        if not a.sem_preparar:
            b.restaurar_emulador()


if __name__ == "__main__":
    sys.path.insert(0, str(AQUI))
    main()
