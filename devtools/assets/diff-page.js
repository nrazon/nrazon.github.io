/* Diff sayfası: iki CodeMirror editörü + satır/kelime farkı. JSON modunda iki taraf sıralanıp biçimlenir. Ağ isteği yok. */
import { createEditor } from "/devtools/assets/vendor/cm.js?v=2";

const I = JSON.parse(document.getElementById("i18n").textContent);
const D = self.DiffEngine, J = self.JsonEngine;
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const KEY = "dt_diff_prefs", MAXROWS = 4000;

const edL = createEditor({ parent: $("left"), plain: true, placeholder: I.ph_l, onChange: schedule });
const edR = createEditor({ parent: $("right"), plain: true, placeholder: I.ph_r, onChange: schedule });

try { const p = JSON.parse(localStorage.getItem(KEY)) || {}; for (const id of ["mode", "view", "ws"]) if (p[id]) $(id).value = p[id]; for (const id of ["ic", "ib"]) if (p[id] != null) $(id).checked = !!p[id]; } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify({ mode: $("mode").value, view: $("view").value, ws: $("ws").value, ic: $("ic").checked, ib: $("ib").checked })); } catch (e) {} };

let timer = 0, lastText = "";
const AUTO_ROWS = 200;      // bundan uzun karşılaştırmada "Yalnız değişenler" kendiliğinden açılır
let onlyUser = null;        // null = otomatik; true/false = kullanıcı elle seçti
function schedule() { clearTimeout(timer); timer = setTimeout(run, 250); }

function jsonMsg(er) {
  const a = Object.assign({}, er.args); if (a.ch != null) a.ch = "“" + (a.ch === "\n" ? "\\n" : a.ch === "\r" ? "\\r" : a.ch) + "”";
  return tpl(I.jerr[er.code] || I.jerr.char, a);
}

function inline(segs, cls) { return segs.map((g) => (g.c ? `<mark class="${cls}">${esc(g.s)}</mark>` : esc(g.s))).join(""); }

function run() {
  const o = { ws: $("ws").value, ignoreCase: $("ic").checked, ignoreBlank: $("ib").checked };
  let a = edL.get(), b = edR.get();
  const st = $("status"), out = $("result");
  $("nav").hidden = true;
  if (!a.trim() && !b.trim()) { st.className = "status"; st.textContent = I.empty; out.innerHTML = ""; lastText = ""; return; }
  if ($("mode").value === "json") {
    for (const [side, txt, set] of [[I.left, a, (v) => (a = v)], [I.right, b, (v) => (b = v)]]) {
      const r = D.jsonNormalize(txt, J);
      if (!r.ok) { st.className = "status err"; st.textContent = tpl(I.json_err, { side, msg: jsonMsg(r.error), line: r.error.line, col: r.error.col }); out.innerHTML = ""; lastText = ""; return; }
      set(r.out);
    }
  }
  const r = D.diffLines(a, b, o);
  const anyOpt = o.ws !== "none" || o.ignoreCase || o.ignoreBlank || $("mode").value === "json";
  if (r.same) { st.className = "status ok"; st.textContent = anyOpt ? I.same_opts : I.same; out.innerHTML = ""; lastText = ""; return; }
  st.className = "status"; st.textContent = tpl(I.stats, r.stats) + (r.approx ? " · " + I.approx : "");
  render(r, o);
  lastText = r.ops.map((p) => (p.t === "eq" ? "  " + (p.a >= 0 ? r.A[p.a] : r.B[p.b]) : p.t === "chg" ? "- " + r.A[p.a] + "\n+ " + r.B[p.b] : p.t === "del" ? "- " + r.A[p.a] : "+ " + r.B[p.b])).join("\n");
}

