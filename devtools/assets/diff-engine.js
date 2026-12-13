/* nesimapps.com/devtools: satır bazlı Myers diff + satır içi kelime farkı. Ağ isteği yok.
 * ops: [{t:'eq'|'del'|'add'|'chg', a, b}] (a: soldaki satır no (0 tabanlı), b: sağdaki). Boş satır yoksayılırsa eq.blank=true, a=-1 olabilir. */
(function (root) {
  "use strict";

  function splitLines(text) {
    if (!text) return [];
    var a = text.split(/\r\n|\r|\n/);
    if (a.length && a[a.length - 1] === "") a.pop();      // sondaki satır sonu fazladan boş satır sayılmaz
    return a;
  }
  function normLine(s, o) {
    if (o.ignoreCase) s = s.toLowerCase();
    if (o.ws === "trim") s = s.trim();
    else if (o.ws === "collapse") s = s.replace(/\s+/g, " ").trim();
    return s;
  }

  // Myers O(ND). x, y: tamsayı dizileri. maxD aşılırsa null (çağıran kaba karşılaştırır).
  function myers(x, y, maxD) {
    var n = x.length, m = y.length, max = n + m;
    if (!max) return [];
    var D = Math.min(max, maxD || max), off = D + 1, v = new Int32Array(2 * D + 3), trace = [], d, k, xx, yy;
    for (d = 0; d <= D; d++) {
      trace.push(v.slice());
      for (k = -d; k <= d; k += 2) {
        if (k === -d || (k !== d && v[off + k - 1] < v[off + k + 1])) xx = v[off + k + 1]; else xx = v[off + k - 1] + 1;
        yy = xx - k;
        while (xx < n && yy < m && x[xx] === y[yy]) { xx++; yy++; }
        v[off + k] = xx;
        if (xx >= n && yy >= m) return backtrack(trace, x, y, d, off);
      }
    }
    return null;
  }
  function backtrack(trace, x, y, d, off) {
    var ops = [], xx = x.length, yy = y.length, k, prevK, px, py;
    for (; d > 0; d--) {
      var v = trace[d];
      k = xx - yy;
      prevK = (k === -d || (k !== d && v[off + k - 1] < v[off + k + 1])) ? k + 1 : k - 1;
      px = v[off + prevK]; py = px - prevK;
      while (xx > px && yy > py && xx > 0 && yy > 0 && (xx - 1 !== px || yy - 1 !== py) && x[xx - 1] === y[yy - 1]) { ops.push({ t: "eq", a: xx - 1, b: yy - 1 }); xx--; yy--; }
      if (xx === px) { ops.push({ t: "add", b: yy - 1 }); yy--; }
      else { ops.push({ t: "del", a: xx - 1 }); xx--; }
      // mevcut (px,py) noktasına gelindi; kalan eşitlikler sonraki turda ya da aşağıdaki son döngüde
      while (xx > px && yy > py) { ops.push({ t: "eq", a: xx - 1, b: yy - 1 }); xx--; yy--; }
    }
    while (xx > 0 && yy > 0) { ops.push({ t: "eq", a: xx - 1, b: yy - 1 }); xx--; yy--; }
    return ops.reverse();
  }

  // Dizileri tamsayıya çevir (karşılaştırma hızlansın)
  function intern(listA, listB) {
    var map = new Map(), id = 0;
    var f = function (s) { var v = map.get(s); if (v === undefined) { v = id++; map.set(s, v); } return v; };
    return [Int32Array.from(listA, f), Int32Array.from(listB, f)];
  }

  // Ortak önek/sonek kırpılır; kalan kısım Myers'a verilir. offA/offB: kırpılmış dizinin gerçek başlangıcı.
  function diffSeq(x, y, maxD) {
    var n = x.length, m = y.length, s = 0;
    while (s < n && s < m && x[s] === y[s]) s++;
    var e = 0;
    while (e < n - s && e < m - s && x[n - 1 - e] === y[m - 1 - e]) e++;
    var mx = x.subarray(s, n - e), my = y.subarray(s, m - e), ops = [], i, approx = false;
    for (i = 0; i < s; i++) ops.push({ t: "eq", a: i, b: i });
    var mid = (mx.length === 0 || my.length === 0) ? [] : myers(mx, my, maxD);
    if (mid === null) {                 // çok farklı: kaba sonuç (hepsi silindi + eklendi)
      approx = true; mid = [];
      for (i = 0; i < mx.length; i++) mid.push({ t: "del", a: i });
      for (i = 0; i < my.length; i++) mid.push({ t: "add", b: i });
    } else if (mx.length === 0 || my.length === 0) {
      for (i = 0; i < mx.length; i++) mid.push({ t: "del", a: i });
      for (i = 0; i < my.length; i++) mid.push({ t: "add", b: i });
    }
    mid.forEach(function (o) { if (o.a != null) o.a += s; if (o.b != null) o.b += s; ops.push(o); });
    for (i = e; i > 0; i--) ops.push({ t: "eq", a: n - i, b: m - i });
    return { ops: ops, approx: approx };
  }

  // Ardışık del/add blokları: sıra sıra eşleştirilip 'chg' (değişen satır) olur, fazlası del/add kalır
  function pairChanges(ops) {
    var out = [], i = 0;
    while (i < ops.length) {
      if (ops[i].t === "eq") { out.push(ops[i++]); continue; }
      var dels = [], adds = [];
      while (i < ops.length && ops[i].t !== "eq") { (ops[i].t === "del" ? dels : adds).push(ops[i]); i++; }
      var k = Math.min(dels.length, adds.length), j;
      for (j = 0; j < k; j++) out.push({ t: "chg", a: dels[j].a, b: adds[j].b });
      for (j = k; j < dels.length; j++) out.push(dels[j]);
      for (j = k; j < adds.length; j++) out.push(adds[j]);
    }
    return out;
  }

  // o: {ws:'none'|'trim'|'collapse', ignoreCase, ignoreBlank, maxD}
  function diffLines(textA, textB, o) {
    o = o || {};
    var A = splitLines(textA), B = splitLines(textB);
    var nA = A.map(function (s) { return normLine(s, o); }), nB = B.map(function (s) { return normLine(s, o); });
    var ia = [], ib = [], i;
    for (i = 0; i < A.length; i++) if (!o.ignoreBlank || nA[i].trim() !== "") ia.push(i);
    for (i = 0; i < B.length; i++) if (!o.ignoreBlank || nB[i].trim() !== "") ib.push(i);
    var ids = intern(ia.map(function (k) { return nA[k]; }), ib.map(function (k) { return nB[k]; }));
    var r = diffSeq(ids[0], ids[1], o.maxD || 3000), raw = r.ops.map(function (op) {
      var q = { t: op.t }; if (op.a != null) q.a = ia[op.a]; if (op.b != null) q.b = ib[op.b]; return q;
    });
    var ops = raw;
    if (o.ignoreBlank) {                 // yoksayılan boş satırlar sağ taraftan nötr bağlam olarak geri konur; sol taraftakiler gösterilmez
      ops = []; var nextB = 0;
      var flushB = function (upTo) { while (nextB < upTo) { ops.push({ t: "eq", a: -1, b: nextB, blank: true }); nextB++; } };
      raw.forEach(function (op) { if (op.b != null) { flushB(op.b); nextB = op.b + 1; } ops.push(op); });
      flushB(B.length);
    }
    ops = pairChanges(ops);
    var st = { add: 0, del: 0, chg: 0 };
    ops.forEach(function (op) { if (op.t !== "eq") st[op.t]++; });
    return { A: A, B: B, ops: ops, stats: st, same: st.add + st.del + st.chg === 0, approx: r.approx };
  }

  // Satır içi: kelime / boşluk / noktalama parçaları. Dönüş: iki taraf için [{s, c}] (c: değişti)
  var TOK = /(\s+|[\p{L}\p{N}_]+|[^\s\p{L}\p{N}_])/gu;
  function wordDiff(a, b, o) {
    o = o || {};
    if (a.length > 3000 || b.length > 3000) return { l: [{ s: a, c: true }], r: [{ s: b, c: true }] };
    var ta = a.match(TOK) || [], tb = b.match(TOK) || [];
    var na = ta.map(function (s) { return normLine(s, { ignoreCase: o.ignoreCase }); }), nb = tb.map(function (s) { return normLine(s, { ignoreCase: o.ignoreCase }); });
    var ids = intern(na, nb), r = diffSeq(ids[0], ids[1], 600), ca = new Array(ta.length).fill(true), cb = new Array(tb.length).fill(true);
    if (!r.approx) r.ops.forEach(function (op) { if (op.t === "eq") { ca[op.a] = false; cb[op.b] = false; } });
    // yalnız boşluk farklıysa ve boşluk yoksayılıyorsa işaret koyma
    var merge = function (toks, ch) {
      var out = [];
      toks.forEach(function (s, i) {
        var c = ch[i]; if (c && o.ws && o.ws !== "none" && /^\s+$/.test(s)) c = false;
        if (out.length && out[out.length - 1].c === c) out[out.length - 1].s += s; else out.push({ s: s, c: c });
      });
      return out;
    };
    return { l: merge(ta, ca), r: merge(tb, cb) };
  }

  // Bağlam: değişikliklerin ±ctx satırı kalır, aralar {t:'fold', ops:[...]}
  function fold(ops, ctx) {
    var keep = new Array(ops.length).fill(false), i, j;
    for (i = 0; i < ops.length; i++) if (ops[i].t !== "eq") for (j = Math.max(0, i - ctx); j <= Math.min(ops.length - 1, i + ctx); j++) keep[j] = true;
    var out = [];
    i = 0;
    while (i < ops.length) {
      if (keep[i]) { out.push(ops[i++]); continue; }
      var s = i; while (i < ops.length && !keep[i]) i++;
      out.push({ t: "fold", ops: ops.slice(s, i) });
    }
    return out;
  }

  // JSON modu: iki taraf da anahtarları sıralanıp aynı biçimde yazılır (yalnız gerçek değer farkları kalır)
  function jsonNormalize(text, JE, o) {
    o = o || {};
    if (!text.trim()) return { ok: true, out: "" };
    var r = JE.run(o.sort === false ? "prettify" : "sort", text, { indent: "  ", ignoreCase: false });
    return r.ok ? { ok: true, out: r.out } : r;
  }

  var api = { splitLines: splitLines, diffLines: diffLines, wordDiff: wordDiff, fold: fold, jsonNormalize: jsonNormalize, _myers: myers, _diffSeq: diffSeq, _intern: intern };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.DiffEngine = api;
})(typeof self !== "undefined" ? self : this);
