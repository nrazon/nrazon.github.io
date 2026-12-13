/* Base64 aracı sayfası: kodla / çöz, UTF-8 güvenli, dosya desteği. Ağ isteği yok. */
import { createEditor } from "/devtools/assets/vendor/cm.js?v=2";

const I = JSON.parse(document.getElementById("i18n").textContent);
const B = self.Base64Engine;
const $ = (id) => document.getElementById(id);
const LONG = /[^\n]{200000}/, PREVIEW = 3000;
const fmt = (n) => n.toLocaleString(document.documentElement.lang || "en");
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

let held = null, heldBytes = null, heldName = "", outText = "", outBytes = null, quiet = false, lastOp = "encode", lastErr = null;
const status = $("status");
const setStatus = (kind, html) => { status.className = "status " + kind; status.innerHTML = html; };

const inEd = createEditor({ parent: $("in"), plain: true, wrap: true, placeholder: I.placeholder,
  onChange() { if (quiet) return; if (held || heldBytes) { held = null; heldBytes = null; $("inBanner").hidden = true; } if (lastErr) { inEd.clearMarks(); lastErr = null; } } });
const outEd = createEditor({ parent: $("out"), plain: true, wrap: true, readOnly: true, placeholder: I.out_placeholder });

function banner(id, text) { const b = $(id); b.hidden = !text; b.textContent = text || ""; }
function setIn(text) {
  quiet = true; heldBytes = null; held = null; banner("inBanner", "");
  if (LONG.test(text)) { held = text; inEd.set(text.slice(0, PREVIEW) + "\n…"); banner("inBanner", tpl(I.big_in, { n: fmt(text.length) })); }
  else inEd.set(text);
  inEd.clearMarks(); lastErr = null; quiet = false;
}
function hexPreview(bytes) {
  const lines = [], n = Math.min(bytes.length, 512);
  for (let i = 0; i < n; i += 16) {
    const row = Array.from(bytes.subarray(i, Math.min(i + 16, n)));
    lines.push(i.toString(16).padStart(8, "0") + "  " + row.map((b) => b.toString(16).padStart(2, "0")).join(" ").padEnd(47) + "  " + row.map((b) => (b >= 32 && b < 127 ? String.fromCharCode(b) : ".")).join(""));
  }
  return lines.join("\n") + (bytes.length > n ? "\n…" : "");
}
function setOut(text, bytes) {
  outText = text; outBytes = bytes || null; banner("outBanner", "");
  if (bytes) { outEd.set(hexPreview(bytes)); banner("outBanner", tpl(I.binary_banner, { n: fmt(bytes.length) })); }
  else if (LONG.test(text)) { outEd.set(text.slice(0, 100000) + "\n…"); banner("outBanner", tpl(I.big_out, { n: fmt(text.length) })); }
  else outEd.set(text);
}

function run(op) {
  lastOp = op; lastErr = null; inEd.clearMarks();
  const t0 = performance.now();
  if (op === "encode") {
    const bytes = heldBytes || B.toBytes(held != null ? held : inEd.get());
    if (!bytes.length) { setStatus("", esc(I.empty)); inEd.focus(); return; }
    const s = B.encode(bytes, { urlsafe: $("urlsafe").checked, nopad: $("nopad").checked });
    setOut(s, null);
    setStatus("ok", `<b>${esc(I.encoded)}</b> <span style="color:var(--dim)">· ${esc(tpl(I.enc_stats, { i: fmt(bytes.length), o: fmt(s.length), ms: fmt(Math.round(performance.now() - t0)) }))}</span>`);
    return;
  }
  let text = held != null ? held : inEd.get();
  if (heldBytes) { text = B.utf8(heldBytes); if (text == null) { setStatus("err", esc(I.not_text)); return; } }
  if (!text.trim()) { setStatus("", esc(I.empty)); inEd.focus(); return; }
  const r = B.decode(text);
  if (!r.ok) {
    lastErr = r; const lc = B.lineCol(text, r.pos);
    const a = Object.assign({}, r.args); if (a.ch != null) a.ch = "“" + a.ch + "”";
    const msg = tpl(I.err[r.code], a);
    setStatus("err", `<b>${esc(tpl(I.at, { line: lc.line, col: lc.col }))}</b> ${esc(msg)}${held || heldBytes ? "" : ` <span style="color:var(--dim)">· ${esc(I.jump)}</span>`}`);
    if (!held && !heldBytes) inEd.mark(r.pos, r.pos + 1, msg);
    return;
  }
  const txt = B.utf8(r.bytes), ms = fmt(Math.round(performance.now() - t0));
  const uri = r.dataUri ? ` · ${I.data_uri}` : "";
  if (txt !== null && !txt.includes("\u0000")) { setOut(txt, null); setStatus("ok", `<b>${esc(I.decoded)}</b> <span style="color:var(--dim)">· ${esc(tpl(I.dec_text, { n: fmt(r.bytes.length), ms }) + uri)}</span>`); }
  else { setOut("", r.bytes); setStatus("ok", `<b>${esc(I.decoded)}</b> <span style="color:var(--dim)">· ${esc(tpl(I.dec_bin, { n: fmt(r.bytes.length), ms }) + uri)}</span>`); }
}

