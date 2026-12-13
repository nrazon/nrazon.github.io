/* Renk çevirici sayfası: HEX/RGB/HSL/HSV/CMYK + WCAG kontrast. Ağ isteği yok. */
const I = JSON.parse(document.getElementById("i18n").textContent);
const K = self.ColorEngine;
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
let c = { r: 255, g: 128, b: 0, a: 1 }, bg = { r: 255, g: 255, b: 255, a: 1 };

function named(s) {   // renk adı gibi CSS'in tanıdığı ama bizim ayrıştırıcının bilmediği yazımlar
  const el = document.createElement("span"); el.style.color = ""; el.style.color = s;
  if (!el.style.color) return null;
  document.body.appendChild(el); const v = getComputedStyle(el).color; el.remove();
  const r = K.parse(v); return r.ok ? r.c : null;
}
const read = (s) => { const r = K.parse(s); return r.ok ? r.c : (/^[a-z]+$/i.test(s.trim()) ? named(s.trim()) : null); };
const hex6 = (x) => K.toHex(x, false);

function paint(skip) {
  const set = (id, v) => { if (id !== skip) $(id).value = v; };
  set("hex", K.toHex(c)); set("rgb", K.toRgb(c)); set("hsl", K.toHsl(c));
  $("hsv").value = K.toHsv(c); $("cmyk").value = K.toCmyk(c);
  $("picker").value = hex6(c); $("alpha").value = Math.round(c.a * 100); $("alphaV").textContent = Math.round(c.a * 100) + "%";
  $("swatch").style.setProperty("--c", `rgba(${c.r},${c.g},${c.b},${c.a})`);
  for (const id of ["hex", "rgb", "hsl"]) $(id).classList.remove("bad");
  $("msg").textContent = "";
  contrast();
}
function contrast() {
  const w = K.wcag(K.contrast(c, bg));
  $("ratio").textContent = w.ratio.toFixed(2) + ":1";
  const mark = (id, ok) => { const e = $(id); e.textContent = ok ? I.pass : I.fail; e.className = "pill " + (ok ? "valid" : "expired"); };
  mark("aaN", w.aaNormal); mark("aaL", w.aaLarge); mark("aaaN", w.aaaNormal); mark("aaaL", w.aaaLarge); mark("uiC", w.ui);
  const col = `rgba(${c.r},${c.g},${c.b},${c.a})`, back = `rgb(${bg.r},${bg.g},${bg.b})`;
  $("sample").style.color = col; $("sample").style.background = back;
  $("bgHex").value = hex6(bg); $("bgPick").value = hex6(bg);
  const wh = K.wcag(K.contrast(c, { r: 255, g: 255, b: 255, a: 1 })).ratio, bk = K.wcag(K.contrast(c, { r: 0, g: 0, b: 0, a: 1 })).ratio;
  $("quick").textContent = `${I.on_white}: ${wh.toFixed(2)}:1 · ${I.on_black}: ${bk.toFixed(2)}:1`;
}
for (const id of ["hex", "rgb", "hsl"]) $(id).addEventListener("input", () => {
  const v = read($(id).value);
  if (!v) { $(id).classList.add("bad"); $("msg").textContent = I.invalid; return; }
  c = v; paint(id);
});
$("picker").addEventListener("input", () => { const v = K.parse($("picker").value).c; c = { r: v.r, g: v.g, b: v.b, a: c.a }; paint(); });
$("alpha").addEventListener("input", () => { c = Object.assign({}, c, { a: $("alpha").value / 100 }); paint(); });
$("bgHex").addEventListener("input", () => { const v = read($("bgHex").value); if (v) { bg = Object.assign({}, v, { a: 1 }); contrast(); $("bgHex").value = $("bgHex").value; } });
$("bgPick").addEventListener("input", () => { bg = K.parse($("bgPick").value).c; contrast(); });
$("swap").addEventListener("click", () => { const t = c; c = Object.assign({}, bg, { a: 1 }); bg = Object.assign({}, t, { a: 1 }); paint(); });
document.addEventListener("click", async (e) => {
  const b = e.target.closest("[data-copy]"); if (!b) return;
  try { await navigator.clipboard.writeText($(b.dataset.copy).value); const t = b.textContent; b.textContent = I.copied; setTimeout(() => (b.textContent = t), 1100); } catch (x) {}
});
paint();
