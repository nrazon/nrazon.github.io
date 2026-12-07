/* Tema düğmesi: koyu varsayılan; seçim localStorage "theme" anahtarında. <head> içindeki küçük betik ilk boyamadan önce temayı koyar. */
(function () {
  var META = { dark: "#141829", light: "#F4F5FB" };
  function apply(t) {
    document.documentElement.setAttribute("data-theme", t);
    var m = document.querySelector('meta[name="theme-color"]');
    if (m && !m.hasAttribute("data-fixed")) m.setAttribute("content", META[t]);
  }
  apply(document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark");
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-theme-toggle]");
    if (!b) return;
    var n = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
    apply(n);
    try { localStorage.setItem("theme", n); } catch (x) {}
  });
})();
