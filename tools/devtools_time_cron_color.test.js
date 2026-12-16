// timestamp-engine, cron-engine, color-engine testleri: node tools/devtools_time_cron_color.test.js
const assert = require("assert");
const T = require("../devtools/assets/timestamp-engine.js");
global.TimestampEngine = T;
const C = require("../devtools/assets/cron-engine.js");
const K = require("../devtools/assets/color-engine.js");
let n = 0; const t = (name, f) => { f(); n++; };

t("saat dilimi farkları (Istanbul sabit +3, New_York yaz/kış)", () => {
  assert.strictEqual(T.offsetMin(Date.UTC(2026, 11, 13), "Europe/Istanbul"), 180);
  assert.strictEqual(T.offsetMin(Date.UTC(2026, 0, 15, 12), "America/New_York"), -300);
  assert.strictEqual(T.offsetMin(Date.UTC(2026, 6, 15, 12), "America/New_York"), -240);
  assert.strictEqual(T.offsetMin(Date.UTC(2026, 5, 1), "Asia/Kolkata"), 330);
  assert.strictEqual(T.offsetMin(Date.UTC(2026, 5, 1), "UTC"), 0);
});
t("zonedToMs gidiş-dönüş + ISO", () => {
  const ms = T.zonedToMs(2026, 12, 13, 1, 58, 19, 111, "Europe/Istanbul");
  assert.strictEqual(ms, Date.UTC(2026, 11, 12, 22, 58, 19, 111));
  assert.strictEqual(T.iso(ms, "Europe/Istanbul"), "2026-12-13T01:58:19.111+03:00");
  assert.strictEqual(T.iso(ms, "UTC"), "2026-12-12T22:58:19.111Z");
  assert.strictEqual(T.iso(Date.UTC(2026, 6, 1, 12), "America/New_York"), "2026-07-01T08:00:00.000-04:00");
  assert.strictEqual(T.parts(ms, "Europe/Istanbul").dow, 0);   // Pazar
});
t("birim algılama ve çevirme", () => {
  assert.strictEqual(T.toMs("1797116299").ms, 1797116299000);
  assert.strictEqual(T.toMs("1797116299111").ms, 1797116299111);
  assert.strictEqual(T.toMs("1797116299111222").ms, 1797116299111.222);
  assert.strictEqual(T.toMs("1797116299111222333").unit, "ns");
  assert.strictEqual(T.toMs("1797116299.5").ms, 1797116299500);
  assert.strictEqual(T.toMs("1797116299", "ms").ms, 1797116299);
  assert.strictEqual(T.toMs("-86400").ms, -86400000);
  assert.strictEqual(T.toMs("0").ms, 0);
  assert.strictEqual(T.toMs("12a").code, "nan"); assert.strictEqual(T.toMs("").code, "nan");
  assert.strictEqual(T.toMs("99999999999999999999999999", "s").code, "range");
});
t("tarih metni çözme", () => {
  assert.strictEqual(T.parseDate("2026-12-13T01:58:19+03:00", "UTC").ms, Date.UTC(2026, 11, 12, 22, 58, 19));
  assert.strictEqual(T.parseDate("2026-12-13 01:58", "Europe/Istanbul").ms, Date.UTC(2026, 11, 12, 22, 58, 0));
  assert.strictEqual(T.parseDate("2026-12-13T01:58:19.5Z", "Asia/Tokyo").ms, Date.UTC(2026, 11, 13, 1, 58, 19, 500));
  assert.strictEqual(T.parseDate("2026-12-13", "UTC").ms, Date.UTC(2026, 11, 13));
  assert.ok(!T.parseDate("2026-02-30", "UTC").ok); assert.ok(!T.parseDate("blah", "UTC").ok);
  assert.ok(T.parseDate("Dec 13, 2026 10:00 UTC", "UTC").fallback);
});

