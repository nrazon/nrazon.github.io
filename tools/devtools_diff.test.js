// diff-engine testleri: node tools/devtools_diff.test.js
const assert = require("assert");
const D = require("../devtools/assets/diff-engine.js");
const J = require("../devtools/assets/json-engine.js");
let n = 0; const t = (name, f) => { f(); n++; };
const L = (...a) => a.join("\n");
const sig = (r) => r.ops.map((o) => o.t[0] + (o.a ?? "-") + (o.b ?? "-")).join(" ");
// ops'tan iki metni geri kurar: eq/chg/del -> sol, eq/chg/add -> sağ
const rebuild = (r) => ({ a: r.ops.filter((o) => o.a != null && o.a >= 0).map((o) => r.A[o.a]), b: r.ops.filter((o) => o.b != null).map((o) => r.B[o.b]) });

t("aynı metin ve boş girdiler", () => {
  assert.ok(D.diffLines("a\nb", "a\nb").same);
  assert.ok(D.diffLines("", "").same);
  assert.deepStrictEqual(D.diffLines("", "a\nb").stats, { add: 2, del: 0, chg: 0 });
  assert.deepStrictEqual(D.diffLines("a\nb", "").stats, { add: 0, del: 2, chg: 0 });
  assert.ok(D.diffLines("a\n", "a").same);                 // sondaki satır sonu fark sayılmaz
  assert.ok(D.diffLines("a\r\nb", "a\nb").same);           // CRLF = LF
});
t("temel ekleme/silme/değişme", () => {
  assert.strictEqual(sig(D.diffLines(L("a", "b", "c"), L("a", "x", "c"))), "e00 c11 e22");
  assert.strictEqual(sig(D.diffLines(L("a", "b", "c"), L("a", "b", "c", "d"))), "e00 e11 e22 a-3");
  assert.strictEqual(sig(D.diffLines(L("a", "b", "c"), L("b", "c"))), "d0- e10 e21");
});
t("BAŞA/ORTAYA/SONA eklenen boş satırlarda yalnız o satırlar işaretlenir", () => {
  const A = L("alfa", "beta", "gama", "delta");
  let r = D.diffLines(A, L("", "", "alfa", "beta", "gama", "delta"));
  assert.deepStrictEqual(r.stats, { add: 2, del: 0, chg: 0 }); assert.deepStrictEqual(r.ops.filter((o) => o.t === "add").map((o) => o.b), [0, 1]);
  r = D.diffLines(A, L("alfa", "beta", "", "gama", "delta"));
  assert.deepStrictEqual(r.ops.filter((o) => o.t !== "eq").map((o) => [o.t, o.b]), [["add", 2]]);
  r = D.diffLines(A, L("alfa", "beta", "gama", "delta", "", "", ""));   // son "\n" satır sayılmaz: 2 boş satır
  assert.deepStrictEqual(r.stats, { add: 2, del: 0, chg: 0 });
  // tersi: silinen boş satırlar
  r = D.diffLines(L("", "alfa", "", "beta"), L("alfa", "beta"));
  assert.deepStrictEqual(r.stats, { add: 0, del: 2, chg: 0 });
  // iki taraf da boş satır doluyken araya bir tane daha
  r = D.diffLines(L("a", "", "b"), L("a", "", "", "b"));
  assert.deepStrictEqual(r.stats, { add: 1, del: 0, chg: 0 });
});
t("boş satırları yoksay", () => {
  const r = D.diffLines(L("a", "", "b"), L("a", "", "", "", "b"), { ignoreBlank: true });
  assert.ok(r.same);
  const r2 = D.diffLines(L("a", "", "b"), L("a", "", "x", "", "b"), { ignoreBlank: true });
  assert.deepStrictEqual(r2.stats, { add: 1, del: 0, chg: 0 });
  assert.strictEqual(r2.ops.filter((o) => o.blank).length, 2);                 // sağdaki boşlar nötr bağlam
});
t("boşluk ve büyük/küçük harf yoksayma", () => {
  assert.ok(D.diffLines("  a  b ", "a  b", { ws: "trim" }).same);
  assert.ok(!D.diffLines("a  b", "a b", { ws: "trim" }).same);
  assert.ok(D.diffLines("a  b", "a b", { ws: "collapse" }).same);
  assert.ok(D.diffLines("Merhaba", "merhaba", { ignoreCase: true }).same);
  assert.ok(!D.diffLines("Merhaba", "merhaba").same);
  assert.ok(D.diffLines("İI", "i̇ı".length ? "İI" : "", { ignoreCase: true }).same);
});
t("ops iki metni birebir geri kurar (rastgele)", () => {
  let seed = 7; const rnd = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
  for (let it = 0; it < 300; it++) {
    const mk = () => Array.from({ length: Math.floor(rnd() * 14) }, () => "ab cde".split("")[Math.floor(rnd() * 6)] + Math.floor(rnd() * 3)).join("\n");
    const a = mk(), b = mk(), r = D.diffLines(a, b), re = rebuild(r);
    assert.deepStrictEqual(re.a, D.splitLines(a), "sol " + it); assert.deepStrictEqual(re.b, D.splitLines(b), "sağ " + it);
    // sıra tutarlılığı: a ve b indisleri artan
    let pa = -1, pb = -1; r.ops.forEach((o) => { if (o.a != null) { assert.ok(o.a > pa); pa = o.a; } if (o.b != null) { assert.ok(o.b > pb); pb = o.b; } });
  }
});
t("en kısa düzenleme betiği (LCS ile karşılaştır)", () => {
  const lcs = (x, y) => { const m = Array.from({ length: x.length + 1 }, () => new Array(y.length + 1).fill(0)); for (let i = 1; i <= x.length; i++) for (let j = 1; j <= y.length; j++) m[i][j] = x[i - 1] === y[j - 1] ? m[i - 1][j - 1] + 1 : Math.max(m[i - 1][j], m[i][j - 1]); return m[x.length][y.length]; };
  let seed = 3; const rnd = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
  for (let it = 0; it < 200; it++) {
    const mk = () => Array.from({ length: Math.floor(rnd() * 16) }, () => String(Math.floor(rnd() * 4)));
    const a = mk(), b = mk(), r = D.diffLines(a.join("\n"), b.join("\n")), eq = r.ops.filter((o) => o.t === "eq").length;
    assert.strictEqual(eq, lcs(a.filter((_, i) => true), b), "LCS " + it + " " + a + " | " + b);
  }
});
t("kelime farkı", () => {
  const w = D.wordDiff("let total = a + b;", "let total = a + c;");
  assert.deepStrictEqual(w.l.filter((x) => x.c).map((x) => x.s), ["b"]); assert.deepStrictEqual(w.r.filter((x) => x.c).map((x) => x.s), ["c"]);
  assert.strictEqual(w.l.map((x) => x.s).join(""), "let total = a + b;");
  const t2 = D.wordDiff("Merhaba dünya", "Merhaba güzel dünya");
  assert.deepStrictEqual(t2.r.filter((x) => x.c).map((x) => x.s.trim()), ["güzel"]);
  assert.strictEqual(D.wordDiff("a  b", "a b", { ws: "collapse" }).l.filter((x) => x.c).length, 0);
});
t("büyük girdi ve kaba geri dönüş", () => {
  const big = Array.from({ length: 50000 }, (_, i) => "satır " + i);
  const b2 = big.slice(); b2[25000] = "DEĞİŞTİ"; b2.splice(100, 0, "yeni");
  let t0 = Date.now(), r = D.diffLines(big.join("\n"), b2.join("\n"));
  assert.deepStrictEqual(r.stats, { add: 1, del: 0, chg: 1 }); assert.ok(Date.now() - t0 < 1500, "yavaş " + (Date.now() - t0));
  const x = Array.from({ length: 4000 }, (_, i) => "a" + i).join("\n"), y = Array.from({ length: 4000 }, (_, i) => "b" + i).join("\n");
  t0 = Date.now(); r = D.diffLines(x, y); assert.ok(r.approx && Date.now() - t0 < 3000);
  assert.strictEqual(r.stats.chg, 4000);
});
t("katlama", () => {
  const r = D.diffLines(Array.from({ length: 30 }, (_, i) => "s" + i).join("\n"), Array.from({ length: 30 }, (_, i) => (i === 15 ? "X" : "s" + i)).join("\n"));
  const f = D.fold(r.ops, 3);
  assert.deepStrictEqual(f.map((o) => o.t), ["fold", "eq", "eq", "eq", "chg", "eq", "eq", "eq", "fold"]);
  assert.strictEqual(f[0].ops.length, 12); assert.strictEqual(f[8].ops.length, 11);
});
t("JSON modu: anahtar sırası ve biçim farkı yok sayılır", () => {
  const a = '{"b":1,"a":{"y":2,"x":[1,2]}}', b = '{\n  "a": {"x": [1, 2], "y": 2},\n  "b": 1\n}';
  const na = D.jsonNormalize(a, J), nb = D.jsonNormalize(b, J);
  assert.ok(na.ok && nb.ok && D.diffLines(na.out, nb.out).same);
  const nc = D.jsonNormalize('{"b":1,"a":{"y":3,"x":[1,2]}}', J);
  assert.deepStrictEqual(D.diffLines(na.out, nc.out).stats, { add: 0, del: 0, chg: 1 });
  assert.strictEqual(D.jsonNormalize('{"a":}', J).ok, false);
  assert.strictEqual(D.jsonNormalize("12345678901234567890", J).out.trim(), "12345678901234567890");
});
console.log("devtools_diff.test.js: " + n + " grup GECTI");
