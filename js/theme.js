(() => {
  "use strict";
  // Mesmo padrão do qtzl-landing/driit-site: classe "dark-mode" no <html>, chave de storage "<projeto>:theme".
  // O default é escuro e já é aplicado antes do paint pelo script do <head>.
  const STORAGE_KEY = "bm:theme";
  const root = document.documentElement;
  const rotulos = { claro: root.dataset.rotuloClaro || "Light mode", escuro: root.dataset.rotuloEscuro || "Dark mode" };

  const isDark = () => root.classList.contains("dark-mode");

  function applyTheme(dark) {
    root.classList.toggle("dark-mode", dark);
    root.style.colorScheme = dark ? "dark" : "light";
    const btn = document.getElementById("theme-toggle");
    if (btn) { btn.setAttribute("title", dark ? rotulos.claro : rotulos.escuro); btn.setAttribute("aria-pressed", dark ? "true" : "false"); }
  }

  function toggleTheme() {
    const next = !isDark();
    applyTheme(next);
    try { localStorage.setItem(STORAGE_KEY, next ? "dark" : "light"); } catch (e) {}
  }

  document.addEventListener("DOMContentLoaded", () => {
    applyTheme(isDark());
    const btn = document.getElementById("theme-toggle");
    if (btn) btn.addEventListener("click", toggleTheme);
  });
})();