function render(r, o) {
  const side = $("view").value === "side", only = onlyUser == null ? r.ops.length > AUTO_ROWS : onlyUser;
  $("only").checked = only;
  const rows = only ? D.fold(r.ops, 3) : r.ops;
  let html = "", count = 0, changeId = 0, limited = false;
  const num = (n) => (n == null || n < 0 ? "" : n + 1);
  const cell = (op) => {
    if (op.t !== "chg") return null;
    const w = D.wordDiff(r.A[op.a], r.B[op.b], o);
    return { l: inline(w.l, "dl"), r: inline(w.r, "dr") };
  };
  for (const op of rows) {
    if (++count > MAXROWS) { limited = true; break; }
    if (op.t === "fold") {
      html += `<tr class="fold"><td colspan="${side ? 4 : 3}"><button type="button" class="foldbtn" data-fold="${count}">⋯ ${esc(tpl(I.fold, { n: op.ops.length }))}</button></td></tr>`;
      foldData[count] = op.ops; continue;
    }
    const first = op.t !== "eq" ? ` data-c="${changeId++}"` : "";
    const L = op.a != null && op.a >= 0 ? esc(r.A[op.a]) : "", R = op.b != null ? esc(r.B[op.b]) : "";
    if (side) {
      if (op.t === "eq") html += `<tr class="eq${op.blank ? " blk" : ""}"><td class="n">${num(op.a)}</td><td class="t">${L || R}</td><td class="n">${num(op.b)}</td><td class="t">${R}</td></tr>`;
      else if (op.t === "chg") { const c = cell(op); html += `<tr class="chg"${first}><td class="n">${num(op.a)}</td><td class="t l">${c.l}</td><td class="n">${num(op.b)}</td><td class="t r">${c.r}</td></tr>`; }
      else if (op.t === "del") html += `<tr class="del"${first}><td class="n">${num(op.a)}</td><td class="t l">${L}</td><td class="n"></td><td class="t"></td></tr>`;
      else html += `<tr class="add"${first}><td class="n"></td><td class="t"></td><td class="n">${num(op.b)}</td><td class="t r">${R}</td></tr>`;
    } else {
      if (op.t === "eq") html += `<tr class="eq${op.blank ? " blk" : ""}"><td class="n">${num(op.a)}</td><td class="n">${num(op.b)}</td><td class="t"><span class="sg"> </span>${L || R}</td></tr>`;
      else if (op.t === "chg") { const c = cell(op); html += `<tr class="del"${first}><td class="n">${num(op.a)}</td><td class="n"></td><td class="t l"><span class="sg">−</span>${c.l}</td></tr><tr class="add"><td class="n"></td><td class="n">${num(op.b)}</td><td class="t r"><span class="sg">+</span>${c.r}</td></tr>`; }
      else if (op.t === "del") html += `<tr class="del"${first}><td class="n">${num(op.a)}</td><td class="n"></td><td class="t l"><span class="sg">−</span>${L}</td></tr>`;
      else html += `<tr class="add"${first}><td class="n"></td><td class="n">${num(op.b)}</td><td class="t r"><span class="sg">+</span>${R}</td></tr>`;
    }
  }
  const head = side ? `<colgroup><col class="cn"><col class="ct"><col class="cn"><col class="ct"></colgroup>` : `<colgroup><col class="cn"><col class="cn"><col></colgroup>`;
  $("result").innerHTML = `<div class="dwrap"><table class="dtbl ${side ? "side" : "uni"}">${head}<tbody>${html}</tbody></table></div>` + (limited ? `<p class="dim" style="margin:8px 0">${esc(tpl(I.limit, { n: MAXROWS }))}</p>` : "");
  changes = [...$("result").querySelectorAll("tr[data-c]")]; cur = -1;
  $("nav").hidden = !changes.length; $("navN").textContent = changes.length ? tpl(I.changes_n, { i: "–", n: changes.length }) : "";
}
let foldData = {}, changes = [], cur = -1;

$("result").addEventListener("click", (e) => {
  const b = e.target.closest("[data-fold]"); if (!b) return;
  // katlanmış satırları aç: tüm diff'i "Yalnız değişenler" kapalı çiz ve o noktaya kaydır
  onlyUser = false; run();
});
function go(delta) {
  if (!changes.length) return;
  cur = (cur + delta + changes.length) % changes.length;
  changes.forEach((t) => t.classList.remove("cur")); const t = changes[cur]; t.classList.add("cur");
  t.scrollIntoView({ block: "center", behavior: "smooth" }); $("navN").textContent = tpl(I.changes_n, { i: cur + 1, n: changes.length });
}
$("prev").addEventListener("click", () => go(-1)); $("next").addEventListener("click", () => go(1));

for (const id of ["mode", "view", "ws", "ic", "ib"]) $(id).addEventListener("change", () => { save(); run(); });
$("only").addEventListener("change", () => { onlyUser = $("only").checked; run(); });
$("swap").addEventListener("click", () => { const a = edL.get(); edL.set(edR.get()); edR.set(a); run(); });
$("sample").addEventListener("click", () => { onlyUser = null; edL.set(I.sample_l); edR.set(I.sample_r); run(); });
$("clear").addEventListener("click", () => { onlyUser = null; edL.set(""); edR.set(""); run(); edL.focus(); });
$("copyDiff").addEventListener("click", async () => { if (!lastText) return; try { await navigator.clipboard.writeText(lastText); const b = $("copyDiff"), t = b.textContent; b.textContent = I.copied; setTimeout(() => (b.textContent = t), 1100); } catch (e) {} });
for (const [fid, ed] of [["fileL", edL], ["fileR", edR]]) $(fid).addEventListener("change", async (e) => { const f = e.target.files[0]; if (!f) return; ed.set(await f.text()); onlyUser = null; e.target.value = ""; run(); });
run();
window.__dt = { edL, edR, run };
