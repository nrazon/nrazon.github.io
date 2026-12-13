/* GUID/UUID üretici sayfası. v4 + v7, .NET biçimleri D/N/B/P, toplu üretim. Ağ isteği yok. */
import { createEditor } from "/devtools/assets/vendor/cm.js?v=2";

const I = JSON.parse(document.getElementById("i18n").textContent);
const G = self.GuidEngine;
const $ = (id) => document.getElementById(id);
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const status = $("status");
const setStatus = (kind, html) => { status.className = "status " + kind; status.innerHTML = html; };
const outEd = createEditor({ parent: $("out"), plain: true, readOnly: true });
const KEYS = ["ver", "fmt", "case", "sep", "count"];
let text = "";

function generate() {
  let count = parseInt($("count").value, 10);
  if (!(count >= 1)) count = 1; if (count > 1000) count = 1000; $("count").value = count;
  const t0 = performance.now();
  const list = G.generate({ count, version: $("ver").value, fmt: $("fmt").value, upper: $("case").value === "upper" });
  const sep = $("sep").value;
  text = sep === "comma" ? list.join(", ") : sep === "json" ? JSON.stringify(list, null, 2) : list.join("\n");
  outEd.set(text);
  setStatus("ok", `<b>${esc(I.generated)}</b> <span style="color:var(--dim)">· ${esc(tpl(I.stats, { n: count, v: "v" + $("ver").value, ms: Math.max(1, Math.round(performance.now() - t0)) }))}</span>`);
}
document.querySelectorAll("[data-gen]").forEach((b) => b.addEventListener("click", generate));
["ver", "fmt", "case", "sep", "count"].forEach((k) => $(k).addEventListener("change", () => { try { localStorage.setItem("dt_guid_" + k, $(k).value); } catch (e) {} generate(); }));
window.addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); generate(); } });
async function copy(btn) {
  try { await navigator.clipboard.writeText(text); const t = btn.textContent; btn.textContent = I.copied; setTimeout(() => (btn.textContent = t), 1400); }
  catch (e) { setStatus("err", esc(I.copy_fail)); }
}
$("copyOut").addEventListener("click", (e) => copy(e.currentTarget));
$("dl").addEventListener("click", () => {
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/plain" }));
  a.download = $("sep").value === "json" ? "guids.json" : "guids.txt"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
});
try { for (const k of KEYS) { const v = localStorage.getItem("dt_guid_" + k); if (v && [...$(k).options || []].some((o) => o.value === v) || (k === "count" && v)) $(k).value = v; } } catch (e) {}
generate();
window.__dt = { generate };
