/* nesimapps.com/devtools: Base64 motoru. Bayt dizisi <-> Base64 (standart ve URL-safe), UTF-8 güvenli, hata konumlu.
 * Düz btoa/atob Türkçe karakterleri bozar ve hata yerini söylemez. Hem tarayıcıda hem Node testinde çalışır. Ağ isteği yok. */
(function (root) {
  "use strict";
  var STD = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
  var URLS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
  var DEC = new Int16Array(128).fill(-1);
  for (var i = 0; i < 64; i++) { DEC[STD.charCodeAt(i)] = i; DEC[URLS.charCodeAt(i)] = i; }

  function encode(bytes, o) {
    o = o || {};
    var T = o.urlsafe ? URLS : STD, pad = o.pad !== false && !o.nopad;
    var n = bytes.length, outLen = Math.ceil(n / 3) * 4, out = new Uint8Array(outLen), p = 0, k = 0;
    var tc = new Uint8Array(64);
    for (k = 0; k < 64; k++) tc[k] = T.charCodeAt(k);
    for (k = 0; k + 2 < n; k += 3) {
      var v = (bytes[k] << 16) | (bytes[k + 1] << 8) | bytes[k + 2];
      out[p++] = tc[v >> 18]; out[p++] = tc[(v >> 12) & 63]; out[p++] = tc[(v >> 6) & 63]; out[p++] = tc[v & 63];
    }
    var rest = n - k;
    if (rest === 1) {
      var a = bytes[k] << 16;
      out[p++] = tc[a >> 18]; out[p++] = tc[(a >> 12) & 63]; out[p++] = 61; out[p++] = 61;
    } else if (rest === 2) {
      var b = (bytes[k] << 16) | (bytes[k + 1] << 8);
      out[p++] = tc[b >> 18]; out[p++] = tc[(b >> 12) & 63]; out[p++] = tc[(b >> 6) & 63]; out[p++] = 61;
    }
    var end = out.length;
    if (!pad) while (end > 0 && out[end - 1] === 61) end--;
    var s = "", CH = 0x8000;
    for (var q = 0; q < end; q += CH) s += String.fromCharCode.apply(null, out.subarray(q, Math.min(end, q + CH)));
    if (o.wrap) s = s.replace(new RegExp("(.{" + o.wrap + "})", "g"), "$1\n").replace(/\n$/, "");
    return s;
  }

  // Dönüş: {ok:true, bytes, dataUri} | {ok:false, code: char|length|padding, pos, args}
  // Boşluk/satır sonları yok sayılır, iki alfabe de kabul edilir, eksik dolgu (=) hoşgörülür, "data:...;base64," öneki atılır.
  function decode(str) {
    var m = /^\s*data:[^,]*;base64,/i.exec(str), start = m ? m[0].length : 0;
    var n = str.length, out = new Uint8Array(Math.ceil(n * 3 / 4) + 3), p = 0, acc = 0, bits = 0, chars = 0, pads = 0;
    for (var i = start; i < n; i++) {
      var c = str.charCodeAt(i);
      if (c === 32 || c === 10 || c === 13 || c === 9) continue;
      if (c === 61) { pads++; if (pads > 2) return { ok: false, code: "padding", pos: i, args: {} }; continue; }
      if (pads) return { ok: false, code: "padding", pos: i, args: {} };
      var v = c < 128 ? DEC[c] : -1;
      if (v < 0) return { ok: false, code: "char", pos: i, args: { ch: str.charAt(i) } };
      acc = (acc << 6) | v; bits += 6; chars++;
      if (bits >= 8) { bits -= 8; out[p++] = (acc >> bits) & 255; acc &= (1 << bits) - 1; }
    }
    if (chars % 4 === 1) return { ok: false, code: "length", pos: n, args: {} };
    if (pads && (chars + pads) % 4 !== 0) return { ok: false, code: "padding", pos: n, args: {} };
    return { ok: true, bytes: out.subarray(0, p), dataUri: !!m };
  }

  function utf8(bytes) { try { return new TextDecoder("utf-8", { fatal: true }).decode(bytes); } catch (e) { return null; } }
  function toBytes(text) { return new TextEncoder().encode(text); }
  function lineCol(s, pos) {
    var line = 1, last = 0, re = /\r\n?|\n/g, m;
    while ((m = re.exec(s)) && m.index < pos) { line++; last = m.index + m[0].length; }
    return { line: line, col: pos - last + 1 };
  }

  var api = { encode: encode, decode: decode, utf8: utf8, toBytes: toBytes, lineCol: lineCol };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Base64Engine = api;
})(typeof self !== "undefined" ? self : this);
