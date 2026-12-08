(() => {
  "use strict";
  // Vídeo de demonstração: mudo, em loop, sem controles do navegador. Só *toca* quando entra na tela (o arquivo baixa na carga, preload="auto"),
  // não começa sozinho com prefers-reduced-motion, e há sempre um botão de pausa (WCAG 2.2.2). Sem JavaScript, o vídeo
  // fica com os controles do navegador e o poster.
  // Com as duas versões de tema há dois <video> (.so-escuro e .so-claro, um escondido pelo CSS): ao trocar o tema, o que
  // estava tocando passa para o outro, no mesmo ponto.
  const videos = [...document.querySelectorAll("video.demo-video")];
  const botao = document.getElementById("video-btn");
  if (!videos.length || !botao) return;

  const reduzir = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let pausadoPelaPessoa = reduzir; // com movimento reduzido, só toca se a pessoa pedir
  let falhou = false;

  // O vídeo do tema atual: o que está à mostra (o outro tem display: none).
  const ativo = () => videos.find((v) => v.offsetParent !== null) || videos[0];

  videos.forEach((v) => v.removeAttribute("controls"));
  botao.hidden = false;

  // O botão é o "queixo" do card do vídeo: ícone + texto.
  const ICONE_PAUSAR = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
  const ICONE_TOCAR = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 5v14l11-7z"/></svg>';

  function rotulo() {
    const tocando = !ativo().paused;
    botao.innerHTML = tocando ? ICONE_PAUSAR : ICONE_TOCAR; // SVG literal, sem dado externo
    const texto = document.createElement("span");
    texto.textContent = tocando ? botao.dataset.pausar : botao.dataset.tocar;
    botao.appendChild(texto);
  }

  // Ponto de reprodução a aplicar no vídeo que acabou de ficar à mostra (vale quando os metadados chegarem).
  function aplicarPendente(ev) {
    const v = ev.target;
    if (v.dataset.t) { try { v.currentTime = Number(v.dataset.t); } catch (e) {} delete v.dataset.t; }
  }

  function semBotao() {
    falhou = true;
    botao.hidden = true;
    videos.forEach((v) => { v.controls = true; });
  }

  function tocar(v) {
    v.preload = "auto";
    const p = v.play();
    // Autoplay recusado pelo navegador é normal (o botão continua valendo); qualquer outro erro devolve os controles nativos.
    if (p && p.catch) p.catch((e) => { if (e && e.name !== "NotAllowedError") semBotao(); });
  }

  botao.addEventListener("click", () => {
    const v = ativo();
    if (v.paused) { pausadoPelaPessoa = false; tocar(v); } else { pausadoPelaPessoa = true; v.pause(); }
  });
  videos.forEach((v) => {
    // Falha só conta no vídeo à mostra (o outro tema pode nem ter sido pedido); vale também para falha nos <source>.
    v.addEventListener("error", (ev) => { if (ev.currentTarget === ativo() && (ev.target === ev.currentTarget ? ev.currentTarget.networkState === HTMLMediaElement.NETWORK_NO_SOURCE : ev.target === ev.currentTarget.querySelector("source:last-of-type"))) semBotao(); }, true);
    v.addEventListener("loadedmetadata", aplicarPendente);
    v.addEventListener("play", rotulo);
    v.addEventListener("pause", rotulo);
  });
  rotulo();

  let anterior = ativo();
  // Troca de tema (a classe dark-mode do <html>): o vídeo que tocava passa para o outro, no mesmo ponto.
  new MutationObserver(() => {
    const atual = ativo();
    if (atual === anterior) return;
    const tocava = !anterior.paused;
    const t = anterior.currentTime;
    anterior.pause();
    if (!falhou) {
      atual.dataset.t = String(t);
      if (atual.readyState >= 1) aplicarPendente({ target: atual });
      if (tocava) tocar(atual);
    }
    anterior = atual;
    rotulo();
  }).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });

  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entradas) => {
      for (const e of entradas) {
        if (e.target !== ativo()) continue;
        if (e.isIntersecting && !pausadoPelaPessoa && !falhou) tocar(e.target);
        else if (!e.isIntersecting && !e.target.paused) e.target.pause();
      }
    }, { threshold: 0.5 });
    videos.forEach((v) => io.observe(v));
  }
})();