document.querySelectorAll("[data-op]").forEach((b) => b.addEventListener("click", () => run(b.dataset.op)));
status.addEventListener("click", () => { if (lastErr && !held && !heldBytes) inEd.goto(lastErr.pos); });
window.addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(lastOp); } });

async function copy(text, btn) {
  try { await navigator.clipboard.writeText(text); const t = btn.textContent; btn.textContent = I.copied; setTimeout(() => (btn.textContent = t), 1400); }
  catch (e) { setStatus("err", esc(I.copy_fail)); }
}
$("copyIn").addEventListener("click", (e) => copy(held != null ? held : inEd.get(), e.currentTarget));
$("copyOut").addEventListener("click", (e) => copy(outBytes ? hexPreview(outBytes) : outText, e.currentTarget));
$("clear").addEventListener("click", () => { setIn(""); setOut("", null); setStatus("", esc(I.ready)); inEd.focus(); });
$("swap").addEventListener("click", () => { if (outBytes) return; if (outText) { setIn(outText); setStatus("", esc(I.ready)); } });
$("sample").addEventListener("click", () => { setIn(I.sample); setStatus("", esc(I.ready)); });
$("dl").addEventListener("click", () => {
  if (!outBytes && !outText) return;
  const a = document.createElement("a");
  a.href = URL.createObjectURL(outBytes ? new Blob([outBytes], { type: "application/octet-stream" }) : new Blob([outText], { type: "text/plain" }));
  a.download = outBytes ? "output.bin" : "output.txt"; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 4000);
});
async function loadFile(f) {
  if (!f) return;
  const bytes = new Uint8Array(await f.arrayBuffer());
  const txt = bytes.length < 1000000 ? B.utf8(bytes) : null;
  if (txt !== null && !txt.includes("\u0000")) setIn(txt);
  else { setIn(""); heldBytes = bytes; heldName = f.name; banner("inBanner", tpl(I.file_banner, { name: f.name, n: fmt(bytes.length) })); }
  setStatus("", esc(I.ready));
}
$("file").addEventListener("change", (e) => { loadFile(e.target.files[0]); e.target.value = ""; });
$("in").addEventListener("dragover", (e) => e.preventDefault());
$("in").addEventListener("drop", (e) => { if (e.dataTransfer.files.length) { e.preventDefault(); loadFile(e.dataTransfer.files[0]); } });
try { $("urlsafe").checked = localStorage.getItem("dt_b64_url") === "1"; $("nopad").checked = localStorage.getItem("dt_b64_nopad") === "1"; } catch (e) {}
$("urlsafe").addEventListener("change", () => { try { localStorage.setItem("dt_b64_url", $("urlsafe").checked ? "1" : "0"); } catch (e) {} });
$("nopad").addEventListener("change", () => { try { localStorage.setItem("dt_b64_nopad", $("nopad").checked ? "1" : "0"); } catch (e) {} });
window.__dt = { setIn, run };
setStatus("", esc(I.ready));
