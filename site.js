/* Rehber ve blog sayfaları: liste süzme (açılır liste / etiket), eşleşen kayıt sayısı, "daha fazla göster", içindekiler vurgusu.
   JS yoksa bütün bağlantılar sayfada görünür kalır (gizleme yalnız bu betik .js sınıfı ekleyince başlar). */
(function () {
  var ul = document.querySelector("[data-list]");
  if (ul) {
    ul.classList.add("js");
    var items = [].slice.call(ul.children);
    var first = parseInt(ul.getAttribute("data-first") || "12", 10), step = parseInt(ul.getAttribute("data-step") || "12", 10);
    var shown = first;
    var count = document.querySelector("[data-count]"), more = document.querySelector("[data-more]");
    var sel = document.querySelector("[data-filter-select]"), chips = [].slice.call(document.querySelectorAll("a[data-tag]"));
    var ct = count ? JSON.parse(count.getAttribute("data-tpl")) : null;
    var mt = more ? more.getAttribute("data-tpl") : "";
    if (sel) { sel.parentNode.hidden = false; }
    function cur() { return sel ? sel.value : decodeURIComponent((location.hash || "").slice(1)); }
    function render() {
      var k = cur(), hit = [];
      items.forEach(function (li) {
        var ok = !k || (" " + li.getAttribute("data-k") + " ").indexOf(" " + k + " ") > -1;
        li.classList.toggle("is-off", !ok);
        if (ok) hit.push(li);
      });
      hit.forEach(function (li, i) { li.classList.toggle("is-more", i >= shown); });
      if (count) count.textContent = hit.length === 1 ? ct.one : ct.other.replace("{n}", hit.length);
      if (more) {
        var left = hit.length - shown;
        more.hidden = left <= 0;
        more.textContent = mt.replace("{n}", Math.max(left, 0));
      }
      chips.forEach(function (a) { var on = (a.getAttribute("data-tag") || "") === k; a.classList.toggle("on", on); if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    }
    if (sel) {
      var h = decodeURIComponent((location.hash || "").slice(1));
      if (h && [].some.call(sel.options, function (o) { return o.value === h; })) sel.value = h;
      sel.addEventListener("change", function () { shown = first; try { history.replaceState(null, "", sel.value ? "#" + sel.value : location.pathname + location.search); } catch (e) {} render(); });
    } else {
      window.addEventListener("hashchange", function () { shown = first; render(); });
    }
    if (more) more.addEventListener("click", function () { shown += step; render(); });
    render();
  }
  var toc = document.querySelector(".toc");
  if (toc && "IntersectionObserver" in window) {
    var links = [].slice.call(toc.querySelectorAll("a[href^='#']"));
    var map = {};
    links.forEach(function (a) { var el = document.getElementById(a.getAttribute("href").slice(1)); if (el) map[el.id] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { links.forEach(function (a) { a.classList.remove("on"); }); if (map[e.target.id]) map[e.target.id].classList.add("on"); }
      });
    }, { rootMargin: "-80px 0px -70% 0px" });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }
})();
