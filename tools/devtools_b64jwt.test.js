// base64-engine.js ve jwt-engine.js testleri: node tools/devtools_b64jwt.test.js
const assert = require("assert");
const B = require("../devtools/assets/base64-engine.js");
const J = require("../devtools/assets/json-engine.js");
const W = require("../devtools/assets/jwt-engine.js");
let n = 0; const t = (name, f) => { f(); n++; };
t("encode: Buffer ile esdeger (rastgele, tum uzunluklar)", () => {
  for (let len = 0; len < 40; len++) for (let r = 0; r < 20; r++) {
    const b = Buffer.from(Array.from({ length: len }, () => Math.floor(Math.random() * 256)));
    assert.strictEqual(B.encode(b), b.toString("base64"));
    assert.strictEqual(B.encode(b, { urlsafe: true, nopad: true }), b.toString("base64url"));
    const d = B.decode(b.toString("base64")); assert.ok(d.ok); assert.deepStrictEqual(Buffer.from(d.bytes), b);
    const e = B.decode(b.toString("base64url")); assert.ok(e.ok); assert.deepStrictEqual(Buffer.from(e.bytes), b);
  }
});
t("UTF-8: Turkce ve emoji gidis-donus", () => {
  for (const s of ["", "a", "Merhaba Dünya", "ığüşöçİĞÜŞÖÇ", "😀 emoji 👨‍👩‍👧", "日本語"]) {
    const enc = B.encode(B.toBytes(s)); assert.strictEqual(enc, Buffer.from(s).toString("base64"));
    assert.strictEqual(B.utf8(B.decode(enc).bytes), s);
  }
});
t("decode hoşgörü: boşluk, satır sonu, eksik dolgu, data URI", () => {
  assert.strictEqual(B.utf8(B.decode("TWVy\r\naGFi\n YQ==").bytes), "Merhaba");
  assert.strictEqual(B.utf8(B.decode("TWVyaGFiYQ").bytes), "Merhaba");
  const d = B.decode("data:text/plain;base64,SGk="); assert.ok(d.ok && d.dataUri); assert.strictEqual(B.utf8(d.bytes), "Hi");
});
t("decode hata konumu", () => {
  let r = B.decode("SGk$"); assert.ok(!r.ok); assert.strictEqual(r.code, "char"); assert.strictEqual(r.pos, 3);
  r = B.decode("SGVsbG8"); assert.ok(r.ok);
  r = B.decode("A"); assert.strictEqual(r.code, "length");
  r = B.decode("SGk=x"); assert.strictEqual(r.code, "padding");
  r = B.decode("SGk==="); assert.strictEqual(r.code, "padding");
  assert.deepStrictEqual(B.lineCol("ab\ncd", 4), { line: 2, col: 2 });
});
t("utf8: ikili veri null", () => assert.strictEqual(B.utf8(new Uint8Array([0xff, 0xfe, 0x00])), null));
const tok = (h, p, s = "c2ln") => [h, p].map((o) => Buffer.from(typeof o === "string" ? o : JSON.stringify(o)).toString("base64url")).join(".") + "." + s;
t("JWT cozer", () => {
  const r = W.decode(tok({ alg: "HS256", typ: "JWT" }, '{"sub":"1234567890","name":"Ayşe","iat":1516239022,"big":12345678901234567890}'), B, J);
  assert.ok(r.ok); assert.strictEqual(r.header.obj.alg, "HS256"); assert.strictEqual(r.payload.obj.name, "Ayşe");
  assert.ok(r.payload.pretty.includes("12345678901234567890")); assert.strictEqual(r.signature.bytes, 3);
  assert.ok(W.decode("Bearer  " + tok({ alg: "none" }, { a: 1 }, ""), B, J).ok);
  assert.ok(W.decode("  " + tok({ alg: "none" }, { a: 1 }) + "\n", B, J).ok);
});
t("JWT hatalari", () => {
  assert.strictEqual(W.decode("", B, J).code, "empty");
  assert.strictEqual(W.decode("a.b", B, J).code, "parts");
  assert.strictEqual(W.decode("a.b.c.d", B, J).code, "parts");
  assert.strictEqual(W.decode("!!!." + tok({ a: 1 }, { a: 1 }).split(".")[1] + ".x", B, J).code, "b64");
  const bad = Buffer.from([0xff, 0xfe]).toString("base64url");
  assert.strictEqual(W.decode(bad + ".e30.x", B, J).code, "utf8");
  let r = W.decode(tok("{bad", { a: 1 }), B, J); assert.strictEqual(r.code, "json"); assert.strictEqual(r.args.part, "header");
  r = W.decode(tok({ a: 1 }, "[1]"), B, J); assert.strictEqual(r.code, "notobject"); assert.strictEqual(r.args.part, "payload");
});
// performans (bilgi)
const big = Buffer.alloc(10e6, 7); let t0 = Date.now(); const e = B.encode(big); const e1 = Date.now() - t0; t0 = Date.now(); B.decode(e); console.log(`10 MB: encode ${e1}ms, decode ${Date.now() - t0}ms`);
console.log("devtools_b64jwt.test.js: " + n + " grup GECTI");
