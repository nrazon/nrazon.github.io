/* nesimapps.com/devtools: JSON motoru (katı RFC 8259 ayrıştırıcı + biçimlendirici).
 * Neden kendi ayrıştırıcımız: JSON.parse büyük sayıları (12345678901234567890) bozar ve hata konumunu her tarayıcıda
 * farklı bildirir. Burada sayılar ve dizgeler ham metin olarak korunur, hata konumu (satır/sütun) hep aynıdır.
 * Hem Web Worker'da (importScripts) hem Node testinde (require) çalışır. Ağ isteği yok. */
(function (root) {
  "use strict";

  function Obj(k, v) { this.k = k; this.v = v; }

  function JsonError(code, pos, args) { this.code = code; this.pos = pos; this.args = args || {}; }

  var NUM = /-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?/y;
  var STR = /"(?:[^"\\\u0000-\u001f]+|\\(?:["\\\/bfnrt]|u[0-9a-fA-F]{4}))*"/y;

  // Hata kodları: eof, char, key, colon, sep, trailing_comma, single_quote, comment, number, ctrl, escape, extra, depth
  function parse(s) {
    var i = 0, n = s.length, nodes = 0, maxDepth = 0, depth = 0;

    function ws() {
      while (i < n) {
        var c = s.charCodeAt(i);
        if (c === 32 || c === 10 || c === 13 || c === 9) i++; else break;
      }
    }
    function bad(pos) {
      if (pos >= n) return new JsonError("eof", n);
      var ch = s.charAt(pos);
      if (ch === "'") return new JsonError("single_quote", pos);
      if (ch === "/") return new JsonError("comment", pos);
      return new JsonError("char", pos, { ch: ch });
    }
    function str() {
      STR.lastIndex = i;
      var m = STR.exec(s);
      if (m) { var r = m[0]; i += r.length; return r; }
      // Hatanın yerini bul
      var j = i + 1;
      while (j < n) {
        var c = s.charCodeAt(j);
        if (c === 34) break;
        if (c < 32) throw new JsonError("ctrl", j);
        if (c === 92) {
          var e = s.charAt(j + 1);
          if (e === "u") {
            for (var q = 2; q <= 5; q++) if (!/[0-9a-fA-F]/.test(s.charAt(j + q))) throw new JsonError("escape", j);
            j += 6; continue;
          }
          if ("\"\\/bfnrt".indexOf(e) < 0 || e === "") throw new JsonError("escape", j);
          j += 2; continue;
        }
        j++;
      }
      throw new JsonError("eof", n, { open: i });
    }
    function value() {
      ws();
      if (i >= n) throw new JsonError("eof", n);
      var c = s.charCodeAt(i);
      nodes++;
      if (c === 123) { // {
        if (++depth > maxDepth) maxDepth = depth;
        i++;
        var ks = [], vs = [];
        ws();
        if (s.charCodeAt(i) === 125) { i++; depth--; return new Obj(ks, vs); }
        for (;;) {
          ws();
          if (i >= n) throw new JsonError("eof", n);
          if (s.charCodeAt(i) !== 34) {
            if (s.charCodeAt(i) === 125 && ks.length) throw new JsonError("trailing_comma", i);
            var b = bad(i);
            throw b.code === "char" ? new JsonError("key", i, { ch: s.charAt(i) }) : b;
          }
          var key = str();
          ws();
          if (i >= n) throw new JsonError("eof", n);
          if (s.charCodeAt(i) !== 58) throw new JsonError("colon", i, { ch: s.charAt(i) });
          i++;
          var v = value();
          ks.push(key); vs.push(v);
          ws();
          if (i >= n) throw new JsonError("eof", n);
          var d = s.charCodeAt(i);
          if (d === 44) { i++; continue; }
          if (d === 125) { i++; break; }
          throw new JsonError("sep", i, { close: "}", ch: s.charAt(i) });
        }
        depth--;
        return new Obj(ks, vs);
      }
      if (c === 91) { // [
        if (++depth > maxDepth) maxDepth = depth;
        i++;
        var arr = [];
        ws();
        if (s.charCodeAt(i) === 93) { i++; depth--; return arr; }
        for (;;) {
          ws();
          if (s.charCodeAt(i) === 93 && arr.length) throw new JsonError("trailing_comma", i);
          arr.push(value());
          ws();
          if (i >= n) throw new JsonError("eof", n);
          var e = s.charCodeAt(i);
          if (e === 44) { i++; continue; }
          if (e === 93) { i++; break; }
          throw new JsonError("sep", i, { close: "]", ch: s.charAt(i) });
        }
        depth--;
        return arr;
      }
      if (c === 34) return str();
      if (c === 116) { if (s.substr(i, 4) === "true") { i += 4; return "true"; } throw bad(i); }
      if (c === 102) { if (s.substr(i, 5) === "false") { i += 5; return "false"; } throw bad(i); }
      if (c === 110) { if (s.substr(i, 4) === "null") { i += 4; return "null"; } throw bad(i); }
      if (c === 45 || (c >= 48 && c <= 57)) {
        NUM.lastIndex = i;
        var m = NUM.exec(s);
        if (!m) throw new JsonError("number", i);
        var nx = s.charCodeAt(i + m[0].length);
        if ((nx >= 48 && nx <= 57) || nx === 46 || nx === 101 || nx === 69) throw new JsonError("number", i);
        i += m[0].length;
        return m[0];
      }
      throw bad(i);
    }

    var v;
    try {
      v = value();
    } catch (err) {
      if (err instanceof RangeError) throw new JsonError("depth", i);
      throw err;
    }
    ws();
    if (i < n) throw new JsonError("extra", i, { ch: s.charAt(i) });
    return { value: v, stats: { nodes: nodes, depth: maxDepth } };
  }

  // Karakter konumundan satır/sütun (1 tabanlı). Satır sonları CodeMirror ile aynı: \r\n, \n, \r.
  function lineCol(s, pos) {
    var line = 1, last = 0, re = /\r\n?|\n/g, m;
    re.lastIndex = 0;
    while ((m = re.exec(s)) && m.index < pos) { line++; last = m.index + m[0].length; }
    return { line: line, col: pos - last + 1 };
  }

  function write(v, ind, out, level) {
    if (typeof v === "string") { out.push(v); return; }
    var pad, padIn;
    if (v instanceof Obj) {
      var len = v.k.length;
      if (!len) { out.push("{}"); return; }
      if (ind === null) {
        out.push("{");
        for (var a = 0; a < len; a++) { if (a) out.push(","); out.push(v.k[a], ":"); write(v.v[a], ind, out, 0); }
        out.push("}");
      } else {
        padIn = "\n" + repeat(ind, level + 1); pad = "\n" + repeat(ind, level);
        out.push("{");
        for (var b = 0; b < len; b++) { out.push(b ? "," : "", padIn, v.k[b], ": "); write(v.v[b], ind, out, level + 1); }
        out.push(pad, "}");
      }
      return;
    }
    var m = v.length;
    if (!m) { out.push("[]"); return; }
    if (ind === null) {
      out.push("[");
      for (var c = 0; c < m; c++) { if (c) out.push(","); write(v[c], ind, out, 0); }
      out.push("]");
    } else {
      padIn = "\n" + repeat(ind, level + 1); pad = "\n" + repeat(ind, level);
      out.push("[");
      for (var d = 0; d < m; d++) { out.push(d ? "," : "", padIn); write(v[d], ind, out, level + 1); }
      out.push(pad, "]");
    }
  }
  var rep = {};
  function repeat(ind, n) { var k = ind + "|" + n; return rep[k] || (rep[k] = new Array(n + 1).join(ind)); }

  function decodeKey(raw) { return raw.indexOf("\\") < 0 ? raw.slice(1, -1) : JSON.parse(raw); }

  // Tüm seviyelerde anahtar sıralama (nesne anahtarları sıralanır, dizi elemanlarının sırası korunur). Yerinde değiştirir.
  function sortKeys(v, opts) {
    var ic = opts && opts.ignoreCase, desc = opts && opts.desc;
    (function rec(x) {
      if (typeof x === "string") return;
      if (x instanceof Obj) {
        var len = x.k.length, idx = new Array(len), dk = new Array(len), a;
        for (a = 0; a < len; a++) { idx[a] = a; var t = decodeKey(x.k[a]); dk[a] = ic ? t.toLowerCase() : t; }
        idx.sort(function (p, q) { var r = dk[p] < dk[q] ? -1 : dk[p] > dk[q] ? 1 : 0; return desc ? -r : r; });
        var nk = new Array(len), nv = new Array(len);
        for (a = 0; a < len; a++) { nk[a] = x.k[idx[a]]; nv[a] = x.v[idx[a]]; }
        x.k = nk; x.v = nv;
        for (a = 0; a < len; a++) rec(nv[a]);
      } else {
        for (var b = 0; b < x.length; b++) rec(x[b]);
      }
    })(v);
    return v;
  }

  function serialize(v, indent) {
    var out = [];
    write(v, indent === "compact" ? null : indent, out, 0);
    return out.join("");
  }

  // op: validate | prettify | compress | sort. indent: "  " | "    " | "\t". Dönüş: {ok, out, stats} | {ok:false, error:{code,args,pos,line,col}}
  function run(op, text, o) {
    o = o || {};
    var t0 = Date.now(), p;
    try {
      p = parse(text);
    } catch (e) {
      if (!(e instanceof JsonError)) throw e;
      var lc = lineCol(text, e.pos);
      return { ok: false, error: { code: e.code, args: e.args, pos: e.pos, line: lc.line, col: lc.col } };
    }
    var out = "";
    if (op === "prettify") out = serialize(p.value, o.indent || "  ");
    else if (op === "compress") out = serialize(p.value, "compact");
    else if (op === "sort") out = serialize(sortKeys(p.value, o), o.indent || "  ");
    return { ok: true, out: out, stats: p.stats, ms: Date.now() - t0 };
  }

  var api = { parse: parse, run: run, lineCol: lineCol, serialize: serialize, sortKeys: sortKeys, Obj: Obj, JsonError: JsonError };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.JsonEngine = api;
})(typeof self !== "undefined" ? self : this);
