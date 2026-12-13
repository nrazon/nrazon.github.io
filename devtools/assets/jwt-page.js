/* JWT çözücü sayfası: canlı çözer, exp/iat/nbf'yi yerel saatle gösterir. İmzayı DOĞRULAMAZ. Ağ isteği yok. */
import { createEditor } from "/devtools/assets/vendor/cm.js?v=2";

const I = JSON.parse(document.getElementById("i18n").textContent);
const LANG = document.documentElement.lang || "en";
const $ = (id) => document.getElementById(id);
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const status = $("status");
const setStatus = (kind, html) => { status.className = "status " + kind; status.innerHTML = html; };

const tokEd = createEditor({ parent: $("tok"), plain: true, wrap: true, placeholder: I.placeholder, onChange: () => schedule() });
const hdrEd = createEditor({ parent: $("hdr"), readOnly: true, wrap: true, placeholder: "{ }" });
const payEd = createEditor({ parent: $("pay"), readOnly: true, wrap: true, placeholder: "{ }" });

let cur = null, timer = 0;
function schedule() { clearTimeout(timer); timer = setTimeout(decode, 120); }

function decode() {
  const text = tokEd.get();
  cur = null;
  if (!text.trim()) { hdrEd.set(""); payEd.set(""); $("result").hidden = true; setStatus("", esc(I.ready)); return; }
  const r = self.JwtEngine.decode(text, self.Base64Engine, self.JsonEngine);
  if (!r.ok) {
    $("result").hidden = true;
    const a = Object.assign({}, r.args || {});
    if (a.part) a.part = I.parts[a.part];
    if (r.code === "b64" && a.ch) a.ch = "“" + a.ch + "”";
    setStatus("err", esc(tpl(I.err[r.code], a)));
    return;
  }
  cur = r;
  hdrEd.set(r.header.pretty); payEd.set(r.payload.pretty);
  $("result").hidden = false;
  renderMeta();
  setStatus("ok", `<b>${esc(I.decoded)}</b> <span style="color:var(--dim)">· ${esc(I.notverified_short)}</span>`);
}

const rtf = (() => { try { return new Intl.RelativeTimeFormat(LANG, { numeric: "auto" }); } catch (e) { return null; } })();
function rel(sec) {   // sec: şimdiden fark (saniye); negatif = geçmiş
  if (!rtf) return "";
  const a = Math.abs(sec), s = Math.sign(sec) || 1;
  const units = [["year", 31536000], ["month", 2592000], ["day", 86400], ["hour", 3600], ["minute", 60], ["second", 1]];
  for (const [u, n] of units) if (a >= n || u === "second") return rtf.format(s * Math.round(a / n), u);
}
function when(v) {
  if (typeof v !== "number" || !isFinite(v)) return null;
  const d = new Date(v * 1000); if (isNaN(d)) return null;
  const now = Date.now() / 1000;
  return { local: d.toLocaleString(LANG, { dateStyle: "medium", timeStyle: "medium" }), utc: d.toISOString().replace(".000Z", "Z"), rel: rel(v - now), v };
}

function renderMeta() {
  if (!cur) return;
  const p = cur.payload.obj, h = cur.header.obj, rows = [];
  const alg = typeof h.alg === "string" ? h.alg : null;
  if (alg) rows.push([I.claims_l.alg, `<code>${esc(alg)}</code>` + (alg.toLowerCase() === "none" ? ` <span class="pill warn">${esc(I.alg_none)}</span>` : "")]);
  for (const k of ["iss", "sub", "aud", "jti"]) if (k in p) rows.push([I.claims_l[k], `<code>${esc(Array.isArray(p[k]) ? p[k].join(", ") : typeof p[k] === "object" ? JSON.stringify(p[k]) : String(p[k]))}</code>`]);
  const now = Date.now() / 1000;
  const W = {}; for (const k of ["exp", "nbf", "iat"]) if (k in p) W[k] = when(p[k]);
  for (const k of ["iat", "nbf", "exp"]) if (k in p) {
    const w = W[k];
    rows.push([I.claims_l[k], w ? `<b>${esc(w.local)}</b> <span class="dim">· ${esc(w.rel)}</span><br><span class="dim">UTC ${esc(w.utc)} · <code>${esc(String(p[k]))}</code></span>` : `<span class="pill warn">${esc(I.bad_time)}</span> <code>${esc(JSON.stringify(p[k]))}</code>`]);
  }
  let badge = ["noexp", I.b_noexp];
  if (W.exp) badge = now >= W.exp.v ? ["expired", I.b_expired] : W.nbf && now < W.nbf.v ? ["notyet", I.b_notyet] : ["valid", I.b_valid];
  else if (W.nbf && now < W.nbf.v) badge = ["notyet", I.b_notyet];
  $("badge").className = "pill " + badge[0]; $("badge").textContent = badge[1];
  $("claims").innerHTML = rows.map(([k, v]) => `<div class="crow"><div class="ck">${esc(k)}</div><div class="cv">${v}</div></div>`).join("") || `<p class="dim">${esc(I.no_claims)}</p>`;
  const sig = cur.signature;
  $("sig").textContent = sig.raw || I.empty_sig;
  $("sigmeta").textContent = sig.raw ? (sig.bytes != null ? tpl(I.sig_bytes, { n: sig.bytes }) : "") : "";
}
setInterval(() => { if (cur) renderMeta(); }, 1000);

async function copy(text, btn) {
  try { await navigator.clipboard.writeText(text); const t = btn.textContent; btn.textContent = I.copied; setTimeout(() => (btn.textContent = t), 1400); }
  catch (e) { setStatus("err", esc(I.copy_fail)); }
}
$("copyTok").addEventListener("click", (e) => copy(tokEd.get(), e.currentTarget));
$("copyHdr").addEventListener("click", (e) => cur && copy(cur.header.pretty, e.currentTarget));
$("copyPay").addEventListener("click", (e) => cur && copy(cur.payload.pretty, e.currentTarget));
$("clear").addEventListener("click", () => { tokEd.set(""); tokEd.focus(); });
$("sample").addEventListener("click", () => {
  const b = (o) => btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  const now = Math.floor(Date.now() / 1000);
  tokEd.set(b({ alg: "HS256", typ: "JWT" }) + "." + b({ sub: "1234567890", name: "Nesim Apps", iss: "https://nesimapps.com", aud: ["dev", "test"], iat: now, nbf: now, exp: now + 3600 }) + ".c2lnbmF0dXJlLWV4YW1wbGU");
});
window.__dt = { decode, set: (t) => tokEd.set(t) };
setStatus("", esc(I.ready));
