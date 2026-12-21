#!/usr/bin/env python3
"""Captura de mídia (capturas e vídeo) do Biblioteca Musical no emulador Android.

Uso:  python3 capturar-midia.py [--apk CAMINHO.apk] [--saida PASTA] [--idiomas pt,en,es] [--temas escuro,claro]
                                [--so capturas|video] [--serial emulator-5554]

Pré-requisitos: ver docs/midia.md (adb, emulador 1080x1920 já ligado, ffmpeg).
Por rodada (idioma x tema): limpa os dados do app, define idioma (por app) e tema (do sistema),
passa pelo primeiro uso (opções padrão, sem baixar nada), grava 3 trechos, e captura as telas na ordem
01..10, mais extras e o vídeo. Não baixa o hinário completo.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PKG = "app.bibliotecamusical"
ESC = {  # textos que a automação procura na tela, por idioma
    "pt": dict(loc="pt-BR", cont="Continuar", agora="Agora não", concordo="Concordo", salvar="Salvar",
               cond="Conteúdo", apar="Aparência", nome="Ensaio%sda%sestrofe%s1"),
    "en": dict(loc="en-US", cont="Continue", agora="Not now", concordo="I agree", salvar="Save",
               cond="Content", apar="Appearance", nome="Verse%s1%srehearsal"),
    "es": dict(loc="es-419", cont="Continuar", agora="Ahora no", concordo="De acuerdo", salvar="Guardar",
               cond="Contenido", apar="Apariencia", nome="Ensayo%sde%sla%sestrofa%s1"),
}
# Coordenadas (tela 1080x1920). Ver docs/midia.md.
TAB4 = {"hinos": (135, 1790), "afinador": (405, 1790), "gravador": (675, 1790), "metronomo": (945, 1790)}
TAB3 = {"ouvir": (180, 1790), "letra": (540, 1790), "partitura": (900, 1790)}
VOLTAR = (80, 142)
ENGRENAGEM = (975, 137)
HINO1 = (500, 520)
TOCAR = (460, 386)          # Tocar/Pausar (aba Ouvir)
PARAR = (865, 386)          # Parar (aba Ouvir, tocando)
LACO = (540, 850)           # botão repetir trecho (aba Ouvir, tocando/pausado)
ACELERAR = (630, 980)       # interruptor Acelerar (com o laço marcado)
HDR_ANDAMENTO = (540, 975)  # cabeçalho "Andamento e Tom" (parado)
HDR_VOZES = (540, 1319)     # cabeçalho "Vozes" (parado, Andamento fechado)
AFN_REF = (205, 328)        # tocar a nota de referência
AFN_QUAL = (540, 893)       # cabeçalho "Qual nota é essa?"
MET_6 = (645, 741)          # compasso 6 (composto)
MET_INICIAR = (465, 327)
GRV_GRAVAR = (540, 328)
GRV_LAPIS_1 = (422, 1478)
GRV_ESTRELA_1 = (940, 1293)

serial = "emulator-5554"
saida = Path(".")


def adb(*a, check=True, text=True, **kw):
    return subprocess.run(["adb", "-s", serial, *a], check=check, text=text, capture_output=True, **kw)


def sh(cmd):
    return adb("shell", cmd).stdout


def tap(xy, espera=0.8):
    adb("shell", "input", "tap", str(xy[0]), str(xy[1]))
    time.sleep(espera)


def swipe(x1, y1, x2, y2, ms=400, espera=0.8):
    adb("shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(ms))
    time.sleep(espera)


def shot(rel):
    p = saida / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["adb", "-s", serial, "exec-out", "screencap", "-p"], capture_output=True, check=True)
    p.write_bytes(r.stdout)
    print("  captura", rel)


def nos():
    adb("shell", "uiautomator", "dump", "/sdcard/u.xml")
    xml = adb("exec-out", "cat", "/sdcard/u.xml").stdout
    for m in re.finditer(r"<node [^>]*>", xml):
        n = m.group(0)
        t = re.search(r' text="([^"]*)"', n).group(1)
        d = re.search(r'content-desc="([^"]*)"', n).group(1)
        b = list(map(int, re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n).groups()))
        yield t, d, b


def achar(texto):
    """Centro do 1º elemento cujo texto (ou descrição) é exatamente `texto`."""
    for _ in range(4):  # a árvore de acessibilidade do WebView pode vir vazia logo após abrir o app
        for t, d, b in nos():
            if t == texto or d == texto or t.startswith(texto + " "):
                return ((b[0] + b[2]) // 2, (b[1] + b[3]) // 2)
        time.sleep(1.0)
    return None


def tapt(texto, espera=0.8, obrigatorio=True):
    xy = achar(texto)
    if xy is None:
        if obrigatorio:
            raise SystemExit(f"não achei na tela: {texto!r}")
        return False
    tap(xy, espera)
    return True


def aba4(n, espera=1.0):
    tap(TAB4[n], espera)


def aba3(n, espera=1.0):
    tap(TAB3[n], espera)


# ---------------------------------------------------------------- preparação
def preparar_emulador(apk):
    adb("shell", "wm", "size", "1080x1920")
    adb("shell", "settings", "put", "global", "sysui_demo_allowed", "1")

    def demo(*a):
        adb("shell", "am", "broadcast", "-a", "com.android.systemui.demo", *a)
    demo("-e", "command", "enter")
    demo("-e", "command", "clock", "-e", "hhmm", "0941")
    demo("-e", "command", "battery", "-e", "level", "100", "-e", "plugged", "false")
    demo("-e", "command", "network", "-e", "wifi", "show", "-e", "level", "4", "-e", "fully", "true")
    demo("-e", "command", "network", "-e", "mobile", "hide")
    demo("-e", "command", "notifications", "-e", "visible", "false")
    adb("uninstall", PKG, check=False)
    adb("install", str(apk))


def restaurar_emulador():
    adb("shell", "am", "broadcast", "-a", "com.android.systemui.demo", "-e", "command", "exit")
    adb("shell", "settings", "put", "global", "sysui_demo_allowed", "0")
    adb("shell", "wm", "size", "reset")
    adb("shell", "cmd", "uimode", "night", "auto")
    adb("shell", "cmd", "locale", "set-app-locales", PKG, "--locales", "")


def iniciar_rodada(lang, tema):
    adb("shell", "am", "force-stop", PKG)
    adb("shell", "pm", "clear", PKG)
    adb("shell", "pm", "grant", PKG, "android.permission.RECORD_AUDIO")
    adb("shell", "pm", "grant", PKG, "android.permission.POST_NOTIFICATIONS")
    adb("shell", "cmd", "locale", "set-app-locales", PKG, "--locales", ESC[lang]["loc"])
    adb("shell", "cmd", "uimode", "night", "yes" if tema == "escuro" else "no")
    adb("shell", "am", "start", "-n", f"{PKG}/.MainActivity")
    time.sleep(5)


# ---------------------------------------------------------------- telas
def primeiro_uso(rel, lang):
    e = ESC[lang]
    tap((540, 630), 0.6)                       # tom C (padrão)
    shot(f"{rel}/09-primeiro-uso.png")
    tapt(e["cont"], 1.2)
    shot(f"{rel}/extras/09b-primeiro-uso-voz.png")   # voz: "prefiro não dizer" (padrão)
    tapt(e["cont"], 1.2)
    shot(f"{rel}/extras/09c-primeiro-uso-baixar.png")
    tapt(e["agora"], 1.2)                      # NÃO baixar o conteúdo


def gravador(rel, lang):
    e = ESC[lang]
    aba4("gravador", 1.0)
    for _ in range(3):
        tap(GRV_GRAVAR, 3.5)
        tap(GRV_GRAVAR, 1.5)
    tap(GRV_LAPIS_1, 1.5)                      # renomear a 1ª (a mais nova)
    adb("shell", "input", "text", e["nome"])
    time.sleep(0.5)
    tapt(e["salvar"], 1.5)
    # favoritar a 2ª: rolar um pouco e tocar na 2ª estrela
    swipe(540, 1500, 540, 1100)
    estrelas = []
    for _ in range(4):  # a árvore do WebView pode vir vazia: tenta de novo antes de desistir
        estrelas = sorted(b for t, d, b in nos() if t == "☆" or d in ("☆",))
        if len(estrelas) >= 2:
            break
        time.sleep(1.0)
    if len(estrelas) < 2:
        raise SystemExit("não achei a 2ª estrela de favoritar no Gravador (a captura 06 prometeria uma favorita)")
    b = estrelas[1]
    tap(((b[0] + b[2]) // 2, (b[1] + b[3]) // 2), 1.0)
    swipe(540, 700, 540, 1700)
    time.sleep(0.8)
    shot(f"{rel}/06-gravador.png")


def tocando_letra_partitura(rel):
    tap(HINO1, 2.0)
    aba3("ouvir", 1.0)
    tap(TOCAR, 3.0)                            # toca (sem contagem ainda)
    aba3("letra", 2.2)
    shot(f"{rel}/02-letra-karaoke.png")
    aba3("partitura", 2.5)
    shot(f"{rel}/03-partitura.png")
    aba3("ouvir", 1.0)


def ouvir(rel):
    # laço: marca início e fim enquanto toca; liga Acelerar
    tap(LACO, 2.5)
    tap(LACO, 1.0)
    tap(ACELERAR, 1.2)
    time.sleep(1.5)
    shot(f"{rel}/07-ouvir.png")
    # Vozes aberta (volume por voz) e instrumentos, num extra
    tap(PARAR, 1.0)
    tap(LACO, 1.0)  # (se o laço seguir ligado, desliga)


def contagem(rel):
    tap(HDR_ANDAMENTO, 1.0)
    swipe(540, 1500, 540, 500)
    tap((835, 612), 0.8)                       # contagem
    tap((835, 761), 0.8)                       # clique
    tap((965, 612), 1.0)                       # ⓘ da contagem
    shot(f"{rel}/08-contagem.png")
    tap(VOLTAR, 1.2)                           # volta à lista (as abas de 4 só existem fora do hino)


def afinador(rel):
    aba4("afinador", 1.0)
    tap(AFN_REF, 1.5)
    tap(AFN_QUAL, 1.5)
    shot(f"{rel}/04-afinador.png")
    tap(AFN_REF, 0.8)


def metronomo(rel):
    aba4("metronomo", 1.0)
    tap(MET_6, 0.8)
    tap(MET_INICIAR, 2.4)
    shot(f"{rel}/05-metronomo.png")
    tap(MET_INICIAR, 0.8)


def ajustes(rel, lang):
    e = ESC[lang]
    tap(ENGRENAGEM, 1.5)
    tapt(e["concordo"], 1.0, obrigatorio=False)   # dispensa o aviso (cita uma instituição)
    tapt(e["cond"], 1.0)
    shot(f"{rel}/10-ajustes.png")
    tapt(e["cond"], 0.8)
    tapt(e["apar"], 1.0)
    shot(f"{rel}/extras/10b-ajustes-aparencia.png")
    tap(VOLTAR, 1.2)


def lista(rel):
    aba4("hinos", 1.0)
    shot(f"{rel}/01-lista.png")


def video(lang, tema):
    """Vídeo mudo de ~20 s: lista -> abre o hino -> Tocar com contagem -> letra com karaokê -> Ouvir -> partitura."""
    global saida
    destino = saida / "video"
    destino.mkdir(parents=True, exist_ok=True)
    nome = f"demo-{lang}" + ("-claro" if tema == "claro" else "")
    print(f"== vídeo {nome}")
    iniciar_rodada(lang, tema)
    real = saida
    descarte = Path(tempfile.mkdtemp(prefix="capturar-midia-"))
    saida = descarte  # as capturas do preparo não interessam
    try:
        primeiro_uso("x", lang)
        tap(HINO1, 2.0)                                    # prepara: contagem e clique ligados
        tap(HDR_ANDAMENTO, 1.0)
        swipe(540, 1500, 540, 500)
        tap((835, 612), 0.8)
        tap((835, 761), 0.8)
        aba3("partitura", 3.0)                             # aquece a partitura (evita o "Carregando" no vídeo)
        aba3("ouvir", 0.8)
        tap(VOLTAR, 1.2)
    finally:
        saida = real
        shutil.rmtree(descarte, ignore_errors=True)
    adb("shell", "rm", "-f", "/sdcard/demo.mp4")
    rec = subprocess.Popen(["adb", "-s", serial, "shell", "screenrecord", "--size", "1080x1920",
                            "--bit-rate", "8000000", "--time-limit", "40", "/sdcard/demo.mp4"])
    time.sleep(1.5)
    time.sleep(2.0)                                        # lista
    tap(HINO1, 1.5)                                        # abre o hino (aba Ouvir)
    tap(TOCAR, 3.2)                                        # contagem de entrada e o som entra
    aba3("letra", 5.0)                                     # karaokê tocando
    aba3("ouvir", 3.0)                                     # Ouvir (tocando)
    aba3("partitura", 5.0)                                 # partitura com compasso e nota em destaque
    adb("shell", "input", "tap", str(PARAR[0]), "1")      # (sem efeito na partitura; só para dar tempo)
    time.sleep(0.5)
    adb("shell", "pkill", "-2", "screenrecord", check=False)  # encerra a gravação do próprio vídeo (no aparelho)
    try:
        rec.wait(timeout=30)
    except subprocess.TimeoutExpired:
        rec.kill()
        raise SystemExit("o screenrecord não encerrou em 30 s")
    time.sleep(1.5)
    bruto = destino / f"{nome}.bruto.mp4"
    adb("pull", "/sdcard/demo.mp4", str(bruto))
    final = destino / f"{nome}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(bruto), "-t", "24", "-an", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-vf", "scale=1080:1920,fps=30", "-crf", "23", "-preset", "slow",
                    "-movflags", "+faststart", str(final)], check=True)
    bruto.unlink()
    aba3("ouvir", 0.5)
    tap(PARAR, 0.5)


def rodada(lang, tema):
    rel = f"capturas/{lang}" + ("/claro" if tema == "claro" else "")
    print(f"== {lang} {tema}")
    iniciar_rodada(lang, tema)
    primeiro_uso(rel, lang)
    gravador(rel, lang)
    aba4("hinos", 1.0)
    tocando_letra_partitura(rel, )
    ouvir(rel)
    contagem(rel)
    afinador(rel)
    metronomo(rel)
    ajustes(rel, lang)
    tap(HINO1, 1.5)
    tap(VOLTAR, 1.0)
    lista(rel)


def main():
    global serial, saida
    ap = argparse.ArgumentParser()
    ap.add_argument("--apk", default="app-1.3.0-x86_64.apk")
    ap.add_argument("--saida", default=".")
    ap.add_argument("--idiomas", default="pt,en,es")
    ap.add_argument("--temas", default="escuro,claro")
    ap.add_argument("--serial", default=serial)
    ap.add_argument("--sem-preparar", action="store_true")
    ap.add_argument("--so", choices=["capturas", "video"], default=None)
    a = ap.parse_args()
    serial = a.serial
    saida = Path(a.saida)
    temas, idiomas = a.temas.split(","), a.idiomas.split(",")
    if not set(temas) <= {"escuro", "claro"}:
        ap.error(f"--temas aceita só escuro e claro (recebeu {a.temas!r})")
    if not set(idiomas) <= set(ESC):
        ap.error(f"--idiomas aceita só {','.join(ESC)} (recebeu {a.idiomas!r})")
    try:
        if not a.sem_preparar:
            preparar_emulador(a.apk)
        for tema in temas:
            for lang in idiomas:
                if a.so != "video":
                    rodada(lang, tema)
                if a.so != "capturas":
                    video(lang, tema)
    finally:
        if not a.sem_preparar:
            restaurar_emulador()


if __name__ == "__main__":
    main()