const runs = (e, from, k, tz) => { const p = C.parse(e); assert.ok(p.ok, e + " " + JSON.stringify(p)); return C.nextRuns(p, from, k, tz || "UTC").map((m) => new Date(m).toISOString().slice(0, 16)); };
const F = Date.UTC(2026, 11, 13, 0, 0, 0);   // Pazar
t("cron: Unix", () => {
  assert.deepStrictEqual(runs("*/15 * * * *", F, 3), ["2026-12-13T00:15", "2026-12-13T00:30", "2026-12-13T00:45"]);
  assert.deepStrictEqual(runs("0 9 * * 1-5", F, 3), ["2026-12-14T09:00", "2026-12-15T09:00", "2026-12-16T09:00"]);
  assert.deepStrictEqual(runs("0 9 * * mon,fri", F, 2), ["2026-12-14T09:00", "2026-12-18T09:00"]);
  assert.deepStrictEqual(runs("0 0 * * 7", F, 2), ["2026-12-20T00:00", "2026-12-27T00:00"]);   // 7 = Pazar
  assert.deepStrictEqual(runs("30 9 15 * 1", F, 3), ["2026-12-14T09:30", "2026-12-15T09:30", "2026-12-21T09:30"]);   // gün VEYA hafta günü
  assert.deepStrictEqual(runs("0 0 29 2 *", F, 2), ["2028-02-29T00:00", "2032-02-29T00:00"]);
  assert.deepStrictEqual(runs("@daily", F, 2), ["2026-12-14T00:00", "2026-12-15T00:00"]);
  assert.deepStrictEqual(runs("0 0 1 jan,jul *", F, 2), ["2027-01-01T00:00", "2027-07-01T00:00"]);
  assert.deepStrictEqual(runs("5-10/2 0 * * *", F, 3), ["2026-12-13T00:05", "2026-12-13T00:07", "2026-12-13T00:09"]);
});
t("cron: Quartz", () => {
  assert.deepStrictEqual(runs("0 0 12 ? * MON#2", F, 2), ["2026-12-14T12:00", "2027-01-11T12:00"]);
  assert.deepStrictEqual(runs("0 0 12 L * ?", F, 2), ["2026-12-31T12:00", "2027-01-31T12:00"]);
  assert.deepStrictEqual(runs("0 15 10 15W * ?", F, 1), ["2026-12-15T10:15"]);
  assert.deepStrictEqual(runs("0 0 12 ? * 6L", F, 2), ["2026-12-25T12:00", "2027-01-29T12:00"]);
  assert.deepStrictEqual(runs("0 0 12 LW * ?", F, 1), ["2026-12-31T12:00"]);
  assert.deepStrictEqual(runs("0 0 12 L-2 * ?", F, 1), ["2026-12-29T12:00"]);
  assert.deepStrictEqual(runs("0 0 0 1 1 ? 2028", F, 1), ["2028-01-01T00:00"]);
  assert.deepStrictEqual(runs("30 0/20 9 * * ?", F, 3), ["2026-12-13T09:00", "2026-12-13T09:20", "2026-12-13T09:40"]);
});
t("cron: saat dilimi ve yaz saati", () => {
  assert.deepStrictEqual(runs("0 9 * * *", F, 1, "Europe/Istanbul"), ["2026-12-13T06:00"]);        // 09:00 +03 = 06:00 UTC
  assert.deepStrictEqual(runs("0 9 * * *", Date.UTC(2026, 2, 6), 3, "America/New_York"), ["2026-03-06T14:00", "2026-03-07T14:00", "2026-03-08T13:00"]);   // 8 Mart'ta saat ileri
  assert.deepStrictEqual(runs("30 2 * * *", Date.UTC(2027, 2, 13), 3, "America/New_York"), ["2027-03-13T07:30", "2027-03-14T07:30", "2027-03-15T06:30"]);   // 02:30 yok: 03:30'a kayar
  assert.strictEqual(T.zonedToMs(2027, 3, 28, 2, 30, 0, 0, "Europe/Berlin"), Date.UTC(2027, 2, 28, 1, 30));
});
t("cron: hatalar", () => {
  const e = (x) => C.parse(x);
  assert.strictEqual(e("").code, "empty"); assert.strictEqual(e("* * * *").code, "fields"); assert.strictEqual(e("* * * * * * * *").args.n, 8);
  assert.strictEqual(e("61 * * * *").code, "range"); assert.strictEqual(e("* 24 * * *").code, "range"); assert.strictEqual(e("* * 0 * *").code, "range");
  assert.strictEqual(e("*/0 * * * *").code, "step"); assert.strictEqual(e("a * * * *").code, "token"); assert.strictEqual(e("? * * * *").code, "token");
  assert.strictEqual(e("0 0 12 ? * 8").code, "range"); assert.strictEqual(e("5-1 * * * *").code, "range"); assert.strictEqual(e("0 0 * * 8").code, "range");
});

