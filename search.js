/* Site araması (18.12.2026 ön çalışma). Üst çubuktaki büyüteç düğmesi (tools/site_chrome.py) bu pencereyi açar.
   Dizin: /search/index-<dil>.json (tools/gen_search.py üretir; her derlemede yenilenir). Arama tarayıcıda çalışır; yazılan hiçbir yere gönderilmez.
   Dil: <html lang>; desteklenmeyen dil (fr) İngilizce dizine düşer. JS yoksa düğme gizli kalır. */
(function () {
  var btn = document.querySelector("[data-search-open]");
  if (!btn) return;

  var TXT = {
    en: { open: "Search", ph: "Search games, guides, blog…", close: "Close", none: "No results for “%q”. Try a shorter word.", hint: "Type to search games, apps, guides, blog posts and tools.", more: "Show %n more", err: "Search could not load. Check your connection and try again.", insec: "In section",
          k: { game: "Games", app: "Apps", guide: "Guides", blog: "Blog", tool: "Tools" } },
    tr: { open: "Ara", ph: "Oyun, rehber, yazı ara…", close: "Kapat", none: "“%q” için sonuç yok. Daha kısa bir kelime dene.", hint: "Oyun, uygulama, rehber, yazı ve araç aramak için yaz.", more: "%n sonuç daha göster", err: "Arama yüklenemedi. Bağlantını kontrol edip tekrar dene.", insec: "Bölüm",
          k: { game: "Oyunlar", app: "Uygulamalar", guide: "Rehberler", blog: "Yazılar", tool: "Araçlar" } },
    es: { open: "Buscar", ph: "Buscar juegos, guías, blog…", close: "Cerrar", none: "Sin resultados para “%q”. Prueba con una palabra más corta.", hint: "Escribe para buscar juegos, apps, guías, artículos y herramientas.", more: "Mostrar %n más", err: "No se pudo cargar la búsqueda. Revisa tu conexión e inténtalo de nuevo.", insec: "Sección",
          k: { game: "Juegos", app: "Apps", guide: "Guías", blog: "Blog", tool: "Herramientas" } },
    pt: { open: "Buscar", ph: "Buscar jogos, guias, blog…", close: "Fechar", none: "Nenhum resultado para “%q”. Tente uma palavra mais curta.", hint: "Digite para buscar jogos, apps, guias, artigos e ferramentas.", more: "Mostrar mais %n", err: "Não foi possível carregar a busca. Verifique a conexão e tente de novo.", insec: "Seção",
          k: { game: "Jogos", app: "Apps", guide: "Guias", blog: "Blog", tool: "Ferramentas" } }
  };
  var ORDER = ["game", "app", "guide", "blog", "tool"], FIRST = 5;
  var lang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
  if (!TXT[lang]) lang = "en";
  var T = TXT[lang];

  btn.hidden = false;
  btn.setAttribute("aria-label", T.open);
  btn.setAttribute("title", T.open);

  /* Harf sadeleştirme: ı/İ/I -> i, ş->s, ğ->g, ü->u, ö->o, ç->c, é->e, ã->a ... Dizin metni ve sorgu aynı işlevden geçer. */
  function norm(s) { return String(s).replace(/[İIı]/g, "i").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function toks(s) { return norm(s).split(/[^a-z0-9]+/).filter(Boolean); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function hl(text, q) {
    return String(text).split(/([\p{L}\p{N}]+)/u).map(function (p, i) {
      if (i % 2 === 0) return esc(p);
      var n = norm(p), on = q.some(function (t) { return n.indexOf(t) === 0; });
      return on ? "<mark>" + esc(p) + "</mark>" : esc(p);
    }).join("");
  }
  /* 2 = tam kelime, 1 = önek, 0 = yok */
  function m(list, q) {
    var best = 0;
    for (var i = 0; i < list.length; i++) { if (list[i] === q) return 2; if (list[i].indexOf(q) === 0) best = 1; }
    return best;
  }

  var data = null, loading = null, back = null, input = null, list = null, last = "";

  function load() {
    if (data) return Promise.resolve(data);
    if (loading) return loading;
    loading = fetch("/search/index-" + lang + ".json").then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).then(function (j) {
      data = j.e.map(function (e) {
        e.nt = toks(e.t); e.nd = toks(e.d || ""); e.ntx = norm(e.t);
        e.nh = (e.h || []).map(function (h) { return toks(h[0]); });
        return e;
      });
      return data;
    }).catch(function (x) { loading = null; throw x; });
    return loading;
  }

  function score(e, q) {
    var sum = 0, hh = -1, hbest = 0, titleAll = true;
    for (var a = 0; a < q.length; a++) {
      var t = q[a], best = 0, x;
      x = m(e.nt, t); if (x) best = x === 2 ? 12 : 9; else titleAll = false;
      for (var j = 0; j < e.nh.length; j++) {
        x = m(e.nh[j], t);
        if (x) { var s = x === 2 ? 5 : 4; if (s > best) best = s; }
      }
      x = m(e.nd, t); if (x) { var s2 = x === 2 ? 2 : 1.5; if (s2 > best) best = s2; }
      if (!best) return null;
      sum += best;
    }
    if (q.length > 1 && e.ntx.indexOf(q.join(" ")) > -1) sum += 6;
    if (!titleAll) {
      for (var k = 0; k < e.nh.length; k++) {
        var c = 0;
        for (var b = 0; b < q.length; b++) if (m(e.nh[k], q[b])) c++;
        if (c > hbest) { hbest = c; hh = k; }
      }
    }
    return { e: e, s: sum, h: hh };
  }

  function row(r, q) {
    var e = r.e, a = document.createElement("a");
    a.className = "srch-sr"; a.href = e.u;
    var sub = "";
    if (r.h > -1) { var h = e.h[r.h]; a.href = e.u + (h[1] ? "#" + h[1] : ""); sub = '<small class="srch-sec">' + esc(T.insec) + ": " + hl(h[0], q) + "</small>"; }
    else if (e.d) sub = "<small>" + hl(e.d, q) + "</small>";
    a.innerHTML = (e.i ? '<img src="/' + esc(e.i) + '" alt="" width="38" height="38" loading="lazy">' : "") + '<span class="srch-st"><b>' + hl(e.t, q) + "</b>" + sub + "</span>";
    return a;
  }

  function render(raw) {
    var q = toks(raw);
    list.textContent = "";
    if (!q.length) { var h = document.createElement("div"); h.className = "srch-sempty"; h.textContent = T.hint; list.appendChild(h); return; }
    var hits = [];
    data.forEach(function (e) { var r = score(e, q); if (r) hits.push(r); });
    if (!hits.length) { var n = document.createElement("div"); n.className = "srch-sempty"; n.textContent = T.none.replace("%q", raw.trim()); list.appendChild(n); return; }
    ORDER.forEach(function (kind) {
      var g = hits.filter(function (r) { return r.e.k === kind; }).sort(function (a, b) { return b.s - a.s || a.e.t.localeCompare(b.e.t); });
      if (!g.length) return;
      var head = document.createElement("div"); head.className = "srch-sgh";
      head.innerHTML = "<span>" + esc(T.k[kind]) + "</span><em>" + g.length + "</em>";
      list.appendChild(head);
      var box = document.createElement("div");
      list.appendChild(box);
      g.slice(0, FIRST).forEach(function (r) { box.appendChild(row(r, q)); });
      if (g.length > FIRST) {
        var more = document.createElement("button"); more.type = "button"; more.className = "srch-smore";
        more.textContent = T.more.replace("%n", g.length - FIRST);
        more.addEventListener("click", function () {
          g.slice(FIRST).forEach(function (r) { box.appendChild(row(r, q)); });
          more.remove();
        });
        list.appendChild(more);
      }
    });
    mark(0);
  }

  function rows() { return [].slice.call(list.querySelectorAll("a.srch-sr")); }
  function mark(i) {
    var rs = rows();
    rs.forEach(function (r) { r.classList.remove("on"); });
    if (!rs.length) return;
    i = Math.max(0, Math.min(rs.length - 1, i));
    rs[i].classList.add("on");
    rs[i].scrollIntoView({ block: "nearest" });
  }
  function cur() { return rows().findIndex(function (r) { return r.classList.contains("on"); }); }

  function build() {
    back = document.createElement("div");
    back.className = "srch-sback";
    back.innerHTML = '<div class="srch-sdlg" role="dialog" aria-modal="true" aria-label="' + esc(T.open) + '">' +
      '<div class="srch-stop"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>' +
      '<input type="search" enterkeyhint="search" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="' + esc(T.open) + '" placeholder="' + esc(T.ph) + '">' +
      '<button type="button" class="srch-sx">' + esc(T.close) + '</button></div><div class="srch-slist" aria-live="polite"></div></div>';
    document.body.appendChild(back);
    input = back.querySelector("input");
    list = back.querySelector(".srch-slist");
    back.addEventListener("mousedown", function (e) { if (e.target === back) close(); });
    back.querySelector(".srch-sx").addEventListener("click", close);
    input.addEventListener("input", function () { if (data) render(input.value); last = input.value; });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); mark(cur() + 1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); mark(cur() - 1); }
      else if (e.key === "Enter") { var rs = rows(), c = cur(); if (rs[c > -1 ? c : 0]) { e.preventDefault(); rs[c > -1 ? c : 0].click(); } }
    });
  }

  function open() {
    if (!back) build();
    back.classList.add("open");
    document.documentElement.style.overflow = "hidden";
    input.value = last;
    input.focus();
    list.textContent = "";
    load().then(function () { render(input.value); }).catch(function () {
      list.textContent = "";
      var d = document.createElement("div"); d.className = "srch-sempty"; d.textContent = T.err; list.appendChild(d);
    });
  }
  function close() {
    if (!back || !back.classList.contains("open")) return;
    back.classList.remove("open");
    document.documentElement.style.overflow = "";
    btn.focus();
  }

  btn.addEventListener("click", open);
  btn.addEventListener("pointerenter", function () { load().catch(function () {}); }, { once: true });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { close(); return; }
    var tg = e.target, typing = tg && (/^(INPUT|TEXTAREA|SELECT)$/.test(tg.tagName) || tg.isContentEditable);
    if (((e.key === "/" && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k"))) { e.preventDefault(); open(); }
  });
})();
