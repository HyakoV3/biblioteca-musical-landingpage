// Aplica o tema salvo antes do primeiro paint, pra não piscar. Padrão: escuro; só fica claro se foi salvo explicitamente.
try {
  if (localStorage.getItem("bm:theme") !== "light") document.documentElement.classList.add("dark-mode");
} catch (e) {
  document.documentElement.classList.add("dark-mode");
}