t("renk: hex/rgb/hsl çözme", () => {
  const p = (s) => K.parse(s).c;
  assert.deepStrictEqual(p("#ff8000"), { r: 255, g: 128, b: 0, a: 1 });
  assert.deepStrictEqual(p("F80"), { r: 255, g: 136, b: 0, a: 1 });
  assert.deepStrictEqual(p("#f808"), { r: 255, g: 136, b: 0, a: 0.533 });
  assert.deepStrictEqual(p("#ff800080"), { r: 255, g: 128, b: 0, a: 0.502 });
  assert.deepStrictEqual(p("rgb(255, 128, 0)"), { r: 255, g: 128, b: 0, a: 1 });
  assert.deepStrictEqual(p("rgba(255 128 0 / 50%)"), { r: 255, g: 128, b: 0, a: 0.5 });
  assert.deepStrictEqual(p("rgb(100%, 50%, 0%)"), { r: 255, g: 128, b: 0, a: 1 });
  assert.deepStrictEqual(p("255, 128, 0"), { r: 255, g: 128, b: 0, a: 1 });
  assert.deepStrictEqual(p("hsl(30, 100%, 50%)"), { r: 255, g: 128, b: 0, a: 1 });
  assert.deepStrictEqual(p("hsl(0.5turn 100% 50%)"), { r: 0, g: 255, b: 255, a: 1 });
  assert.deepStrictEqual(p("hsla(120, 100%, 25%, 0.5)"), { r: 0, g: 128, b: 0, a: 0.5 });
  for (const bad of ["", "#12", "#ggg", "rgb(1,2)", "rgb(a,b,c)", "hsl(1,2,3,4,5)", "blue", "#12345"]) assert.ok(!K.parse(bad).ok, bad);
});
t("renk: biçimler ve gidiş-dönüş", () => {
  const c = { r: 255, g: 128, b: 0, a: 1 };
  assert.strictEqual(K.toHex(c), "#ff8000"); assert.strictEqual(K.toRgb(c), "rgb(255, 128, 0)"); assert.strictEqual(K.toHsl(c), "hsl(30, 100%, 50%)");
  assert.strictEqual(K.toHsv(c), "hsv(30, 100%, 100%)"); assert.strictEqual(K.toCmyk(c), "cmyk(0%, 50%, 100%, 0%)");
  assert.strictEqual(K.toHex({ r: 0, g: 0, b: 0, a: 0.5 }), "#00000080"); assert.strictEqual(K.toRgb({ r: 1, g: 2, b: 3, a: 0.5 }), "rgba(1, 2, 3, 0.5)");
  for (let i = 0; i < 2000; i++) {
    const r = Math.floor(Math.random() * 256), g = Math.floor(Math.random() * 256), b = Math.floor(Math.random() * 256);
    const h = K.rgbToHsl(r, g, b), back = K.hslToRgb(h.h, h.s, h.l);
    assert.ok(Math.abs(back.r - r) <= 1 && Math.abs(back.g - g) <= 1 && Math.abs(back.b - b) <= 1, [r, g, b, back].join());
    assert.deepStrictEqual(K.parse(K.toHex({ r, g, b, a: 1 })).c, { r, g, b, a: 1 });
  }
});
t("renk: WCAG kontrast (bilinen değerler)", () => {
  const W = { r: 255, g: 255, b: 255, a: 1 }, Bk = { r: 0, g: 0, b: 0, a: 1 };
  assert.strictEqual(K.wcag(K.contrast(Bk, W)).ratio, 21);
  assert.strictEqual(K.wcag(K.contrast(W, W)).ratio, 1);
  const g = K.parse("#777777").c; assert.strictEqual(K.wcag(K.contrast(g, W)).ratio, 4.47);        // beyaz üstünde #777: AA'ya kıl payı takılır
  assert.ok(!K.wcag(K.contrast(g, W)).aaNormal && K.wcag(K.contrast(g, W)).aaLarge);
  const g2 = K.parse("#767676").c; assert.ok(K.wcag(K.contrast(g2, W)).aaNormal);                    // #767676 en açık AA gri
  assert.strictEqual(K.wcag(K.contrast(K.parse("#0000ff").c, W)).ratio, 8.59);
  assert.ok(K.wcag(K.contrast({ r: 0, g: 0, b: 0, a: 0 }, W)).ratio < 1.01);                        // tam saydam siyah = beyaz üstünde beyaz
});
console.log("devtools_time_cron_color.test.js: " + n + " grup GECTI");
