(() => {
  "use strict";
  // Vídeo de demonstração: mudo, em loop, sem controles do navegador. Só começa quando entra na tela (nada baixa antes),
  // não começa sozinho com prefers-reduced-motion, e há sempre um botão de pausa (WCAG 2.2.2). Sem JavaScript, o vídeo
  // fica com os controles do navegador e o poster.
  const video = document.getElementById("demo");
  const botao = document.getElementById("video-btn");
  if (!video || !botao) return;

  const reduzir = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let pausadoPelaPessoa = reduzir; // com movimento reduzido, só toca se a pessoa pedir

  video.removeAttribute("controls");
  botao.hidden = false;

  function rotulo() {
    const tocando = !video.paused;
    botao.textContent = tocando ? botao.dataset.pausar : botao.dataset.tocar;
  }

  function semBotao() {
    botao.hidden = true;
    video.controls = true;
  }

  function tocar() {
    video.preload = "auto";
    const p = video.play();
    // Autoplay recusado pelo navegador é normal (o botão continua valendo); qualquer outro erro devolve os controles nativos.
    if (p && p.catch) p.catch((e) => { if (e && e.name !== "NotAllowedError") semBotao(); });
  }

  botao.addEventListener("click", () => {
    if (video.paused) { pausadoPelaPessoa = false; tocar(); } else { pausadoPelaPessoa = true; video.pause(); }
  });
  video.addEventListener("error", semBotao, true); // vale também para falha nos <source>
  video.addEventListener("play", rotulo);
  video.addEventListener("pause", rotulo);
  rotulo();

  if ("IntersectionObserver" in window) {
    new IntersectionObserver((entradas) => {
      for (const e of entradas) {
        if (e.isIntersecting && !pausadoPelaPessoa) tocar();
        else if (!e.isIntersecting && !video.paused) video.pause();
      }
    }, { threshold: 0.5 }).observe(video);
  }
})();
