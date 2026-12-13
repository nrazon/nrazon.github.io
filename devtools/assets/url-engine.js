/* nesimapps.com/devtools: URL kodlama/çözme motoru. encodeURIComponent/encodeURI + hata konumlu çözme.
 * Hem tarayıcıda hem Node testinde çalışır. Ağ isteği yok. */
(function (root) {
  "use strict";
  var DEC = typeof TextDecoder !== "undefined" ? new TextDecoder("utf-8", { fatal: true }) : null;
  var HEX = /^[0-9a-fA-F]{2}$/;

  function loneSurrogate(s) {
    for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i);
      if (c >= 0xd800 && c <= 0xdbff) { var d = s.charCodeAt(i + 1); if (d >= 0xdc00 && d <= 0xdfff) { i++; continue; } return i; }
      if (c >= 0xdc00 && c <= 0xdfff) return i;
    }
    return 0;
  }
  // o.mode: "component" (encodeURIComponent, varsayılan) | "uri" (encodeURI: : / ? # & = korunur); o.plus: boşluk -> +
  function encode(text, o) {
    o = o || {};
    var s;
    try { s = (o.mode === "uri" ? encodeURI : encodeURIComponent)(text); }
    catch (e) { return { ok: false, code: "surrogate", pos: loneSurrogate(text) }; }
    if (o.plus) s = s.replace(/%20/g, "+");
    return { ok: true, out: s };
  }
  // Dönüş: {ok:true,out} | {ok:false, code: percent|utf8, pos}. o.plus: + işaretini boşluk say (form/sorgu kodlaması).
  function decode(text, o) {
    var plus = o && o.plus, out = [], i = 0, n = text.length;
    while (i < n) {
      if (text.charCodeAt(i) === 37) {
        var start = i, bytes = [];
        while (i < n && text.charCodeAt(i) === 37) {
          if (!HEX.test(text.substr(i + 1, 2))) return { ok: false, code: "percent", pos: i };
          bytes.push(parseInt(text.substr(i + 1, 2), 16)); i += 3;
        }
        try { out.push(DEC.decode(Uint8Array.from(bytes))); } catch (e) { return { ok: false, code: "utf8", pos: start }; }
      } else {
        var j = text.indexOf("%", i); if (j < 0) j = n;
        var seg = text.slice(i, j); out.push(plus ? seg.replace(/\+/g, " ") : seg); i = j;
      }
    }
    return { ok: true, out: out.join("") };
  }
  function lineCol(s, pos) {
    var line = 1, last = 0, re = /\r\n?|\n/g, m;
    while ((m = re.exec(s)) && m.index < pos) { line++; last = m.index + m[0].length; }
    return { line: line, col: pos - last + 1 };
  }
  // Sorgu dizesini [anahtar, değer] çiftlerine ayırır (+ = boşluk; bozuk % dizileri ham kalır).
  function parseQuery(qs) {
    qs = qs.replace(/^\?/, "");
    if (!qs) return [];
    return qs.split("&").filter(Boolean).map(function (p) {
      var k = p.indexOf("="), key = k < 0 ? p : p.slice(0, k), val = k < 0 ? "" : p.slice(k + 1);
      var a = decode(key, { plus: true }), b = decode(val, { plus: true });
      return [a.ok ? a.out : key, b.ok ? b.out : val];
    });
  }
  var api = { encode: encode, decode: decode, lineCol: lineCol, parseQuery: parseQuery };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.UrlEngine = api;
})(typeof self !== "undefined" ? self : this);
