(() => {
  "use strict";
  // Idioma, no mesmo molde do app: o idioma inicial segue o do aparelho (se for um dos três) e a escolha da pessoa fica salva.
  // Só as páginas em português (o endereço sem prefixo) redirecionam, uma vez, para a versão em inglês ou espanhol; escolher um idioma
  // no seletor grava a preferência (inclusive o português, que então não redireciona mais).
  const CHAVE = "bm:lang";
  const raiz = document.documentElement;
  const IDIOMAS = ["pt", "en", "es"];
  const alvo = (l) => raiz.getAttribute("data-lang-" + l);

  function guardado() {
    try { return localStorage.getItem(CHAVE); } catch (e) { return null; }
  }
  function guardar(l) {
    try { localStorage.setItem(CHAVE, l); } catch (e) {}
  }
  function doAparelho() {
    for (const tag of navigator.languages || [navigator.language || ""]) {
      const base = String(tag).toLowerCase().slice(0, 2);
      if (IDIOMAS.includes(base)) return base;
    }
    return "pt";
  }

  if (raiz.lang === "pt-BR") {
    const quero = guardado() || doAparelho();
    if (quero !== "pt" && IDIOMAS.includes(quero) && alvo(quero)) location.replace(alvo(quero));
  }

  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".lang a[hreflang]").forEach((a) => {
      a.addEventListener("click", () => {
        const l = (a.getAttribute("hreflang") || "").slice(0, 2);
        if (IDIOMAS.includes(l)) guardar(l);
      });
    });
  });
})();
