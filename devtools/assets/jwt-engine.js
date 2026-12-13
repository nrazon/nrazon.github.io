/* nesimapps.com/devtools: JWT çözücü. Yalnız okur: header ve payload'ı çözer; İMZAYI DOĞRULAMAZ (anahtar gerekir).
 * Bağımlılık: Base64Engine ve JsonEngine (tarayıcıda önce yüklenir, Node'da require). Ağ isteği yok. */
(function (root) {
  "use strict";
  function decode(token, B, J) {
    token = String(token).trim().replace(/^bearer\s+/i, "").replace(/\s+/g, "");
    if (!token) return { ok: false, code: "empty" };
    var parts = token.split(".");
    if (parts.length !== 3) return { ok: false, code: "parts", args: { n: parts.length } };
    var out = { ok: true, token: token, parts: parts };
    var names = ["header", "payload"];
    for (var i = 0; i < 2; i++) {
      var d = B.decode(parts[i]);
      var arg = { part: names[i] };
      if (!d.ok) return { ok: false, code: "b64", args: { part: names[i], ch: d.args && d.args.ch || "" }, sub: d.code };
      var text = B.utf8(d.bytes);
      if (text === null) return { ok: false, code: "utf8", args: arg };
      var r = J.run("prettify", text, { indent: "  " });
      if (!r.ok) return { ok: false, code: "json", args: { part: names[i], line: r.error.line, col: r.error.col } };
      if (text.replace(/^\s+/, "").charAt(0) !== "{") return { ok: false, code: "notobject", args: arg };
      out[names[i]] = { text: text, pretty: r.out, obj: JSON.parse(text) };
    }
    var sig = B.decode(parts[2]);
    out.signature = { raw: parts[2], bytes: sig.ok ? sig.bytes.length : null };
    return out;
  }
  var api = { decode: decode };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.JwtEngine = api;
})(typeof self !== "undefined" ? self : this);
