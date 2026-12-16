/* nesimapps.com/devtools: zaman damgası motoru + saat dilimi yardımcıları (cron motoru da kullanır).
 * Saat dilimi hesabı Intl.DateTimeFormat ile; sunucu/ağ yok. Hem tarayıcıda hem Node testinde çalışır. */
(function (root) {
  "use strict";
  var cache = {};
  function localZone() { return Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC"; }
  function dtf(tz) {
    return cache[tz] || (cache[tz] = new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", second: "numeric" }));
  }
  // O anda tz'nin UTC'den farkı (dakika, doğu pozitif)
  function offsetMin(ms, tz) {
    if (tz === "UTC") return 0;
    var p = dtf(tz).formatToParts(new Date(ms)), o = {};
    for (var i = 0; i < p.length; i++) o[p[i].type] = +p[i].value;
    var asUtc = Date.UTC(o.year, o.month - 1, o.day, o.hour % 24, o.minute, o.second);
    return Math.round((asUtc - Math.floor(ms / 1000) * 1000) / 60000);
  }
  function parts(ms, tz) {
    var off = offsetMin(ms, tz), d = new Date(ms + off * 60000);
    return { y: d.getUTCFullYear(), m: d.getUTCMonth() + 1, d: d.getUTCDate(), h: d.getUTCHours(), mi: d.getUTCMinutes(), s: d.getUTCSeconds(), ms: d.getUTCMilliseconds(), dow: d.getUTCDay(), off: off };
  }
  // tz'deki duvar saatini (y,m,d,h,mi,s,ms) UTC ms'ye çevirir
  function zonedToMs(y, m, d, h, mi, s, ms, tz) {
    var guess = Date.UTC(y, m - 1, d, h, mi, s, ms || 0), off = offsetMin(guess, tz), t = guess - off * 60000, off2 = offsetMin(t, tz);
    // Yaz saati boslugunda (saat ileri alinirken) yazilan saat yoktur: bosluk kadar ileri kayar (02:30 -> 03:30, java.time gibi).
    if (off2 !== off) { var t2 = guess - off2 * 60000; t = offsetMin(t2, tz) === off2 ? t2 : guess - Math.min(off, off2) * 60000; }
    return t;
  }
  function fmtOffset(min) { var a = Math.abs(min); return (min < 0 ? "-" : "+") + String(Math.floor(a / 60)).padStart(2, "0") + ":" + String(a % 60).padStart(2, "0"); }
  var pad = function (n, w) { return String(n).padStart(w || 2, "0"); };
  // 2026-12-13T01:58:19.111+03:00 (tz = "UTC" ise Z)
  function iso(ms, tz) {
    var p = parts(ms, tz);
    return p.y + "-" + pad(p.m) + "-" + pad(p.d) + "T" + pad(p.h) + ":" + pad(p.mi) + ":" + pad(p.s) + "." + pad(p.ms, 3) + (tz === "UTC" ? "Z" : fmtOffset(p.off));
  }

  // Birim: s | ms | us | ns | auto. Rakam sayısına göre: <=11 sn, 12-14 ms, 15-17 µs, 18+ ns.
  function detectUnit(intDigits) { return intDigits <= 11 ? "s" : intDigits <= 14 ? "ms" : intDigits <= 17 ? "us" : "ns"; }
  function toMs(text, unit) {
    var t = String(text).trim().replace(/[_\s,]/g, "");
    if (!/^-?\d+(\.\d+)?$/.test(t)) return { ok: false, code: "nan" };
    var neg = t[0] === "-", abs = neg ? t.slice(1) : t, ip = abs.split(".")[0];
    var u = unit && unit !== "auto" ? unit : detectUnit(ip.replace(/^0+(?=\d)/, "").length);
    var ms;
    if (u === "s") ms = Number(abs) * 1000;
    else if (u === "ms") ms = Number(abs);
    else { var div = u === "us" ? 1000n : 1000000n; ms = Number(BigInt(ip) / div) + (Number(BigInt(ip) % div) / Number(div)); }
    if (neg) ms = -ms;
    if (!isFinite(ms) || Math.abs(ms) > 8.64e15) return { ok: false, code: "range" };
    return { ok: true, ms: Math.round(ms * 1000) / 1000, unit: u, detected: !(unit && unit !== "auto") };
  }

  // Tarih metni -> ms. ISO benzeri biçimi (Z / ±hh:mm yoksa tz'de) kendimiz çözeriz; diğerleri Date.parse (tarayıcı saati).
  var RE = /^\s*(\d{4})-(\d{1,2})-(\d{1,2})(?:[T\s]+(\d{1,2}):(\d{2})(?::(\d{2})(?:[.,](\d{1,9}))?)?)?\s*(Z|[+-]\d{2}(?::?\d{2})?)?\s*$/i;
  function parseDate(text, tz) {
    var m = RE.exec(text);
    if (m) {
      var y = +m[1], mo = +m[2], d = +m[3], h = +(m[4] || 0), mi = +(m[5] || 0), s = +(m[6] || 0), f = m[7] ? Math.round(+("0." + m[7]) * 1000) : 0;
      if (mo < 1 || mo > 12 || d < 1 || d > 31 || h > 23 || mi > 59 || s > 59) return { ok: false, code: "date" };
      var chk = new Date(Date.UTC(y, mo - 1, d)); if (chk.getUTCMonth() !== mo - 1) return { ok: false, code: "date" };
      var ms;
      if (m[8]) {
        var z = m[8].toUpperCase(), off = 0;
        if (z !== "Z") { var sg = z[0] === "-" ? -1 : 1, dg = z.slice(1).replace(":", ""); off = sg * (+dg.slice(0, 2) * 60 + +(dg.slice(2) || 0)); }
        ms = Date.UTC(y, mo - 1, d, h, mi, s, f) - off * 60000;
      } else ms = zonedToMs(y, mo, d, h, mi, s, f, tz);
      return { ok: true, ms: ms, explicitZone: !!m[8] };
    }
    var p = Date.parse(text);
    return isNaN(p) ? { ok: false, code: "date" } : { ok: true, ms: p, fallback: true };
  }

  var api = { localZone: localZone, offsetMin: offsetMin, parts: parts, zonedToMs: zonedToMs, fmtOffset: fmtOffset, iso: iso, detectUnit: detectUnit, toMs: toMs, parseDate: parseDate };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.TimestampEngine = api;
})(typeof self !== "undefined" ? self : this);
