/* QR sayfasi: metin/link -> QR, SVG ve PNG indirme, hata duzeltme, boyut, renk, bosluk. Her sey tarayicida; ag istegi yok. */
import { make } from "/devtools/assets/vendor/qr.js?v=1";

const I = JSON.parse(document.getElementById("i18n").textContent);
const Q = self.QrEngine;
const $ = (id) => document.getElementById(id);
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const KEY = "dt_qr_prefs";
let cur = null;

function prefs() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
function savePrefs() { try { localStorage.setItem(KEY, JSON.stringify({ ecc: $("ecc").value, size: $("size").value, margin: $("margin").value, fg: $("fg").value, bg: $("bg").value, transparent: $("transparent").checked })); } catch (e) {} }
const p0 = prefs();
if (p0.ecc) $("ecc").value = p0.ecc; if (p0.size) $("size").value = p0.size; if (p0.margin != null) $("margin").value = p0.margin;
if (p0.fg) $("fg").value = p0.fg; if (p0.bg) $("bg").value = p0.bg; $("transparent").checked = !!p0.transparent;

function opts() {
  const size = Math.min(2048, Math.max(64, parseInt($("size").value, 10) || 512));
  const margin = Math.min(10, Math.max(0, parseInt($("margin").value, 10) || 0));
  return { size, margin, fg: $("fg").value, bg: $("bg").value, transparent: $("transparent").checked };
}

function render() {
  const text = $("text").value, st = $("status"), out = $("out");
  const o = opts();
  $("eccHint").textContent = I["ecc_h_" + $("ecc").value];
  $("fgHex").textContent = o.fg; $("bgHex").textContent = o.bg; $("bg").disabled = o.transparent;
  if (!text) { cur = null; out.hidden = true; st.className = "status"; st.textContent = I.ready; return; }
  let m;
  try { m = make(text, $("ecc").value); }
  catch (e) { cur = null; out.hidden = true; st.className = "status err"; st.textContent = I.too_long; return; }
  cur = { m, o };
  out.hidden = false;
  $("preview").innerHTML = Q.svg(m.rows, Object.assign({}, o, { size: 0 }));
  $("preview").style.background = o.transparent ? "repeating-conic-gradient(#8884 0 25%, transparent 0 50%) 0 0/16px 16px" : o.bg;
  const bytes = new TextEncoder().encode(text).length;
  st.className = "status ok";
  st.textContent = tpl(I.info, { v: m.version, n: m.n, b: bytes, px: (m.n + o.margin * 2) * Math.max(1, Math.floor(o.size / (m.n + o.margin * 2))) });
  const w = Q.scanWarn(o.fg, o.transparent ? "#ffffff" : o.bg);
  $("warn").textContent = w ? I["warn_" + w] : "";
  savePrefs();
}

function download(name, blob) {
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name;
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
$("dlSvg").addEventListener("click", () => { if (!cur) return; download("qr.svg", new Blob([Q.svg(cur.m.rows, cur.o)], { type: "image/svg+xml" })); });
$("dlPng").addEventListener("click", () => {
  if (!cur) return;
  const { m, o } = cur, total = m.n + o.margin * 2, scale = Math.max(1, Math.floor(o.size / total)), px = total * scale;
  const cv = document.createElement("canvas"); cv.width = cv.height = px;
  const g = cv.getContext("2d");
  if (!o.transparent) { g.fillStyle = o.bg; g.fillRect(0, 0, px, px); }
  g.fillStyle = o.fg;
  for (let y = 0; y < m.n; y++) for (let x = 0; x < m.n; x++) if (m.rows[y][x]) g.fillRect((x + o.margin) * scale, (y + o.margin) * scale, scale, scale);
  cv.toBlob((b) => download("qr.png", b), "image/png");
});
$("copySvg").addEventListener("click", async () => {
  if (!cur) return;
  try { await navigator.clipboard.writeText(Q.svg(cur.m.rows, cur.o)); const b = $("copySvg"), t = b.textContent; b.textContent = I.copied; setTimeout(() => (b.textContent = t), 1100); } catch (e) {}
});
for (const id of ["text", "ecc", "size", "margin", "fg", "bg", "transparent"]) $(id).addEventListener("input", render);
$("sample").addEventListener("click", () => { $("text").value = "https://nesimapps.com"; render(); });
$("clear").addEventListener("click", () => { $("text").value = ""; render(); $("text").focus(); });
render();
