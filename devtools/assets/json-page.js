/* JSON aracı sayfası: CodeMirror 6 editörleri + Web Worker. Ağ isteği yok (yalnız aynı kaynaktan betik). */
import { createEditor } from "/devtools/assets/vendor/cm.js?v=2";

const I = JSON.parse(document.getElementById("i18n").textContent);
const $ = (id) => document.getElementById(id);
const LONG_LINE = 200000;              // tek satırda 200k+ karakter: editörde çizilmez
// Düzenli ifade (/[^\n]{200000}/) kısa satırlı 24 MB'lık çıktıda ~1,7 sn donduruyordu; satır satır indexOf ile tek geçiş
function hasLongLine(t) {
  let pos = 0;
  for (;;) {
    const n = t.indexOf("\n", pos), end = n < 0 ? t.length : n;
    if (end - pos >= LONG_LINE) return true;
    if (n < 0) return false;
    pos = n + 1;
  }
}
const PREVIEW = 3000;
const fmt = (n) => n.toLocaleString(document.documentElement.lang || "en");
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));

let held = null;         // büyük tek satırlık girdi (editörde yalnız önizleme)
let outFull = "";        // çıktının tamamı (editörde kısaltılmış olabilir)
let quiet = false;       // programatik set sırasında onChange'i yoksay
let lastOp = "prettify", runId = 0, busyTimer = 0, lastErr = null;

const status = $("status");
function setStatus(kind, html) { status.className = "status " + kind; status.innerHTML = html; }
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

const inEd = createEditor({
  parent: $("in"), placeholder: I.placeholder,
  onChange() { if (quiet) return; if (held) { held = null; $("inBanner").hidden = true; } if (lastErr) { inEd.clearMarks(); lastErr = null; } },
});
const outEd = createEditor({ parent: $("out"), readOnly: true, placeholder: I.out_placeholder });

// Çok uzun tek satır YA DA çok büyük belge: editörde yalnız önizleme; tam metin bellekte kalır (CodeMirror'a 10 MB yüklemek ~1,6 sn dondurur)
const BIGDOC = 2000000, MAXLINES = 20000;
function lineCut(text, maxLines) {
  let pos = 0;
  for (let i = 0; i < maxLines; i++) { const n = text.indexOf("\n", pos); if (n < 0) return { cut: text, lines: i + 1, all: true }; pos = n + 1; }
  return { cut: text.slice(0, pos), lines: maxLines, all: false };
}
function setIn(text) {
  quiet = true;
  if (hasLongLine(text)) {
    held = text;
    inEd.set(text.slice(0, PREVIEW) + "\n…");
    $("inBanner").textContent = tpl(I.big_in, { n: fmt(text.length) });
    $("inBanner").hidden = false;
  } else if (text.length > BIGDOC) {
    const c = lineCut(text, MAXLINES);
    held = text; inEd.set(c.cut + "…");
    $("inBanner").textContent = tpl(I.big_doc_in, { n: fmt(text.length), lines: fmt(c.lines) });
    $("inBanner").hidden = false;
  } else {
    held = null; $("inBanner").hidden = true; inEd.set(text);
  }
  inEd.clearMarks(); lastErr = null;
  quiet = false;
}
function setOut(text) {
  outFull = text;
  if (hasLongLine(text)) {
    outEd.set(text.slice(0, 100000) + "\n…");
    $("outBanner").textContent = tpl(I.big_out, { n: fmt(text.length) });
    $("outBanner").hidden = false;
  } else if (text.length > BIGDOC) {
    const c = lineCut(text, MAXLINES);
    outEd.set(c.cut + "…");
    $("outBanner").textContent = tpl(I.big_doc_out, { n: fmt(text.length), lines: fmt(c.lines) });
    $("outBanner").hidden = false;
  } else { $("outBanner").hidden = true; outEd.set(text); }
}

let worker = null;
function getWorker() {
  if (!worker) {
    worker = new Worker("/devtools/assets/json-worker.js?v=1");
    worker.onmessage = (e) => done(e.data);
    worker.onerror = (e) => { clearTimeout(busyTimer); setStatus("err", esc(I.fail) + " " + esc(e.message || "")); setBusy(false); };
  }
  return worker;
}
function setBusy(b) { document.querySelectorAll("[data-op]").forEach((x) => (x.disabled = b)); }

