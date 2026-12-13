/* nesimapps.com/devtools: GUID/UUID üretici. v4 (rastgele) ve v7 (zamana göre sıralı, RFC 9562), .NET biçimleri D/N/B/P.
 * Rastgelelik crypto.getRandomValues'tan gelir. Hem tarayıcıda hem Node testinde çalışır. Ağ isteği yok. */
(function (root) {
  "use strict";
  var C = (typeof crypto !== "undefined" && crypto.getRandomValues) ? crypto : require("crypto").webcrypto;
  function rnd(n) { var b = new Uint8Array(n); C.getRandomValues(b); return b; }
  var HEX = []; for (var i = 0; i < 256; i++) HEX.push((i + 256).toString(16).slice(1));

  function v4() { var b = rnd(16); b[6] = (b[6] & 0x0f) | 0x40; b[8] = (b[8] & 0x3f) | 0x80; return b; }

  var lastMs = 0, counter = 0;
  // v7: 48 bit ms zaman damgası + sürüm + 12 bit sayaç (aynı ms içinde artan sıra) + varyant + rastgele. Üretilenler string olarak da artan sıradadır.
  function v7() {
    var ms = Date.now(), r = rnd(10);
    if (ms <= lastMs) { ms = lastMs; counter++; if (counter > 0xfff) { ms++; counter = 0; } }
    else counter = ((r[8] << 8 | r[9]) & 0x7ff);   // yeni ms: sayaç düşük başlar, yer kalır
    lastMs = ms;
    var b = new Uint8Array(16);
    var hi = Math.floor(ms / 4294967296), lo = ms >>> 0;
    b[0] = (hi >> 8) & 255; b[1] = hi & 255; b[2] = (lo >>> 24) & 255; b[3] = (lo >>> 16) & 255; b[4] = (lo >>> 8) & 255; b[5] = lo & 255;
    b[6] = 0x70 | (counter >> 8); b[7] = counter & 255;
    b[8] = (r[0] & 0x3f) | 0x80;
    for (var k = 9; k < 16; k++) b[k] = r[k - 8];
    return b;
  }

  // fmt: D tireli | N tiresiz | B {..} | P (..)
  function format(b, fmt, upper) {
    var h = "";
    for (var i = 0; i < 16; i++) h += HEX[b[i]];
    var d = h.slice(0, 8) + "-" + h.slice(8, 12) + "-" + h.slice(12, 16) + "-" + h.slice(16, 20) + "-" + h.slice(20);
    var s = fmt === "N" ? h : fmt === "B" ? "{" + d + "}" : fmt === "P" ? "(" + d + ")" : d;
    return upper ? s.toUpperCase() : s;
  }
  function generate(o) {
    o = o || {};
    var n = Math.max(1, Math.min(1000, o.count | 0 || 1)), out = new Array(n), f = o.version === "7" ? v7 : v4;
    for (var i = 0; i < n; i++) out[i] = format(f(), o.fmt || "D", !!o.upper);
    return out;
  }
  var api = { generate: generate, format: format, v4: v4, v7: v7 };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.GuidEngine = api;
})(typeof self !== "undefined" ? self : this);
