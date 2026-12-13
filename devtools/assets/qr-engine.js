/* nesimapps.com/devtools: QR cizim yardimcilari. Matris vendor/qr.js'ten gelir; burada SVG metni ve kilitli renk kontrolu uretilir. */
(function (root) {
  "use strict";
  var HEX = /^#[0-9a-f]{6}$/i;
  // Her koyu modul yerine yatay seriler: kucuk, hizli SVG yolu
  function path(rows, margin) {
    var d = "";
    for (var y = 0; y < rows.length; y++) {
      var r = rows[y], x = 0;
      while (x < r.length) {
        if (!r[x]) { x++; continue; }
        var s = x; while (x < r.length && r[x]) x++;
        d += "M" + (s + margin) + " " + (y + margin) + "h" + (x - s) + "v1h-" + (x - s) + "z";
      }
    }
    return d;
  }
  function svg(rows, opt) {
    var n = rows.length + opt.margin * 2, px = opt.size || n * 8;
    var bg = opt.transparent ? "" : '<rect width="' + n + '" height="' + n + '" fill="' + opt.bg + '"/>';
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + n + " " + n + '" width="' + px + '" height="' + px + '" shape-rendering="crispEdges">' +
      bg + '<path d="' + path(rows, opt.margin) + '" fill="' + opt.fg + '"/></svg>';
  }
  function lum(h) {
    var f = function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(parseInt(h.slice(1, 3), 16)) + 0.7152 * f(parseInt(h.slice(3, 5), 16)) + 0.0722 * f(parseInt(h.slice(5, 7), 16));
  }
  // Tarayicilarin okuyabilmesi icin koyu on plan + acik arka plan gerekir (ters renk bircok okuyucuda calismaz)
  function scanWarn(fg, bg) {
    if (!HEX.test(fg) || !HEX.test(bg)) return null;
    var a = lum(fg), b = lum(bg), hi = Math.max(a, b), lo = Math.min(a, b), ratio = (hi + 0.05) / (lo + 0.05);
    if (a > b) return "inverted";
    if (ratio < 4) return "low";
    return null;
  }
  var api = { path: path, svg: svg, scanWarn: scanWarn, HEX: HEX };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.QrEngine = api;
})(typeof self !== "undefined" ? self : this);
