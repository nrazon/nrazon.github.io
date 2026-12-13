// url-engine.js ve guid-engine.js testleri: node tools/devtools_url_guid.test.js
const assert = require("assert");
const U = require("../devtools/assets/url-engine.js");
const G = require("../devtools/assets/guid-engine.js");
let n = 0; const t = (name, f) => { f(); n++; };
t("encode: component ve uri", () => {
  assert.strictEqual(U.encode("a b&c=d/é?😀").out, encodeURIComponent("a b&c=d/é?😀"));
  assert.strictEqual(U.encode("https://x.com/a b?q=é&r=1#h", { mode: "uri" }).out, "https://x.com/a%20b?q=%C3%A9&r=1#h");
  assert.strictEqual(U.encode("a b c", { plus: true }).out, "a+b+c");
  assert.strictEqual(U.encode("").out, "");
});
t("encode: tek basina vekil karakter hata verir", () => {
  const r = U.encode("ab\ud800cd"); assert.ok(!r.ok); assert.strictEqual(r.code, "surrogate"); assert.strictEqual(r.pos, 2);
});
t("decode: gidis-donus (rastgele)", () => {
  for (const s of ["", "Merhaba Dünya", "ığüşöçİĞÜŞÖÇ", "😀 emoji", "a=b&c=d/é?x#y", "100% % %"]) {
    assert.strictEqual(U.decode(U.encode(s).out).out, s.includes("% ") ? s : s);
  }
});
t("decode: + ve boşluk", () => {
  assert.strictEqual(U.decode("a+b%20c").out, "a+b c");
  assert.strictEqual(U.decode("a+b%20c", { plus: true }).out, "a b c");
});
t("decode: hata konumlari", () => {
  let r = U.decode("abc%2"); assert.ok(!r.ok); assert.strictEqual(r.code, "percent"); assert.strictEqual(r.pos, 3);
  r = U.decode("ab%zz"); assert.strictEqual(r.code, "percent"); assert.strictEqual(r.pos, 2);
  r = U.decode("x%"); assert.strictEqual(r.code, "percent"); assert.strictEqual(r.pos, 1);
  r = U.decode("ok%E0%A4%A"); assert.strictEqual(r.code, "percent");
  r = U.decode("ok%FF%FEtail"); assert.strictEqual(r.code, "utf8"); assert.strictEqual(r.pos, 2);
  r = U.decode("%E2%82"); assert.strictEqual(r.code, "utf8");
  assert.deepStrictEqual(U.lineCol("ab\ncd", 4), { line: 2, col: 2 });
});
t("decode: decodeURIComponent ile esdeger", () => {
  for (let i = 0; i < 300; i++) {
    const s = Array.from({ length: 12 }, () => String.fromCodePoint(Math.random() < .5 ? 32 + Math.floor(Math.random() * 95) : 0xa0 + Math.floor(Math.random() * 0x2000))).join("");
    const e = encodeURIComponent(s); assert.strictEqual(U.decode(e).out, decodeURIComponent(e));
  }
});
t("parseQuery", () => {
  assert.deepStrictEqual(U.parseQuery("?a=1&b=%C3%A9&c&d=x+y&e=%zz&=v"), [["a", "1"], ["b", "é"], ["c", ""], ["d", "x y"], ["e", "%zz"], ["", "v"]]);
  assert.deepStrictEqual(U.parseQuery(""), []);
});
const re = { D: /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/, N: /^[0-9a-f]{32}$/, B: /^\{[0-9a-f-]{36}\}$/, P: /^\([0-9a-f-]{36}\)$/ };
t("GUID biçimleri", () => {
  for (const f of "DNBP") { const [g] = G.generate({ fmt: f }); assert.ok(re[f].test(g), f + " " + g); }
  const [u] = G.generate({ fmt: "B", upper: true }); assert.ok(/^\{[0-9A-F-]{36}\}$/.test(u));
});
t("v4: sürüm/varyant bitleri, benzersizlik", () => {
  const a = G.generate({ count: 1000, version: "4" }); assert.strictEqual(new Set(a).size, 1000);
  for (const g of a) assert.ok(/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(g), g);
});
t("v7: sürüm/varyant, zaman damgası, artan sıra (aynı ms'de bile)", () => {
  const before = Date.now(); const a = G.generate({ count: 1000, version: "7" }); const after = Date.now();
  for (const g of a) assert.ok(/^[0-9a-f]{8}-[0-9a-f]{4}-7[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(g), g);
  assert.strictEqual(new Set(a).size, 1000);
  assert.deepStrictEqual([...a].sort(), a, "string sirasi uretim sirasiyla ayni olmali");
  const ms = parseInt(a[0].replace(/-/g, "").slice(0, 12), 16);
  assert.ok(ms >= before - 1 && ms <= after + 2000, "zaman damgasi bugunu gostermeli: " + ms);
});
t("v7: ardışık çağrılar da artan", () => {
  const all = []; for (let i = 0; i < 50; i++) all.push(...G.generate({ count: 20, version: "7" }));
  assert.deepStrictEqual([...all].sort(), all);
});
t("sayı sınırları", () => {
  assert.strictEqual(G.generate({ count: 0 }).length, 1); assert.strictEqual(G.generate({ count: 99999 }).length, 1000);
});
console.log("devtools_url_guid.test.js: " + n + " grup GECTI");
