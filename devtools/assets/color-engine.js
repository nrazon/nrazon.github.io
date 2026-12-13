/* nesimapps.com/devtools: renk motoru. HEX / RGB / HSL / HSV / CMYK dönüşümü ve WCAG 2.x kontrast oranı.
 * Kaynak gerçek RGBA (0-255, alfa 0-1) tutulur; metin biçimleri ondan türetilir. Ağ isteği yok. */
(function (root) {
  "use strict";
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };
  var r2 = function (v) { return Math.round(v * 100) / 100; };

  function rgbToHsl(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, h = 0, s = 0, d = mx - mn;
    if (d) {
      s = d / (1 - Math.abs(2 * l - 1));
      h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
      h *= 60; if (h < 0) h += 360;
    }
    return { h: h, s: s * 100, l: l * 100 };
  }
  function hslToRgb(h, s, l) {
    h = ((h % 360) + 360) % 360; s = clamp(s, 0, 100) / 100; l = clamp(l, 0, 100) / 100;
    var c = (1 - Math.abs(2 * l - 1)) * s, x = c * (1 - Math.abs((h / 60) % 2 - 1)), m = l - c / 2, r = 0, g = 0, b = 0;
    if (h < 60) { r = c; g = x; } else if (h < 120) { r = x; g = c; } else if (h < 180) { g = c; b = x; }
    else if (h < 240) { g = x; b = c; } else if (h < 300) { r = x; b = c; } else { r = c; b = x; }
    return { r: Math.round((r + m) * 255), g: Math.round((g + m) * 255), b: Math.round((b + m) * 255) };
  }
  function rgbToHsv(r, g, b) {
    var h = rgbToHsl(r, g, b).h; r /= 255; g /= 255; b /= 255;
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b);
    return { h: h, s: mx ? (mx - mn) / mx * 100 : 0, v: mx * 100 };
  }
  function rgbToCmyk(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var k = 1 - Math.max(r, g, b);
    if (k >= 1) return { c: 0, m: 0, y: 0, k: 100 };
    return { c: (1 - r - k) / (1 - k) * 100, m: (1 - g - k) / (1 - k) * 100, y: (1 - b - k) / (1 - k) * 100, k: k * 100 };
  }

  var hex2 = function (n) { return (n + 256).toString(16).slice(1); };
  function toHex(c, withAlpha) {
    var s = "#" + hex2(c.r) + hex2(c.g) + hex2(c.b);
    if (withAlpha !== false && c.a < 1) s += hex2(Math.round(c.a * 255));
    return s;
  }
  function toRgb(c) { return c.a < 1 ? "rgba(" + c.r + ", " + c.g + ", " + c.b + ", " + r2(c.a) + ")" : "rgb(" + c.r + ", " + c.g + ", " + c.b + ")"; }
  function toHsl(c) {
    var h = rgbToHsl(c.r, c.g, c.b), a = Math.round(h.h) + ", " + Math.round(h.s) + "%, " + Math.round(h.l) + "%";
    return c.a < 1 ? "hsla(" + a + ", " + r2(c.a) + ")" : "hsl(" + a + ")";
  }
  function toHsv(c) { var v = rgbToHsv(c.r, c.g, c.b); return "hsv(" + Math.round(v.h) + ", " + Math.round(v.s) + "%, " + Math.round(v.v) + "%)"; }
  function toCmyk(c) { var k = rgbToCmyk(c.r, c.g, c.b); return "cmyk(" + Math.round(k.c) + "%, " + Math.round(k.m) + "%, " + Math.round(k.y) + "%, " + Math.round(k.k) + "%)"; }

  // Sayı ya da yüzde -> 0..max
  function comp(tok, max) {
    tok = tok.trim();
    if (/^[+-]?(\d+\.?\d*|\.\d+)%$/.test(tok)) return parseFloat(tok) / 100 * max;
    if (/^[+-]?(\d+\.?\d*|\.\d+)$/.test(tok)) return parseFloat(tok);
    return NaN;
  }
  function alphaOf(tok) { if (tok == null || tok === "") return 1; var v = comp(tok, 1); return isNaN(v) ? NaN : clamp(v, 0, 1); }
  function hueOf(tok) {
    var m = /^([+-]?(?:\d+\.?\d*|\.\d+))(deg|grad|rad|turn)?$/i.exec(tok.trim());
    if (!m) return NaN;
    var v = parseFloat(m[1]), u = (m[2] || "deg").toLowerCase();
    return u === "turn" ? v * 360 : u === "rad" ? v * 180 / Math.PI : u === "grad" ? v * 0.9 : v;
  }

  // Dönüş: {ok, c:{r,g,b,a}} | {ok:false}. Hex (3/4/6/8, # isteğe bağlı), rgb()/rgba(), hsl()/hsla() (virgüllü ya da boşluklu, "/ alfa"), "255, 128, 0"
  function parse(input) {
    var s = String(input).trim().toLowerCase();
    if (!s) return { ok: false };
    var m = /^#?([0-9a-f]{3,8})$/.exec(s);
    if (m && [3, 4, 6, 8].indexOf(m[1].length) >= 0) {
      var h = m[1];
      if (h.length <= 4) h = h.split("").map(function (x) { return x + x; }).join("");
      return { ok: true, c: { r: parseInt(h.slice(0, 2), 16), g: parseInt(h.slice(2, 4), 16), b: parseInt(h.slice(4, 6), 16), a: h.length === 8 ? Math.round(parseInt(h.slice(6, 8), 16) / 255 * 1000) / 1000 : 1 } };
    }
    var f = /^(rgba?|hsla?)\(\s*(.+?)\s*\)$/.exec(s), fn = f && f[1], body = f ? f[2] : s;
    if (!f && /^[\d.+\-%\s,\/]+$/.test(s) ) fn = "rgb";   // çıplak "255, 128, 0"
    if (!fn) return { ok: false };
    var alpha, main = body, sl = body.indexOf("/");
    if (sl >= 0) { main = body.slice(0, sl); alpha = body.slice(sl + 1); }
    var toks = main.trim().split(/\s*,\s*|\s+/).filter(Boolean);
    if (toks.length === 4 && sl < 0) alpha = toks.pop();
    if (toks.length !== 3) return { ok: false };
    var a = alphaOf(alpha); if (isNaN(a)) return { ok: false };
    if (fn[0] === "r") {
      var r = comp(toks[0], 255), g = comp(toks[1], 255), b = comp(toks[2], 255);
      if (isNaN(r) || isNaN(g) || isNaN(b)) return { ok: false };
      return { ok: true, c: { r: Math.round(clamp(r, 0, 255)), g: Math.round(clamp(g, 0, 255)), b: Math.round(clamp(b, 0, 255)), a: a } };
    }
    var hh = hueOf(toks[0]), ss = comp(toks[1], 100), ll = comp(toks[2], 100);
    if (isNaN(hh) || isNaN(ss) || isNaN(ll)) return { ok: false };
    var rgb = hslToRgb(hh, ss, ll); rgb.a = a;
    return { ok: true, c: rgb };
  }

  // WCAG 2.x göreli parlaklık ve kontrast; yarı saydam ön plan arka planın üstüne bileştirilir
  function lum(c) {
    var f = function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  }
  function over(fg, bg) { var a = fg.a == null ? 1 : fg.a; return { r: Math.round(fg.r * a + bg.r * (1 - a)), g: Math.round(fg.g * a + bg.g * (1 - a)), b: Math.round(fg.b * a + bg.b * (1 - a)), a: 1 }; }
  function contrast(fg, bg) {
    var l1 = lum(over(fg, over(bg, { r: 255, g: 255, b: 255 }))), l2 = lum(over(bg, { r: 255, g: 255, b: 255 }));
    var hi = Math.max(l1, l2), lo = Math.min(l1, l2);
    return (hi + 0.05) / (lo + 0.05);
  }
  function wcag(ratio) {
    var r = Math.floor(ratio * 100) / 100;
    return { ratio: r, aaNormal: r >= 4.5, aaLarge: r >= 3, aaaNormal: r >= 7, aaaLarge: r >= 4.5, ui: r >= 3 };
  }

  var api = { parse: parse, toHex: toHex, toRgb: toRgb, toHsl: toHsl, toHsv: toHsv, toCmyk: toCmyk, rgbToHsl: rgbToHsl, hslToRgb: hslToRgb, lum: lum, contrast: contrast, wcag: wcag, over: over };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.ColorEngine = api;
})(typeof self !== "undefined" ? self : this);
