(() => {
  "use strict";
  // Idioma: nunca redireciona sozinho (o Google desaconselha o redirecionamento automático por idioma, e o robô podia ser mandado
  // para outra língua). Se o idioma do aparelho é um dos três e difere do da página, aparece um AVISO que a pessoa aceita ou fecha.
  // A escolha no seletor (ou no aviso) fica salva (`bm:lang`) e o aviso não volta; fechar o aviso também guarda (`bm:lang-aviso`).
  const CHAVE = "bm:lang";
  const CHAVE_AVISO = "bm:lang-aviso";
  const raiz = document.documentElement;
  const IDIOMAS = ["pt", "en", "es"];
  const paginaLang = (raiz.lang || "pt").slice(0, 2).toLowerCase();

  function ler(k) {
    try { return localStorage.getItem(k); } catch (e) { return null; }
  }
  function gravar(k, v) {
    try { localStorage.setItem(k, v); } catch (e) {}
  }
  function doAparelho() {
    for (const tag of navigator.languages || [navigator.language || ""]) {
      const base = String(tag).toLowerCase().slice(0, 2);
      if (IDIOMAS.includes(base)) return base;
    }
    return null;
  }

  function criarFaixa(texto) {
    const faixa = document.createElement("div");
    faixa.className = "lang-aviso";
    faixa.setAttribute("role", "region");
    faixa.setAttribute("aria-label", texto);
    return faixa;
  }

  function criarLink(destino, texto, quero) {
    const link = document.createElement("a");
    link.href = destino;
    link.lang = quero === "pt" ? "pt-BR" : quero;
    link.textContent = texto;
    link.addEventListener("click", () => gravar(CHAVE, quero));
    return link;
  }

  function criarBotaoFechar(faixa) {
    const fechar = document.createElement("button");
    fechar.type = "button";
    fechar.className = "lang-aviso-fechar";
    fechar.textContent = "×";
    fechar.setAttribute("aria-label", raiz.getAttribute("data-sugestao-fechar") || "Close");
    fechar.addEventListener("click", () => {
      gravar(CHAVE_AVISO, "1");
      faixa.remove();
    });
    return fechar;
  }

  function mostrarAviso(quero) {
    const destino = raiz.getAttribute("data-lang-" + quero);
    const texto = raiz.getAttribute("data-sugestao-" + quero);
    if (!destino || !texto) return;
    const faixa = criarFaixa(texto);
    const link = criarLink(destino, texto, quero);
    const fechar = criarBotaoFechar(faixa);
    faixa.append(link, fechar);
    document.body.insertBefore(faixa, document.body.firstChild);
  }

  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".lang a[hreflang]").forEach((a) => {
      a.addEventListener("click", () => {
        const l = (a.getAttribute("hreflang") || "").slice(0, 2);
        if (IDIOMAS.includes(l)) gravar(CHAVE, l);
      });
    });
    // Só sugere se a pessoa ainda não escolheu um idioma nem fechou o aviso.
    if (ler(CHAVE) || ler(CHAVE_AVISO)) return;
    const quero = doAparelho();
    if (quero && quero !== paginaLang) mostrarAviso(quero);
  });
})();
