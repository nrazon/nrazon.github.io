/* Cron sayfası: ifadeyi cümleye çevirir (cronstrue, 4 dil), sonraki çalışmaları saat diliminde gösterir, ifade oluşturur. Ağ isteği yok. */
import cronstrue from "/devtools/assets/vendor/cronstrue.js?v=1";

const I = JSON.parse(document.getElementById("i18n").textContent);
const C = self.CronEngine, T = self.TimestampEngine;
const LANG = document.documentElement.lang || "en";
const LOCALE = { en: "en", tr: "tr", es: "es", pt: "pt_BR" }[LANG] || "en";
const $ = (id) => document.getElementById(id);
const tpl = (s, a) => s.replace(/\{(\w+)\}/g, (_, k) => (a && a[k] != null ? a[k] : ""));
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const rtf = (() => { try { return new Intl.RelativeTimeFormat(LANG, { numeric: "auto" }); } catch (e) { return null; } })();
function rel(ms) {
  if (!rtf) return "";
  const sec = (ms - Date.now()) / 1000, a = Math.abs(sec), s = Math.sign(sec) || 1;
  for (const [u, n] of [["year", 31536000], ["month", 2592000], ["day", 86400], ["hour", 3600], ["minute", 60], ["second", 1]]) if (a >= n || u === "second") return rtf.format(s * Math.round(a / n), u);
}

const zones = (Intl.supportedValuesOf ? Intl.supportedValuesOf("timeZone") : []).filter((z) => z !== "UTC");
$("tz").innerHTML = `<option value="local">${esc(I.tz_local)} · ${esc(T.localZone())}</option><option value="UTC">${esc(I.tz_utc)}</option>` + zones.map((z) => `<option value="${z}">${z.replace(/_/g, " ")}</option>`).join("");
try { const v = localStorage.getItem("dt_cron_tz"); if (v && [...$("tz").options].some((o) => o.value === v)) $("tz").value = v; } catch (e) {}
const tz = () => ($("tz").value === "local" ? T.localZone() : $("tz").value);

$("preset").innerHTML = `<option value="">${esc(I.preset)}…</option>` + I.p.map((l, i) => `<option value="${i}">${esc(l)}</option>`).join("");
const PRESETS = JSON.parse(document.getElementById("presets").textContent);

function run() {
  const text = $("expr").value;
  const out = $("result"), st = $("status");
  const p = C.parse(text);
  if (!p.ok) {
    out.hidden = true;
    const a = Object.assign({}, p.args || {}); if (a.field) a.field = I.f[a.field];
    st.className = "status" + (p.code === "empty" ? "" : " err");
    st.textContent = tpl(I.err[p.code], a);
    return;
  }
  st.className = "status ok"; st.textContent = p.kind === "unix" ? I.kind_unix : I.kind_quartz;
  out.hidden = false;
  let desc;
  try { desc = cronstrue.toString(p.expr, { locale: LOCALE, use24HourTimeFormat: true, dayOfWeekStartIndexZero: p.kind === "unix", throwExceptionOnParseError: true }); }
  catch (e) { desc = ""; }
  $("desc").textContent = desc || I.no_desc;
  const names = p.kind === "unix" ? ["min", "hour", "dom", "mon", "dow"] : ["sec", "min", "hour", "dom", "mon", "dow", "year"];
  const toks = p.expr.split(" ");
  $("fields").innerHTML = names.slice(0, toks.length).map((n, i) => `<div class="fcell"><div class="fk">${esc(I.f[n])}</div><code>${esc(toks[i])}</code></div>`).join("");
  const count = +$("count").value, runs = C.nextRuns(p, Date.now(), count, tz());
  $("runs").innerHTML = runs.length
    ? runs.map((ms) => `<li><b>${esc(new Date(ms).toLocaleString(LANG, { timeZone: tz(), weekday: "short", year: "numeric", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23" }))}</b> <span class="dim">· ${esc(rel(ms))}</span></li>`).join("")
    : `<li class="dim">${esc(I.none)}</li>`;
}
$("expr").addEventListener("input", run);
$("count").addEventListener("change", run);
$("tz").addEventListener("change", () => { try { localStorage.setItem("dt_cron_tz", $("tz").value); } catch (e) {} run(); });
$("preset").addEventListener("change", () => { const v = $("preset").value; if (v !== "") { $("expr").value = PRESETS[+v]; $("preset").value = ""; run(); } });

// ifade oluşturucu (tek yönlü: seçimlerden ifade üretir)
const BF = [["min", 0, 59], ["hour", 0, 23], ["dom", 1, 31], ["mon", 1, 12], ["dow", 0, 6]];
$("builder").innerHTML = BF.map(([k]) => `<div class="brow" data-k="${k}"><div class="bk">${esc(I.f[k])}</div>
  <select data-t><option value="every">${esc(I.t_every)}</option><option value="step">${esc(I.t_step)}</option><option value="list">${esc(I.t_list)}</option><option value="range">${esc(I.t_range)}</option></select>
  <input type="text" data-v hidden></div>`).join("");
const PH = { step: I.b_ph_step, list: I.b_ph_list, range: I.b_ph_range };
function build() {
  const parts = [...$("builder").querySelectorAll(".brow")].map((r) => {
    const t = r.querySelector("[data-t]").value, inp = r.querySelector("[data-v]"), v = inp.value.trim().replace(/\s+/g, "");
    inp.hidden = t === "every"; inp.placeholder = PH[t] || "";
    return t === "every" || !v ? "*" : t === "step" ? "*/" + v : v;
  });
  $("expr").value = parts.join(" "); run();
}
$("builder").addEventListener("input", build); $("builder").addEventListener("change", build);

$("expr").value = "*/5 * * * *"; run();
setInterval(run, 30000);
