/* Tombala / Bingo web araçları: kart üretici, yazdırma, sayı çekici (18.12.2026). Sunucu yok, veri tarayıcıdan çıkmaz.
   Mantık (UMD, Node'da test edilir: tools/tombala_arac.test.js) + arayüz (mountCards / mountCaller).
   Sayfaları tools/gen_tombala_araclari.py üretir; bu dosyayı elle düzenle. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.TombalaArac = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var COL_SIZE = [9, 10, 10, 10, 10, 10, 10, 10, 11]; // 1-9, 10-19, ... 70-79, 80-90

  function rnd(n) {
    if (typeof crypto !== "undefined" && crypto.getRandomValues) {
      var a = new Uint32Array(1), lim = Math.floor(4294967296 / n) * n, x;
      do { crypto.getRandomValues(a); x = a[0]; } while (x >= lim);
      return x % n;
    }
    return Math.floor(Math.random() * n);
  }
  function shuffle(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = rnd(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function colRange(j) { // [ilk, son]
    if (j === 0) return [1, 9];
    if (j === 8) return [80, 90];
    return [j * 10, j * 10 + 9];
  }

  /* 6 kartlık takım: 1..90 sayılarının tamamı tam bir kez. Kart = 3 satır x 9 sütun (0 = boş). */
  function tombalaStrip() {
    for (var attempt = 0; attempt < 500; attempt++) {
      var counts = [], need = [], c, j;
      for (c = 0; c < 6; c++) { counts.push([1, 1, 1, 1, 1, 1, 1, 1, 1]); need.push(6); }
      var ok = true;
      for (j = 0; j < 9 && ok; j++) {
        var extras = COL_SIZE[j] - 6;
        while (extras > 0) {
          var cand = [], w = [];
          for (c = 0; c < 6; c++) if (need[c] > 0 && counts[c][j] < 3) { cand.push(c); w.push(need[c]); }
          if (!cand.length) { ok = false; break; }
          var tot = 0, k; for (k = 0; k < w.length; k++) tot += w[k];
          var r = rnd(tot), pick = 0; for (k = 0; k < w.length; k++) { if (r < w[k]) { pick = cand[k]; break; } r -= w[k]; }
          counts[pick][j]++; need[pick]--; extras--;
        }
      }
      if (!ok) continue;
      for (c = 0; c < 6; c++) if (need[c] !== 0) ok = false;
      if (!ok) continue;
      var rows = [];
      for (c = 0; c < 6 && ok; c++) { var pl = placeRows(counts[c]); if (!pl) ok = false; else rows.push(pl); }
      if (!ok) continue;
      var tickets = []; for (c = 0; c < 6; c++) tickets.push([[0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0]]);
      for (j = 0; j < 9; j++) {
        var rg = colRange(j), pool = [], n;
        for (n = rg[0]; n <= rg[1]; n++) pool.push(n);
        pool = shuffle(pool);
        for (c = 0; c < 6; c++) {
          var mine = pool.splice(0, counts[c][j]).sort(function (a, b) { return a - b; });
          var rs = rows[c][j], idx = 0;
          for (var rr = 0; rr < 3; rr++) if (rs[rr]) tickets[c][rr][j] = mine[idx++];
        }
      }
      return tickets;
    }
    throw new Error("tombalaStrip: üretilemedi");
  }

  /* Bir kartın sütun sayılarına (1..3) göre hangi satırlara yazılacağını seçer; her satırda tam 5 sayı. */
  function placeRows(cnt) {
    var subsets = { 1: [[1,0,0],[0,1,0],[0,0,1]], 2: [[1,1,0],[1,0,1],[0,1,1]], 3: [[1,1,1]] };
    var out = new Array(9), rowSum = [0, 0, 0];
    function go(j) {
      if (j === 9) return rowSum[0] === 5 && rowSum[1] === 5 && rowSum[2] === 5;
      var opts = shuffle(subsets[cnt[j]]);
      for (var i = 0; i < opts.length; i++) {
        var s = opts[i];
        if (rowSum[0] + s[0] > 5 || rowSum[1] + s[1] > 5 || rowSum[2] + s[2] > 5) continue;
        rowSum[0] += s[0]; rowSum[1] += s[1]; rowSum[2] += s[2]; out[j] = s;
        if (go(j + 1)) return true;
        rowSum[0] -= s[0]; rowSum[1] -= s[1]; rowSum[2] -= s[2];
      }
      return false;
    }
    return go(0) ? out : null;
  }

  /* 75 toplu bingo kartı: 5x5, sütunlar B(1-15) I(16-30) N(31-45) G(46-60) O(61-75), ortası boş (0 = FREE). */
  function bingoCard() {
    var cols = [];
    for (var j = 0; j < 5; j++) {
      var pool = []; for (var n = j * 15 + 1; n <= j * 15 + 15; n++) pool.push(n);
      cols.push(shuffle(pool).slice(0, 5));
    }
    var card = [];
    for (var r = 0; r < 5; r++) { var row = []; for (j = 0; j < 5; j++) row.push(cols[j][r]); card.push(row); }
    card[2][2] = 0;
    return card;
  }

  /* Sayı çekici: 1..max karışık sıra, her sayı bir kez. */
  function Caller(max) {
    var order = [], i; for (i = 1; i <= max; i++) order.push(i);
    this.max = max; this.order = shuffle(order); this.pos = 0;
  }
  Caller.prototype.next = function () { return this.pos < this.max ? this.order[this.pos++] : null; };
  Caller.prototype.undo = function () { if (this.pos > 0) this.pos--; return this.last(); };
  Caller.prototype.last = function () { return this.pos > 0 ? this.order[this.pos - 1] : null; };
  Caller.prototype.called = function () { return this.order.slice(0, this.pos); };
  Caller.prototype.reset = function () { this.order = shuffle(this.order.slice().sort(function (a, b) { return a - b; })); this.pos = 0; };
  Caller.prototype.left = function () { return this.max - this.pos; };

  /* ---------------- arayüz ---------------- */
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function track(name, params) { try { if (window.gtag) window.gtag("event", name, params || {}); } catch (e) {} }

  function ticketNode(rows, title, sub) {
    var box = el("div", "ticket");
    var head = el("div", "t-head"); head.appendChild(el("b", "", title)); if (sub) head.appendChild(el("span", "", sub));
    box.appendChild(head);
    var tb = el("div", "t-grid");
    rows.forEach(function (row) { row.forEach(function (v) { tb.appendChild(el("div", v ? "c" : "c e", v ? String(v) : "")); }); });
    box.appendChild(tb);
    return box;
  }
  function bingoNode(card, title, letters) {
    var box = el("div", "ticket bingo");
    var head = el("div", "t-head"); head.appendChild(el("b", "", title)); box.appendChild(head);
    var tb = el("div", "b-grid");
    for (var j = 0; j < 5; j++) tb.appendChild(el("div", "c h", letters[j]));
    card.forEach(function (row) { row.forEach(function (v) { tb.appendChild(el("div", v ? "c" : "c free", v ? String(v) : "FREE")); }); });
    box.appendChild(tb);
    return box;
  }

  /* mode: "tombala" | "bingo". t: metinler. */
  function mountCards(root, mode, t) {
    var sets = root.querySelector("[data-sets]"), nameIn = root.querySelector("[data-name]"), out = root.querySelector("[data-out]");
    var go = root.querySelector("[data-go]"), pr = root.querySelector("[data-print]"), info = root.querySelector("[data-info]");
    function make() {
      var n = Math.max(1, Math.min(mode === "bingo" ? 40 : 10, parseInt(sets.value, 10) || 1));
      sets.value = n;
      var title = (nameIn.value || "").trim() || t.defaultTitle;
      out.textContent = "";
      var total = 0, i, k;
      if (mode === "tombala") {
        for (i = 0; i < n; i++) {
          var page = el("section", "sheet"), strip = tombalaStrip();
          page.appendChild(el("h2", "sheet-h", title + " · " + t.set + " " + (i + 1)));
          var grid = el("div", "tickets");
          for (k = 0; k < 6; k++) { total++; grid.appendChild(ticketNode(strip[k], title, t.card + " " + (i * 6 + k + 1))); }
          page.appendChild(grid); out.appendChild(page);
        }
      } else {
        var perPage = 4, page2 = null;
        for (i = 0; i < n; i++) {
          if (i % perPage === 0) { page2 = el("section", "sheet"); page2.appendChild(el("h2", "sheet-h", title)); page2.appendChild(el("div", "tickets bingos")); out.appendChild(page2); }
          page2.lastChild.appendChild(bingoNode(bingoCard(), title + " · " + t.card + " " + (i + 1), ["B", "I", "N", "G", "O"])); total++;
        }
      }
      info.textContent = t.made.replace("{n}", total);
      pr.disabled = false;
      track("tombala_tool_generate", { tool: t.tool, count: total });
    }
    go.addEventListener("click", make);
    pr.addEventListener("click", function () { track("tombala_tool_print", { tool: t.tool }); window.print(); });
    make();
  }

  function speak(text, lang) {
    try {
      if (!window.speechSynthesis) return;
      window.speechSynthesis.cancel();
      var u = new SpeechSynthesisUtterance(text); u.lang = lang; u.rate = 0.9;
      window.speechSynthesis.speak(u);
    } catch (e) {}
  }

  function mountCaller(root, max, t) {
    var caller = new Caller(max), timer = null, wake = null;
    var big = root.querySelector("[data-big]"), hint = root.querySelector("[data-hint]"), board = root.querySelector("[data-board]");
    var hist = root.querySelector("[data-hist]"), cnt = root.querySelector("[data-count]");
    var btnNext = root.querySelector("[data-next]"), btnUndo = root.querySelector("[data-undo]"), btnReset = root.querySelector("[data-reset]");
    var chkAuto = root.querySelector("[data-auto]"), selSec = root.querySelector("[data-sec]"), chkSpeak = root.querySelector("[data-speak]");
    var cells = {}, n, letters = max === 75 ? "BINGO" : "";
    function label(v) { return letters ? letters.charAt(Math.floor((v - 1) / 15)) + " " + v : String(v); }
    for (n = 1; n <= max; n++) { var c = el("div", "bc", String(n)); cells[n] = c; board.appendChild(c); }
    var resetArmed = false;
    function paint() {
      var last = caller.last();
      big.textContent = last == null ? "–" : label(last);
      big.className = "big" + (last == null ? " idle" : "");
      for (n = 1; n <= max; n++) cells[n].className = "bc";
      caller.called().forEach(function (v) { cells[v].className = "bc on"; });
      if (last != null) cells[last].className = "bc on now";
      var h = caller.called().slice(-9, -1).reverse();
      hist.textContent = h.length ? t.prev + " " + h.map(label).join(" · ") : "";
      cnt.textContent = caller.pos + " / " + max;
      hint.textContent = caller.left() === 0 ? t.done : (last == null ? t.start : t.keys);
      btnNext.disabled = caller.left() === 0; btnUndo.disabled = caller.pos === 0;
      if (caller.left() === 0) stopAuto();
    }
    function nextNum() {
      var v = caller.next(); if (v == null) return;
      resetArmed = false; btnReset.textContent = t.reset;
      paint();
      if (chkSpeak.checked) speak(label(v), t.lang);
      if (caller.pos === 1) track("tombala_tool_caller_start", { tool: t.tool });
    }
    function stopAuto() { if (timer) { clearInterval(timer); timer = null; } chkAuto.checked = false; }
    function startAuto() {
      if (timer) clearInterval(timer);
      timer = setInterval(nextNum, Math.max(3, parseInt(selSec.value, 10) || 8) * 1000);
      try { if (navigator.wakeLock && !wake) navigator.wakeLock.request("screen").then(function (w) { wake = w; }, function () {}); } catch (e) {}
    }
    btnNext.addEventListener("click", nextNum);
    btnUndo.addEventListener("click", function () { caller.undo(); paint(); });
    btnReset.addEventListener("click", function () {
      if (!resetArmed && caller.pos > 0) { resetArmed = true; btnReset.textContent = t.resetSure; return; }
      resetArmed = false; btnReset.textContent = t.reset; stopAuto(); caller.reset(); paint();
    });
    chkAuto.addEventListener("change", function () { if (chkAuto.checked) startAuto(); else stopAuto(); });
    selSec.addEventListener("change", function () { if (chkAuto.checked) startAuto(); });
    document.addEventListener("keydown", function (e) {
      var tag = (e.target && e.target.tagName) || "";
      if (/INPUT|SELECT|TEXTAREA|BUTTON/.test(tag)) return;
      if (e.key === " " || e.key === "Enter") { e.preventDefault(); nextNum(); }
    });
    paint();
  }

  return { tombalaStrip: tombalaStrip, bingoCard: bingoCard, Caller: Caller, COL_SIZE: COL_SIZE, mountCards: mountCards, mountCaller: mountCaller };
});
