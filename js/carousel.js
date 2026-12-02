(() => {
  "use strict";
  // Carrossel de capturas, no padrão do Carousel do PrimeVue v4 (botões anterior/próximo, indicadores, circular, autoplay).
  // Sem JavaScript, o HTML é uma faixa com rolagem horizontal. Aqui: o viewport corta e a lista anda com transform.
  const raiz = document.querySelector(".p-carousel");
  if (!raiz) return;
  const viewport = raiz.querySelector(".p-carousel-viewport");
  const lista = raiz.querySelector(".p-carousel-item-list");
  const itens = [...raiz.querySelectorAll(".p-carousel-item")];
  const ant = raiz.querySelector(".p-carousel-prev-button");
  const prox = raiz.querySelector(".p-carousel-next-button");
  const rodape = raiz.querySelector(".p-carousel-footer");
  const indicadores = raiz.querySelector(".p-carousel-indicator-list");
  if (!viewport || !lista || !rodape || !indicadores || itens.length < 2) return;

  const INTERVALO = 4000; // autoplayInterval do PrimeVue
  const reduzir = window.matchMedia("(prefers-reduced-motion: reduce)");
  const larguras = [window.matchMedia("(min-width: 760px)"), window.matchMedia("(min-width: 520px)")];
  let n = 1;           // itens visíveis (numVisible): 3, 2 ou 1 conforme a largura
  let pos = 0;         // primeiro item visível
  let pausadoPelaPessoa = reduzir.matches; // com movimento reduzido, só gira se a pessoa pedir
  let mouse = false;   // mouse dentro
  let foco = false;    // foco do teclado dentro
  let tocando = false; // dedo na tela
  let visivel = true;
  let timer = null;
  let botoes = [];

  // matchMedia().addEventListener não existe no Safari < 14 (lá é addListener).
  const escutar = (m, fn) => (m.addEventListener ? m.addEventListener("change", fn) : m.addListener(fn));

  const max = () => Math.max(0, itens.length - n);
  const parado = () => pausadoPelaPessoa || mouse || foco || tocando || !visivel || document.hidden || max() === 0;

  // Padrão WAI: a região só anuncia a troca (polite) quando não gira sozinha.
  function atualizarLive() { lista.setAttribute("aria-live", timer ? "off" : "polite"); }

  function atualizar() {
    lista.style.transform = `translateX(${(-pos * 100) / n}%)`;
    itens.forEach((item, i) => {
      if (i >= pos && i < pos + n) item.removeAttribute("aria-hidden"); else item.setAttribute("aria-hidden", "true");
    });
    botoes.forEach((b, i) => {
      b.parentElement.classList.toggle("p-carousel-indicator-active", i === pos);
      if (i === pos) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
    });
    precarregar();
  }

  // As imagens são lazy, mas as dos slides que ainda vão entrar precisam estar prontas antes da animação (senão aparece a caixa
  // vazia). As do tema escondido (display: none) ficam de fora: não baixam.
  function precarregar() {
    raiz.querySelectorAll("img").forEach((img) => { if (img.offsetParent !== null) img.loading = "eager"; });
  }

  function ir(destino) { pos = Math.min(Math.max(destino, 0), max()); atualizar(); }
  // Circular: depois do último volta ao primeiro (e antes do primeiro vai ao último).
  function proximo() { ir(pos >= max() ? 0 : pos + 1); }
  function anterior() { ir(pos <= 0 ? max() : pos - 1); }

  function parar() { if (timer) { clearInterval(timer); timer = null; } }
  function iniciar() {
    parar();
    if (!parado()) timer = setInterval(proximo, INTERVALO);
    atualizarLive();
  }

  // Os indicadores só mudam de quantidade com o número de itens visíveis; o botão de pausa é criado uma vez (não perde o foco).
  function montarIndicadores() {
    if (botoes.length === max() + 1) return;
    indicadores.replaceChildren();
    botoes = [];
    for (let i = 0; i <= max(); i++) {
      const li = document.createElement("li");
      const b = document.createElement("button");
      b.type = "button";
      b.className = "p-carousel-indicator-button";
      b.setAttribute("aria-label", raiz.dataset.ir.replace("{n}", String(i + 1)));
      b.addEventListener("click", () => { ir(i); iniciar(); });
      li.appendChild(b);
      indicadores.appendChild(li);
      botoes.push(b);
    }
  }

  const pausa = document.createElement("button");
  pausa.type = "button";
  pausa.className = "p-carousel-pause";
  pausa.setAttribute("aria-controls", lista.id || (lista.id = "carrossel-lista"));
  function rotuloPausa() {
    const girando = !pausadoPelaPessoa;
    const texto = girando ? raiz.dataset.pausar : raiz.dataset.tocar;
    pausa.setAttribute("aria-label", texto);
    pausa.setAttribute("title", texto);
    pausa.innerHTML = girando
      ? '<svg width="1rem" height="1rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>'
      : '<svg width="1rem" height="1rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 5v14l11-7z"/></svg>';
  }
  pausa.addEventListener("click", () => { pausadoPelaPessoa = !pausadoPelaPessoa; rotuloPausa(); iniciar(); });
  rodape.appendChild(pausa);
  rotuloPausa();

  function medir() {
    n = Math.min(larguras[0].matches ? 3 : larguras[1].matches ? 2 : 1, itens.length);
    raiz.style.setProperty("--n", String(n));
    montarIndicadores();
    // Sem páginas para trocar (itens <= visíveis), não há o que navegar: esconde os controles.
    const navegavel = max() > 0;
    [ant, prox, indicadores, pausa].forEach((el) => { if (el) el.hidden = !navegavel; });
    ir(pos);
    iniciar();
  }

  // Tudo registrado antes de ativar (se algo falhar antes daqui, o HTML continua sendo a faixa rolável).
  if (ant) ant.addEventListener("click", () => { anterior(); iniciar(); });
  if (prox) prox.addEventListener("click", () => { proximo(); iniciar(); });
  viewport.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); anterior(); iniciar(); }
    else if (e.key === "ArrowRight") { e.preventDefault(); proximo(); iniciar(); }
  });

  // Toque: arrastar para o lado (e mais para o lado do que para cima/baixo: rolar a página não troca o slide).
  let x0 = null, y0 = null;
  viewport.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; tocando = true; iniciar(); }, { passive: true });
  const fimToque = (e, navegar) => {
    if (navegar && x0 !== null) {
      const dx = e.changedTouches[0].clientX - x0;
      const dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 40 && Math.abs(dx) > 1.5 * Math.abs(dy)) { if (dx < 0) proximo(); else anterior(); }
    }
    x0 = y0 = null;
    tocando = false;
    iniciar();
  };
  viewport.addEventListener("touchend", (e) => fimToque(e, true));
  viewport.addEventListener("touchcancel", (e) => fimToque(e, false));

  // Pausa enquanto o mouse ou o foco do teclado estão dentro (WCAG 2.2.2), e quando a aba ou o carrossel saem da tela.
  // Duas flags separadas: sair de um não religa o outro. O mouse emulado depois de um toque não conta.
  raiz.addEventListener("mouseenter", () => { if (!tocando) { mouse = true; iniciar(); } });
  raiz.addEventListener("mouseleave", () => { mouse = false; iniciar(); });
  raiz.addEventListener("focusin", () => { foco = true; iniciar(); });
  raiz.addEventListener("focusout", () => { setTimeout(() => { foco = raiz.matches(":focus-within"); iniciar(); }, 0); });
  document.addEventListener("visibilitychange", iniciar);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver((entradas) => { visivel = entradas[0].isIntersecting; iniciar(); }, { threshold: 0.3 }).observe(raiz);
  }
  larguras.forEach((m) => escutar(m, medir));
  escutar(reduzir, () => { if (reduzir.matches) { pausadoPelaPessoa = true; rotuloPausa(); iniciar(); } });
  // Ao trocar o tema aparecem as imagens do outro tema: precisam carregar (a classe dark-mode do <html>).
  new MutationObserver(precarregar).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });

  raiz.classList.add("p-carousel-js");
  medir();
})();
