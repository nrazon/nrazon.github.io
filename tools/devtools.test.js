// devtools/assets/json-engine.js testleri: node tools/devtools.test.js
const assert = require("assert");
const E = require("../devtools/assets/json-engine.js");
let n = 0;
const t = (name, f) => { f(); n++; };
const run = (op, s, o) => E.run(op, s, o);

t("prettify korur: buyuk sayi, kacis, ters sira", () => {
  const r = run("prettify", '{"b":12345678901234567890,"a":"x\\u00e9\\n","c":[1,2.50e+3,-0.0,true,false,null]}');
  assert.ok(r.ok);
  assert.strictEqual(r.out, '{\n  "b": 12345678901234567890,\n  "a": "x\\u00e9\\n",\n  "c": [\n    1,\n    2.50e+3,\n    -0.0,\n    true,\n    false,\n    null\n  ]\n}');
});
t("compress", () => {
  assert.strictEqual(run("compress", ' { "a" : [ 1 , { } , [ ] ] , "b" : "x y" } ').out, '{"a":[1,{},[]],"b":"x y"}');
});
t("girinti: tab ve 4", () => {
  assert.strictEqual(run("prettify", '{"a":[1]}', { indent: "\t" }).out, '{\n\t"a": [\n\t\t1\n\t]\n}');
  assert.strictEqual(run("prettify", '[]', { indent: "    " }).out, "[]");
});
t("sort: tum seviyeler, dizi sirasi korunur, kacisli anahtar", () => {
  const r = run("sort", '{"b":1,"a":{"z":1,"y":[{"d":1,"c":2},3]},"\\u0041a":0}', { indent: "  " });
  assert.strictEqual(JSON.stringify(JSON.parse(r.out)), '{"Aa":0,"a":{"y":[{"c":2,"d":1},3],"z":1},"b":1}');
  assert.ok(r.out.indexOf('"\\u0041a"') >= 0, "ham anahtar korunmali");
  assert.ok(r.out.indexOf('"a"') < r.out.indexOf('"b"'));
});
t("sort: buyuk/kucuk harf yok say + ters", () => {
  assert.strictEqual(run("sort", '{"b":1,"A":2,"a":3}', { indent: "", ignoreCase: true }).out.replace(/\s/g, ""), '{"A":2,"a":3,"b":1}');
  assert.strictEqual(run("sort", '{"a":1,"b":2}', { indent: "", desc: true }).out.replace(/\s/g, ""), '{"b":2,"a":1}');
});
const err = (s, code, line, col) => {
  const r = run("validate", s);
  assert.ok(!r.ok, "hata beklenirdi: " + s);
  assert.strictEqual(r.error.code, code, s + " -> " + r.error.code);
  assert.strictEqual(r.error.line, line, s + " satir");
  assert.strictEqual(r.error.col, col, s + " sutun");
};
t("hata konumlari", () => {
  err('{"a":1,}', "trailing_comma", 1, 8);
  err('[1,2,]', "trailing_comma", 1, 6);
  err('{"a":1 "b":2}', "sep", 1, 8);
  err('{"a" 1}', "colon", 1, 6);
  err("{'a':1}", "single_quote", 1, 2);
  err('{\n  "a": 1,\n  "b": ,\n}', "char", 3, 8);
  err('{"a":1', "eof", 1, 7);
  err('', "eof", 1, 1);
  err('[1,2] x', "extra", 1, 7);
  err('{"a":01}', "number", 1, 6);
  err('[1.]', "number", 1, 2);
  err('[-]', "number", 1, 2);
  err('["a\nb"]', "ctrl", 1, 4);
  err('["a\\qb"]', "escape", 1, 4);
  err('["\\u12G4"]', "escape", 1, 3);
  err('["abc', "eof", 1, 6);
  err("// x\n{}", "comment", 1, 1);
  err("{a:1}", "key", 1, 2);
  err("['a']", "single_quote", 1, 2);
  err("[NaN]", "char", 1, 2);
  err("[undefined]", "char", 1, 2);
  err('{"a":tru}', "char", 1, 6);
  err('a\r\nb', "char", 1, 1);
  err('[\r\n1,\r\n]', "trailing_comma", 3, 1);
});
t("gecerli: ust duzey ilkel degerler, bos, unicode", () => {
  for (const s of ["0", "-1.5e-3", '"x"', "true", "null", "[]", "{}", ' \n\t[ ] ', '{"ö":"😀"}']) assert.ok(run("validate", s).ok, s);
});
t("cok derin yapi cokmez", () => {
  const r = run("validate", "[".repeat(200000) + "]".repeat(200000));
  assert.ok(r.ok || r.error.code === "depth");
});
t("JSON.parse ile esdegerlik (rastgele)", () => {
  const rnd = (d) => { const k = Math.random(); if (d > 4 || k < .3) return [1, "s\"\\é", null, true, 1.5e10, -0][Math.floor(Math.random() * 6)];
    if (k < .65) return Array.from({ length: Math.floor(Math.random() * 4) }, () => rnd(d + 1));
    const o = {}; for (let i = 0; i < Math.floor(Math.random() * 4); i++) o["k" + Math.floor(Math.random() * 9)] = rnd(d + 1); return o; };
  for (let i = 0; i < 300; i++) {
    const s = JSON.stringify(rnd(0), null, Math.random() < .5 ? 2 : 0);
    const r = run("compress", s);
    assert.ok(r.ok, s);
    assert.strictEqual(JSON.stringify(JSON.parse(r.out)), JSON.stringify(JSON.parse(s)));
    assert.deepStrictEqual(JSON.parse(run("prettify", s).out), JSON.parse(s));
  }
});

// Performans ölçümü (test değil, bilgi)
function big(mb) {
  const items = []; let size = 0, i = 0;
  while (size < mb * 1e6) { const o = JSON.stringify({ id: i, name: "Kullanıcı " + i, tags: ["a", "b", "c"], nested: { z: i, a: [1, 2, { q: null }], flag: i % 2 === 0 }, score: i * 1.37 }); items.push(o); size += o.length + 1; i++; }
  return "[" + items.join(",") + "]";
}
for (const mb of [1, 5, 10]) {
  const s = big(mb);
  const line = [`${mb} MB (${(s.length / 1e6).toFixed(1)}M kar.)`];
  for (const op of ["validate", "prettify", "compress", "sort"]) { const t0 = Date.now(); const r = run(op, s); assert.ok(r.ok); line.push(op + " " + (Date.now() - t0) + "ms"); }
  console.log(line.join(" | "));
}
console.log("devtools.test.js: " + n + " grup GECTI");
