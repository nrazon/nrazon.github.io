/* URL kodla/çöz sayfası: encodeURIComponent/encodeURI, hata konumlu çözme, URL parçaları + sorgu tablosu. Ağ isteği yok. */
import { createEditor } from "/devtools/assets/vendor/cm.js?v=2";

const I = JSON.parse(document.getElementById("i18n").textContent);
const U = self.UrlEngine;
const $ = (id) => document.getElementById(id);
const fmt = (n) => n.toLocaleString(document.documentElement.lang || "en");
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const LONG = /[^\n]{200000}/;
const MAXROWS = 500;
let outText = "", lastOp = "encode", lastErr = null, timer = 0;
const status = $("status");
const setStatus = (kind, html) => { status.className = "status " + kind; status.innerHTML = html; };

const inEd = createEditor({ parent: $("in"), plain: true, wrap: true, placeholder: I.placeholder,
  onChange() { if (lastErr) { inEd.clearMarks(); lastErr = null; } clearTimeout(timer); timer = setTimeout(analyze, 200); } });
const outEd = createEditor({ parent: $("out"), plain: true, wrap: true, readOnly: true, placeholder: I.out_placeholder });

function setOut(text) {
  outText = text;
  if (LONG.test(text)) { outEd.set(text.slice(0, 100000) + "\n…"); $("outBanner").hidden = false; $("outBanner").textContent = tpl(I.big_out, { n: fmt(text.length) }); }
  else { $("outBanner").hidden = true; outEd.set(text); }
}
const opts = () => ({ mode: $("mode").value, plus: $("plus").checked });

function run(op) {
  lastOp = op; lastErr = null; inEd.clearMarks();
  const text = inEd.get();
  if (!text) { setStatus("", esc(I.empty)); inEd.focus(); return; }
  const t0 = performance.now();
  const r = op === "encode" ? U.encode(text, opts()) : U.decode(text, opts());
  if (!r.ok) {
    lastErr = r; const lc = U.lineCol(text, r.pos), msg = I.err[r.code];
    setStatus("err", `<b>${esc(tpl(I.at, { line: lc.line, col: lc.col }))}</b> ${esc(msg)} <span style="color:var(--dim)">· ${esc(I.jump)}</span>`);
    inEd.mark(r.pos, r.pos + (r.code === "percent" ? 3 : 1), msg);
    return;
  }
  setOut(r.out);
  setStatus("ok", `<b>${esc(op === "encode" ? I.encoded : I.decoded)}</b> <span style="color:var(--dim)">· ${esc(tpl(I.stats, { i: fmt(text.length), o: fmt(r.out.length), ms: fmt(Math.round(performance.now() - t0)) }))}</span>`);
}

// Girdiyi URL ya da sorgu dizesi olarak okuyup parçalar ve parametre tablosu çıkarır
function analyze() {
  const t = inEd.get().trim();
  const box = $("analysis");
  if (!t || t.length > 200000 || /\n/.test(t)) { box.hidden = true; return; }
  const rows = [];
  let qs = "";
  const dec = (s) => { const d = U.decode(s); return d.ok ? d.out : s; };
  try {
    const u = new URL(t);
    if (!/^[a-z][a-z0-9+.-]*:$/i.test(u.protocol)) throw 0;
    rows.push([I.p_scheme, u.protocol.slice(0, -1)]);
    if (u.hostname) rows.push([I.p_host, u.hostname]);
    if (u.port) rows.push([I.p_port, u.port]);
    if (u.pathname && u.pathname !== "/") rows.push([I.p_path, dec(u.pathname)]);
    if (u.hash) rows.push([I.p_hash, dec(u.hash.slice(1))]);
    qs = u.search;
  } catch (e) {
    const q = t.indexOf("?");
    qs = q >= 0 ? t.slice(q) : (t.includes("=") ? t : "");
    const h = qs.indexOf("#"); if (h >= 0) qs = qs.slice(0, h);
  }
  const pairs = qs ? U.parseQuery(qs) : [];
  if (!rows.length && !pairs.length) { box.hidden = true; return; }
  let html = "";
  if (rows.length) html += `<h2>${esc(I.parts)}</h2>` + rows.map(([k, v]) => `<div class="crow"><div class="ck">${esc(k)}</div><div class="cv"><code>${esc(v)}</code></div></div>`).join("");
  if (pairs.length) {
    html += `<h2>${esc(I.query)} <span class="pill">${fmt(pairs.length)}</span></h2><div class="ptable"><div class="prow ph"><div>#</div><div>${esc(I.k)}</div><div>${esc(I.v)}</div></div>` +
      pairs.slice(0, MAXROWS).map((p, i) => `<div class="prow"><div class="dim">${i + 1}</div><div><code>${esc(p[0])}</code></div><div><code>${esc(p[1])}</code></div></div>`).join("") + "</div>";
    if (pairs.length > MAXROWS) html += `<p class="dim">${esc(tpl(I.more, { n: fmt(pairs.length - MAXROWS) }))}</p>`;
  }
  box.innerHTML = html; box.hidden = false;
}

document.querySelectorAll("[data-op]").forEach((b) => b.addEventListener("click", () => run(b.dataset.op)));
status.addEventListener("click", () => { if (lastErr) inEd.goto(lastErr.pos); });
window.addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(lastOp); } });
async function copy(text, btn) {
  try { await navigator.clipboard.writeText(text); const t = btn.textContent; btn.textContent = I.copied; setTimeout(() => (btn.textContent = t), 1400); }
  catch (e) { setStatus("err", esc(I.copy_fail)); }
}
$("copyIn").addEventListener("click", (e) => copy(inEd.get(), e.currentTarget));
$("copyOut").addEventListener("click", (e) => copy(outText, e.currentTarget));
$("clear").addEventListener("click", () => { inEd.set(""); setOut(""); setStatus("", esc(I.ready)); inEd.focus(); });
$("swap").addEventListener("click", () => { if (outText) { inEd.set(outText); setStatus("", esc(I.ready)); } });
$("sample").addEventListener("click", () => { inEd.set(I.sample); setStatus("", esc(I.ready)); });
$("dl").addEventListener("click", () => {
  if (!outText) return;
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([outText], { type: "text/plain" }));
  a.download = "output.txt"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
});
try { $("mode").value = localStorage.getItem("dt_url_mode") || "component"; $("plus").checked = localStorage.getItem("dt_url_plus") === "1"; } catch (e) {}
$("mode").addEventListener("change", () => { try { localStorage.setItem("dt_url_mode", $("mode").value); } catch (e) {} });
$("plus").addEventListener("change", () => { try { localStorage.setItem("dt_url_plus", $("plus").checked ? "1" : "0"); } catch (e) {} });
window.__dt = { set: (t) => inEd.set(t), run };
setStatus("", esc(I.ready));
