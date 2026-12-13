/* Unix zaman damgası sayfası: zaman damgası <-> tarih, saat dilimi seçimi, canlı saat. Ağ isteği yok. */
const I = JSON.parse(document.getElementById("i18n").textContent);
const T = self.TimestampEngine;
const LANG = document.documentElement.lang || "en";
const $ = (id) => document.getElementById(id);
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const fmtN = (n) => n.toLocaleString(LANG, { maximumFractionDigits: 3 });
const rtf = (() => { try { return new Intl.RelativeTimeFormat(LANG, { numeric: "auto" }); } catch (e) { return null; } })();
function rel(ms) {
  if (!rtf) return "";
  const sec = (ms - Date.now()) / 1000, a = Math.abs(sec), s = Math.sign(sec) || 1;
  for (const [u, n] of [["year", 31536000], ["month", 2592000], ["day", 86400], ["hour", 3600], ["minute", 60], ["second", 1]]) if (a >= n || u === "second") return rtf.format(s * Math.round(a / n), u);
}

// saat dilimi listesi
const zones = (Intl.supportedValuesOf ? Intl.supportedValuesOf("timeZone") : []).filter((z) => z !== "UTC");
$("tz").innerHTML = `<option value="local">${esc(I.tz_local)} · ${esc(T.localZone())}</option><option value="UTC">${esc(I.tz_utc)}</option>` + zones.map((z) => `<option value="${z}">${z.replace(/_/g, " ")}</option>`).join("");
try { const v = localStorage.getItem("dt_ts_tz"); if (v && [...$("tz").options].some((o) => o.value === v)) $("tz").value = v; } catch (e) {}
const tz = () => ($("tz").value === "local" ? T.localZone() : $("tz").value);
const tzLabel = () => ($("tz").value === "local" ? T.localZone() : $("tz").value === "UTC" ? "UTC" : $("tz").value.replace(/_/g, " "));

function rows(el, list) {
  el.innerHTML = list.map(([k, v, extra]) => `<div class="crow"><div class="ck">${esc(k)}</div><div class="cv"><button type="button" class="copyv" data-v="${esc(v)}">${esc(v)}</button>${extra ? ` <span class="dim">${esc(extra)}</span>` : ""}</div></div>`).join("");
}
document.addEventListener("click", async (e) => {
  const b = e.target.closest(".copyv"); if (!b) return;
  try { await navigator.clipboard.writeText(b.dataset.v); b.classList.add("copied"); setTimeout(() => b.classList.remove("copied"), 900); } catch (x) {}
});

function describe(ms) {
  const z = tz(), p = T.parts(ms, z);
  return [
    [I.r_local, new Date(ms).toLocaleString(LANG, { timeZone: z, dateStyle: "full", timeStyle: "long" })],
    [I.r_iso, T.iso(ms, z), z === "UTC" ? "" : T.fmtOffset(p.off)],
    [I.r_utc, T.iso(ms, "UTC")],
    [I.r_rel, rel(ms)],
    [I.r_dow, new Date(ms).toLocaleDateString(LANG, { timeZone: z, weekday: "long" })],
    [I.r_sec, fmtN(Math.floor(ms / 1000)).replace(/\s/g, ""), ""],
    [I.r_ms, String(Math.round(ms))],
  ];
}
const UNIT = { s: "u_s", ms: "u_ms", us: "u_us", ns: "u_ns" };

function convertA() {
  const text = $("ts").value;
  if (!text.trim()) { $("ra").innerHTML = ""; $("ea").textContent = ""; return; }
  const r = T.toMs(text, $("unit").value);
  if (!r.ok) { $("ra").innerHTML = ""; $("ea").textContent = I.err[r.code]; return; }
  $("ea").textContent = "";
  const list = describe(r.ms);
  list[5] = [I.r_sec, String(Math.floor(r.ms / 1000))]; list[6] = [I.r_ms, String(Math.round(r.ms))];
  if (r.detected) list.unshift([I.unit, I.detected.replace("{u}", I[UNIT[r.unit]])]);
  rows($("ra"), list);
}
function convertB() {
  const text = $("dt").value;
  if (!text.trim()) { $("rb").innerHTML = ""; $("eb").textContent = ""; return; }
  const r = T.parseDate(text, tz());
  if (!r.ok) { $("rb").innerHTML = ""; $("eb").textContent = I.err.date; return; }
  $("eb").textContent = r.fallback ? I.fallback : r.explicitZone ? I.own_zone : tpl(I.interpreted, { tz: tzLabel() });
  rows($("rb"), [[I.r_sec, String(Math.floor(r.ms / 1000))], [I.r_ms, String(Math.round(r.ms))], [I.r_utc, T.iso(r.ms, "UTC")], [I.r_iso, T.iso(r.ms, tz())], [I.r_rel, rel(r.ms)]]);
}
const wall = (ms) => { const p = T.parts(ms, tz()), z = (n) => String(n).padStart(2, "0"); return `${p.y}-${z(p.m)}-${z(p.d)} ${z(p.h)}:${z(p.mi)}:${z(p.s)}`; };

$("ts").addEventListener("input", convertA); $("unit").addEventListener("change", convertA);
$("dt").addEventListener("input", convertB);
$("tz").addEventListener("change", () => { try { localStorage.setItem("dt_ts_tz", $("tz").value); } catch (e) {} convertA(); convertB(); });
$("nowA").addEventListener("click", () => { const n = Date.now(), u = $("unit").value; $("ts").value = u === "ms" ? n : u === "us" ? n * 1000 : u === "ns" ? n * 1000000 : Math.floor(n / 1000); convertA(); });
$("nowB").addEventListener("click", () => { $("dt").value = wall(Date.now()); convertB(); });
$("pick").addEventListener("input", () => { if ($("pick").value) { $("dt").value = $("pick").value.replace("T", " "); convertB(); } });

function tick() { const n = Date.now(); $("nowS").textContent = Math.floor(n / 1000); $("nowS").dataset.v = Math.floor(n / 1000); $("nowMs").textContent = n; $("nowMs").dataset.v = n; }
setInterval(tick, 100); tick();
$("ts").value = Math.floor(Date.now() / 1000); convertA();
$("dt").value = wall(Date.now()); convertB();
setInterval(() => { convertA(); convertB(); }, 30000);
