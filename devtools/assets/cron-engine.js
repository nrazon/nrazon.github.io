/* nesimapps.com/devtools: cron ayrıştırıcı + "sonraki çalışma" hesaplayıcı.
 * Biçimler: Unix 5 alan (dk sa gün ay hgün) ve Quartz/Spring 6-7 alan (sn dk sa gün ay hgün [yıl]; ?, L, W, #).
 * Cümleye çevirme cronstrue ile (vendor/cronstrue.js). Saat dilimi için TimestampEngine gerekir. Ağ isteği yok. */
(function (root) {
  "use strict";
  var MON = { JAN: 1, FEB: 2, MAR: 3, APR: 4, MAY: 5, JUN: 6, JUL: 7, AUG: 8, SEP: 9, OCT: 10, NOV: 11, DEC: 12 };
  var DOW = { SUN: 0, MON: 1, TUE: 2, WED: 3, THU: 4, FRI: 5, SAT: 6 };
  var MACROS = { "@yearly": "0 0 1 1 *", "@annually": "0 0 1 1 *", "@monthly": "0 0 1 * *", "@weekly": "0 0 * * 0", "@daily": "0 0 * * *", "@midnight": "0 0 * * *", "@hourly": "0 * * * *" };

  function CronError(code, args) { this.code = code; this.args = args || {}; }

  // Hafta günü iç gösterimi: 0=Pazar..6=Cumartesi. Unix girişi 0-7 (7=Pazar), Quartz girişi 1-7 (1=Pazar).
  function dowIn(v, quartz) { return quartz ? v - 1 : v % 7; }

  // Tek alan: {raw, any, star, set:{değer:true}, special:[...]}; hata CronError
  function field(raw, name, min, max, names, quartz) {
    var f = { raw: raw, any: false, star: raw.charAt(0) === "*", set: {}, special: [] }, up = raw.toUpperCase();
    if (up === "?") { if (!quartz || (name !== "dom" && name !== "dow")) throw new CronError("token", { field: name, token: raw }); f.any = true; return f; }
    var parts = up.split(",");
    function num(tok, whole) {
      if (names && names[tok] !== undefined) return names[tok];
      if (!/^\d+$/.test(tok)) throw new CronError("token", { field: name, token: whole });
      return +tok;
    }
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i], m;
      if (!p) throw new CronError("token", { field: name, token: raw });
      if (quartz && name === "dom") {
        if (p === "L") { f.special.push({ t: "L", n: 0 }); continue; }
        if (p === "LW") { f.special.push({ t: "LW" }); continue; }
        if ((m = /^L-(\d+)$/.exec(p))) { f.special.push({ t: "L", n: +m[1] }); continue; }
        if ((m = /^(\d+)W$/.exec(p))) { if (+m[1] < 1 || +m[1] > 31) throw new CronError("range", { field: name, token: p, min: 1, max: 31 }); f.special.push({ t: "W", n: +m[1] }); continue; }
      }
      if (quartz && name === "dow") {
        if (p === "L") { f.special.push({ t: "nL", n: 6 }); continue; }
        if ((m = /^([A-Z0-9]+)L$/.exec(p)) && (names[m[1]] !== undefined || /^\d$/.test(m[1]))) { var lv = num(m[1], p); if (lv < 1 || lv > 7) throw new CronError("range", { field: name, token: p, min: 1, max: 7 }); f.special.push({ t: "nL", n: dowIn(lv, true) }); continue; }
        if ((m = /^([A-Z0-9]+)#(\d)$/.exec(p))) { var nv = num(m[1], p); if (nv < 1 || nv > 7 || +m[2] < 1 || +m[2] > 5) throw new CronError("range", { field: name, token: p, min: 1, max: 7 }); f.special.push({ t: "nth", n: dowIn(nv, true), k: +m[2] }); continue; }
      }
      var step = 1, body = p, si = p.indexOf("/");
      if (si >= 0) { body = p.slice(0, si); var st = p.slice(si + 1); if (!/^\d+$/.test(st) || +st < 1) throw new CronError("step", { field: name, token: p }); step = +st; }
      var lo, hi;
      if (body === "*" || body === "?") { lo = min; hi = max; }
      else if ((m = /^([A-Z0-9]+)-([A-Z0-9]+)$/.exec(body))) { lo = num(m[1], p); hi = num(m[2], p); }
      else { lo = num(body, p); hi = si >= 0 ? max : lo; }
      if (lo < min || hi > max || lo > hi) throw new CronError("range", { field: name, token: p, min: min, max: max });
      for (var v = lo; v <= hi; v += step) f.set[name === "dow" ? dowIn(v, quartz) : v] = true;
    }
    return f;
  }

  function normalize(expr) {
    var t = String(expr).trim().replace(/\s+/g, " ");
    return MACROS[t.toLowerCase()] || t;
  }
  // Dönüş: {ok:true, kind:"unix"|"quartz", expr, f:{sec,min,hour,dom,mon,dow,year}} | {ok:false, code, args}
  function parse(expr) {
    var e = normalize(expr), tok = e ? e.split(" ") : [];
    try {
      if (!tok.length) throw new CronError("empty");
      var n = tok.length, kind, f = {};
      if (n === 5) kind = "unix"; else if (n === 6 || n === 7) kind = "quartz"; else throw new CronError("fields", { n: n });
      var q = kind === "quartz", i = 0;
      if (q) f.sec = field(tok[i++], "sec", 0, 59, null, true);
      f.min = field(tok[i++], "min", 0, 59, null, q);
      f.hour = field(tok[i++], "hour", 0, 23, null, q);
      f.dom = field(tok[i++], "dom", 1, 31, null, q);
      f.mon = field(tok[i++], "mon", 1, 12, MON, q);
      f.dow = field(tok[i++], "dow", q ? 1 : 0, q ? 7 : 7, q ? qdowNames() : DOW, q);
      if (q && n === 7) f.year = field(tok[i++], "year", 1970, 2199, null, true);
      return { ok: true, kind: kind, expr: e, f: f };
    } catch (err) {
      if (err instanceof CronError) return { ok: false, code: err.code, args: err.args };
      throw err;
    }
  }
  function qdowNames() { var o = {}; for (var k in DOW) o[k] = DOW[k] + 1; return o; }   // Quartz: SUN=1..SAT=7

  function sortedKeys(f, lo, hi) {
    if (f.any) { var a = []; for (var i = lo; i <= hi; i++) a.push(i); return a; }
    return Object.keys(f.set).map(Number).sort(function (x, y) { return x - y; });
  }
  function daysIn(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); }
  function dowOf(y, m, d) { return new Date(Date.UTC(y, m - 1, d)).getUTCDay(); }

  function domMatch(f, y, m, d) {
    if (f.any) return true;
    if (f.set[d]) return true;
    var last = daysIn(y, m);
    for (var i = 0; i < f.special.length; i++) {
      var s = f.special[i];
      if (s.t === "L" && d === last - s.n) return true;
      if (s.t === "LW") { var w = dowOf(y, m, last); var td = w === 6 ? last - 1 : w === 0 ? last - 2 : last; if (d === td) return true; }
      if (s.t === "W") {
        var n = s.n; if (n > last) continue;
        var wd = dowOf(y, m, n), t = n;
        if (wd === 6) t = n === 1 ? 3 : n - 1; else if (wd === 0) t = n === last ? n - 2 : n + 1;
        if (d === t) return true;
      }
    }
    return false;
  }
  function dowMatch(f, y, m, d, dow) {
    if (f.any) return true;
    if (f.set[dow]) return true;
    var last = daysIn(y, m);
    for (var i = 0; i < f.special.length; i++) {
      var s = f.special[i];
      if (s.t === "nL" && dow === s.n && d + 7 > last) return true;
      if (s.t === "nth" && dow === s.n && Math.ceil(d / 7) === s.k) return true;
    }
    return false;
  }
  function dayMatches(p, y, m, d, dow) {
    var f = p.f;
    if (!f.mon.set[m]) return false;
    if (f.year && !f.year.set[y]) return false;
    var a = domMatch(f.dom, y, m, d), b = dowMatch(f.dow, y, m, d, dow);
    if (p.kind === "unix") return (f.dom.star || f.dow.star) ? (a && b) : (a || b);   // Vixie: ikisi de kısıtlıysa VEYA
    return a && b;
  }

  // fromMs'den SONRAKİ çalışma zamanları (UTC ms), tz'de hesaplanır
  function nextRuns(p, fromMs, count, tz) {
    var T = root.TimestampEngine || require("./timestamp-engine.js");
    var f = p.f, secs = f.sec ? sortedKeys(f.sec, 0, 59) : [0], mins = sortedKeys(f.min, 0, 59), hours = sortedKeys(f.hour, 0, 23);
    var out = [], base = T.parts(fromMs, tz), maxDays = 366 * 12;
    for (var i = 0; i < maxDays && out.length < count; i++) {
      var dt = new Date(Date.UTC(base.y, base.m - 1, base.d + i)), y = dt.getUTCFullYear(), m = dt.getUTCMonth() + 1, d = dt.getUTCDate();
      if (!dayMatches(p, y, m, d, dt.getUTCDay())) continue;
      for (var a = 0; a < hours.length && out.length < count; a++) for (var b = 0; b < mins.length && out.length < count; b++) for (var c = 0; c < secs.length && out.length < count; c++) {
        var ms = T.zonedToMs(y, m, d, hours[a], mins[b], secs[c], 0, tz);
        if (ms > fromMs && (!out.length || ms > out[out.length - 1])) out.push(ms);
      }
    }
    return out;
  }
  var api = { parse: parse, normalize: normalize, nextRuns: nextRuns };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.CronEngine = api;
})(typeof self !== "undefined" ? self : this);
