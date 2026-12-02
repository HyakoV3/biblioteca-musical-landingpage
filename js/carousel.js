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
  const indicadores = raiz.querySelector(".p-carousel-indicator-list");
  if (!viewport || !lista || itens.length < 2) return;

  const INTERVALO = 4000; // autoplayInterval do PrimeVue
  const reduzir = window.matchMedia("(prefers-reduced-motion: reduce)");
  const larguras = [window.matchMedia("(min-width: 760px)"), window.matchMedia("(min-width: 520px)")];
  let n = 1;           // itens visíveis (numVisible): 3, 2 ou 1 conforme a largura
  let pos = 0;         // primeiro item visível
  let pausadoPelaPessoa = reduzir.matches; // com movimento reduzido, só gira se a pessoa pedir
  let emFoco = false;  // mouse ou teclado dentro do carrossel
  let visivel = true;
  let timer = null;
  let botoes = [];
  let pausa = null;

  const max = () => Math.max(0, itens.length - n);

  function visiveis() { return itens.map((_, i) => i >= pos && i < pos + n); }

  function atualizar() {
    lista.style.transform = `translateX(${(-pos * 100) / n}%)`;
    visiveis().forEach((v, i) => {
      if (v) itens[i].removeAttribute("aria-hidden"); else itens[i].setAttribute("aria-hidden", "true");
    });
    botoes.forEach((b, i) => {
      b.parentElement.classList.toggle("p-carousel-indicator-active", i === pos);
      if (i === pos) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
    });
  }

  function ir(destino) { pos = Math.min(Math.max(destino, 0), max()); atualizar(); }
  // Circular: depois do último volta ao primeiro (e antes do primeiro vai ao último).
  function proximo() { ir(pos >= max() ? 0 : pos + 1); }
  function anterior() { ir(pos <= 0 ? max() : pos - 1); }

  function montarIndicadores() {
    indicadores.replaceChildren();
    botoes = [];
    for (let i = 0; i <= max(); i++) {
      const li = document.createElement("li");
      const b = document.createElement("button");
      b.type = "button";
      b.className = "p-carousel-indicator-button";
      b.setAttribute("aria-label", raiz.dataset.ir.replace("{n}", String(i + 1)));
      b.addEventListener("click", () => { ir(i); reiniciar(); });
      li.appendChild(b);
      indicadores.appendChild(li);
      botoes.push(b);
    }
    // Botão de pausa/retomada da rotação automática (WCAG 2.2.2): no fim da fileira de indicadores.
    pausa = document.createElement("button");
    pausa.type = "button";
    pausa.className = "p-carousel-pause";
    pausa.addEventListener("click", () => { pausadoPelaPessoa = !pausadoPelaPessoa; rotuloPausa(); reiniciar(); });
    const li = document.createElement("li");
    li.appendChild(pausa);
    indicadores.appendChild(li);
    rotuloPausa();
  }

  function rotuloPausa() {
    const girando = !pausadoPelaPessoa;
    pausa.setAttribute("aria-label", girando ? raiz.dataset.pausar : raiz.dataset.tocar);
    pausa.setAttribute("title", girando ? raiz.dataset.pausar : raiz.dataset.tocar);
    pausa.innerHTML = girando
      ? '<svg width="1rem" height="1rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>'
      : '<svg width="1rem" height="1rem" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 5v14l11-7z"/></svg>';
    lista.setAttribute("aria-live", girando ? "off" : "polite"); // padrão WAI: só anuncia a troca quando não gira sozinho
  }

  function parar() { if (timer) { clearInterval(timer); timer = null; } }
  function iniciar() {
    parar();
    if (!pausadoPelaPessoa && !emFoco && visivel && !document.hidden) timer = setInterval(proximo, INTERVALO);
  }
  function reiniciar() { iniciar(); }

  function medir() {
    const novo = larguras[0].matches ? 3 : larguras[1].matches ? 2 : 1;
    raiz.style.setProperty("--n", String(Math.min(novo, itens.length)));
    n = Math.min(novo, itens.length);
    montarIndicadores();
    ir(pos);
  }

  raiz.classList.add("p-carousel-js");
  [ant, prox, indicadores].forEach((el) => { if (el) el.hidden = false; });
  if (ant) ant.addEventListener("click", () => { anterior(); reiniciar(); });
  if (prox) prox.addEventListener("click", () => { proximo(); reiniciar(); });

  // Teclado: setas no viewport.
  viewport.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); anterior(); reiniciar(); }
    else if (e.key === "ArrowRight") { e.preventDefault(); proximo(); reiniciar(); }
  });

  // Toque: arrastar para o lado.
  let x0 = null;
  viewport.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; emFoco = true; parar(); }, { passive: true });
  viewport.addEventListener("touchend", (e) => {
    if (x0 !== null) {
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) { if (dx < 0) proximo(); else anterior(); }
    }
    x0 = null; emFoco = false; iniciar();
  });

  // Pausa enquanto o mouse ou o foco do teclado estão dentro (WCAG 2.2.2) e quando a aba ou o carrossel saem da tela.
  raiz.addEventListener("mouseenter", () => { emFoco = true; parar(); });
  raiz.addEventListener("mouseleave", () => { emFoco = false; iniciar(); });
  raiz.addEventListener("focusin", () => { emFoco = true; parar(); });
  raiz.addEventListener("focusout", (e) => { if (!raiz.contains(e.relatedTarget)) { emFoco = false; iniciar(); } });
  document.addEventListener("visibilitychange", iniciar);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver((entradas) => { visivel = entradas[0].isIntersecting; iniciar(); }, { threshold: 0.3 }).observe(raiz);
  }
  larguras.forEach((m) => m.addEventListener("change", () => { medir(); iniciar(); }));
  reduzir.addEventListener("change", () => { if (reduzir.matches) { pausadoPelaPessoa = true; rotuloPausa(); parar(); } });

  medir();
  iniciar();
})();
