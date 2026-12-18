// node tools/tombala_arac.test.js  (tombala-arac.js mantik testi)
const assert = require("assert");
const T = require("../tombala-arac.js");
let strips = 0;
for (let it = 0; it < 3000; it++) {
  const s = T.tombalaStrip();
  assert.strictEqual(s.length, 6);
  const seen = new Set();
  s.forEach(card => {
    assert.strictEqual(card.length, 3);
    let total = 0;
    card.forEach(row => {
      assert.strictEqual(row.length, 9);
      assert.strictEqual(row.filter(v => v).length, 5, "satirda 5 sayi");
      total += row.filter(v => v).length;
    });
    assert.strictEqual(total, 15);
    for (let j = 0; j < 9; j++) {
      const col = [0, 1, 2].map(r => card[r][j]).filter(v => v);
      assert.ok(col.length >= 1 && col.length <= 3, "sutunda 1-3 sayi");
      const lo = j === 0 ? 1 : j * 10, hi = j === 8 ? 90 : j * 10 + 9;
      col.forEach(v => assert.ok(v >= lo && v <= hi, "sutun araligi " + v));
      for (let k = 1; k < col.length; k++) assert.ok(col[k] > col[k - 1], "artan sira");
      col.forEach(v => { assert.ok(!seen.has(v), "tekrar " + v); seen.add(v); });
    }
  });
  assert.strictEqual(seen.size, 90);
  for (let n = 1; n <= 90; n++) assert.ok(seen.has(n));
  strips++;
}
for (let it = 0; it < 2000; it++) {
  const c = T.bingoCard(), seen = new Set();
  assert.strictEqual(c[2][2], 0);
  for (let r = 0; r < 5; r++) for (let j = 0; j < 5; j++) {
    const v = c[r][j]; if (r === 2 && j === 2) continue;
    assert.ok(v >= j * 15 + 1 && v <= j * 15 + 15); assert.ok(!seen.has(v)); seen.add(v);
  }
  assert.strictEqual(seen.size, 24);
}
const k = new T.Caller(90), got = [];
let v; while ((v = k.next()) != null) got.push(v);
assert.strictEqual(new Set(got).size, 90); assert.strictEqual(k.left(), 0); assert.strictEqual(k.next(), null);
k.undo(); assert.strictEqual(k.left(), 1); assert.strictEqual(k.last(), got[88]);
k.reset(); assert.strictEqual(k.pos, 0);
// dagilim: ilk sayi tek bir degere takilmamali
const firsts = new Set(); for (let i = 0; i < 400; i++) firsts.add(new T.Caller(90).next()); assert.ok(firsts.size > 50);
console.log("tombala_arac: OK (" + strips + " takim)");