function run(op) {
  lastOp = op;
  const text = held != null ? held : inEd.get();
  if (!text.trim()) { setStatus("", esc(I.empty)); inEd.focus(); return; }
  const id = ++runId;
  setBusy(true);
  clearTimeout(busyTimer);
  busyTimer = setTimeout(() => setStatus("busy", esc(I.running)), 120);
  const opts = { indent: $("indent").value === "tab" ? "\t" : " ".repeat(+$("indent").value), ignoreCase: $("ic").checked };
  getWorker().postMessage({ id, op, text, opts });
}

function errMessage(er) {
  const a = Object.assign({}, er.args);
  if (a.ch != null) a.ch = "“" + (a.ch === "\n" ? "\\n" : a.ch === "\r" ? "\\r" : a.ch) + "”";
  return tpl(I.err[er.code] || I.err.char, a);
}

function done(r) {
  if (r.id !== runId) return;
  clearTimeout(busyTimer); setBusy(false);
  if (r.fatal) { setStatus("err", esc(I.fail) + " " + esc(r.fatal)); return; }
  if (!r.ok) {
    const er = r.error; lastErr = er;
    const msg = errMessage(er);
    setStatus("err", `<b>${esc(tpl(I.at, { line: er.line, col: er.col }))}</b> ${esc(msg)}${held ? "" : ` <span style="color:var(--dim)">· ${esc(I.jump)}</span>`}`);
    if (!held) inEd.mark(er.pos, er.pos + 1, msg);
    return;
  }
  lastErr = null; inEd.clearMarks();
  if (lastOp !== "validate") setOut(r.out);
  const st = tpl(I.stats, { depth: r.stats.depth, nodes: fmt(r.stats.nodes), ms: fmt(r.ms) });
  setStatus("ok", `<b>${esc(lastOp === "validate" ? I.valid : I.done[lastOp])}</b> <span style="color:var(--dim)">· ${esc(st)}</span>`);
}

document.querySelectorAll("[data-op]").forEach((b) => b.addEventListener("click", () => run(b.dataset.op)));
status.addEventListener("click", () => { if (lastErr && !held) inEd.goto(lastErr.pos); });
window.addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(lastOp); } });

async function copy(text, btn) {
  try { await navigator.clipboard.writeText(text); const t = btn.textContent; btn.textContent = I.copied; setTimeout(() => (btn.textContent = t), 1400); }
  catch (e) { setStatus("err", esc(I.copy_fail)); }
}
$("copyIn").addEventListener("click", (e) => copy(held != null ? held : inEd.get(), e.currentTarget));
$("copyOut").addEventListener("click", (e) => copy(outFull, e.currentTarget));
$("clear").addEventListener("click", () => { setIn(""); setOut(""); setStatus("", esc(I.ready)); inEd.focus(); });
$("swap").addEventListener("click", () => { if (outFull) { setIn(outFull); setStatus("", esc(I.ready)); } });
$("sample").addEventListener("click", () => { setIn(I.sample); setStatus("", esc(I.ready)); });
$("dl").addEventListener("click", () => {
  if (!outFull) return;
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([outFull], { type: "application/json" }));
  a.download = "output.json"; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 4000);
});
async function loadFile(f) { if (f) { setStatus("busy", esc(I.running)); setIn(await f.text()); setStatus("", esc(I.ready)); } }
$("file").addEventListener("change", (e) => { loadFile(e.target.files[0]); e.target.value = ""; });
$("in").addEventListener("dragover", (e) => e.preventDefault());
$("in").addEventListener("drop", (e) => { if (e.dataTransfer.files.length) { e.preventDefault(); loadFile(e.dataTransfer.files[0]); } });

try { const s = localStorage.getItem("dt_json_indent"); if (s) $("indent").value = s; } catch (e) {}
$("indent").addEventListener("change", () => { try { localStorage.setItem("dt_json_indent", $("indent").value); } catch (e) {} });
window.__dt = { setIn, run };   // elle deneme/ölçüm için
setStatus("", esc(I.ready));
