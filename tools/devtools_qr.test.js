// QR testi: vendor/qr.js'in urettigi matris bagimsiz bir cozucuyle (jsqr, yalniz test icin) geri okunur.
// Calistir: node tools/devtools_qr.test.js   (jsqr: Araclar/devtools_vendor npm install)
const path = require("path"), assert = require("assert"), { pathToFileURL } = require("url");
const jsQR = require(path.join(__dirname, "../../Araclar/devtools_vendor/node_modules/jsqr"));
const E = require("../devtools/assets/qr-engine.js");
(async () => {
  const { make } = await import(pathToFileURL(path.join(__dirname, "../devtools/assets/vendor/qr.js")).href);
  const texts = ["https://nesimapps.com", "Merhaba Dünya! 😀 çğıöşü İ", "x".repeat(300), "WIFI:T:WPA;S:ev;P:sifre123;;", "https://nesimapps.com/devtools/tr/qr/?a=1&b=%C3%BC", "a"];
  let n = 0;
  for (const t of texts) for (const ecc of ["L", "M", "Q", "H"]) {
    const m = make(t, ecc), sc = 6, mg = 4, N = (m.n + mg * 2) * sc, d = new Uint8ClampedArray(N * N * 4).fill(255);
    for (let y = 0; y < m.n; y++) for (let x = 0; x < m.n; x++) if (m.rows[y][x]) for (let dy = 0; dy < sc; dy++) for (let dx = 0; dx < sc; dx++) { const i = (((y + mg) * sc + dy) * N + (x + mg) * sc + dx) * 4; d[i] = d[i + 1] = d[i + 2] = 0; }
    const r = jsQR(d, N, N);
    assert.ok(r && r.data === t, `okunamadi: ${ecc} ${JSON.stringify(t).slice(0, 30)}`); n++;
  }
  assert.throws(() => make("y".repeat(3000), "L"));        // v40-L sinirinin (2953 bayt) ustu
  assert.doesNotThrow(() => make("y".repeat(2900), "L"));
  const m = make("abc", "M"), s = E.svg(m.rows, { margin: 4, fg: "#000000", bg: "#ffffff", size: 256 });
  assert.ok(s.startsWith("<svg") && s.includes('viewBox="0 0 ' + (m.n + 8)) && s.includes('fill="#ffffff"'));
  assert.ok(!E.svg(m.rows, { margin: 4, fg: "#000", bg: "#fff", transparent: true }).includes("<rect"));
  assert.strictEqual(E.scanWarn("#000000", "#ffffff"), null);
  assert.strictEqual(E.scanWarn("#ffffff", "#000000"), "inverted");
  assert.strictEqual(E.scanWarn("#999999", "#ffffff"), "low");
  console.log("devtools_qr.test.js: " + n + " QR geri okundu + SVG/uyari testleri GECTI");
})();
