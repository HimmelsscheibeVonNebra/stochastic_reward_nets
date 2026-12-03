/* Mercury 웹 실행기 — CheerpJ로 브라우저에서 Mercury 6.2 CLI 실행 */
"use strict";

const loader = "https://cjrtnc.leaningtech.com/5.0/loader.js";
const BASE_PATH = new URL(".", window.location.href).pathname.replace(/\/$/, "");
const APP_BASE = `/app${BASE_PATH}`;
const MERCURY_CP = `${APP_BASE}/mercury/Mercury6.2.jar:${APP_BASE}/runner.jar`;
const OUT_PATH = "/files/web_output.txt";
const RUNNER_MAIN = "modcsweb.Runner";

const $ = (id) => document.getElementById(id);
const editor = $("editor"), output = $("output"), runBtn = $("btn-run");
const statusBox = $("runtime-status"), runStatus = $("run-status");

let cjReady = false;

/* ---------- 런타임 초기화 ---------- */
async function bootRuntime() {
  statusBox.textContent = "런타임 내려받는 중… (최초 1회)";
  statusBox.className = "status busy";
  const t0 = performance.now();
  await new Promise((res, rej) => {
    const s = document.createElement("script");
    s.src = loader; s.onload = res; s.onerror = () => rej(new Error("CheerpJ 로더 로드 실패"));
    document.head.appendChild(s);
  });
  await cheerpjInit({ version: 8, status: "none" });
  cjReady = true;
  const dt = ((performance.now() - t0) / 1000).toFixed(1);
  statusBox.textContent = `준비 완료 (${dt}s)`;
  statusBox.className = "status ready";
  runBtn.disabled = false;
  runStatus.textContent = "예제를 고르고 실행을 누르세요.";
}

/* ---------- 프리셋 ---------- */
function fillPresets() {
  const sel = $("preset");
  for (const p of PRESETS) {
    const o = document.createElement("option");
    o.value = p.id; o.textContent = p.name;
    sel.appendChild(o);
  }
  editor.value = PRESETS[0].code;
}
$("btn-load").addEventListener("click", () => {
  const p = PRESETS.find((x) => x.id === $("preset").value);
  if (p) editor.value = p.code;
});

/* ---------- 실행 ---------- */
async function runModel() {
  if (!cjReady) return;
  const code = editor.value.trim();
  if (!code) { runStatus.textContent = "모델을 입력하세요."; return; }
  runBtn.disabled = true;
  runStatus.textContent = "실행 중… (JVM+해석, 수십 초 걸릴 수 있습니다)";
  statusBox.textContent = "모델 실행 중"; statusBox.className = "status busy";
  output.textContent = "";
  const t0 = performance.now();
  try {
    await cheerpOSAddStringFile("/str/model.mry", code);
    const exit = await cheerpjRunMain(RUNNER_MAIN, MERCURY_CP, "-cli", "/str/model.mry");
    let text = "";
    try {
      const blob = await cjFileBlob(OUT_PATH);
      text = await blob.text();
    } catch (e) {
      text = `(출력 파일을 읽지 못했습니다: ${e})`;
    }
    const dt = ((performance.now() - t0) / 1000).toFixed(1);
    output.textContent = (text || "(출력 없음)") + `\n[exit=${exit}, ${dt}s]`;
    renderResults(text);
    runStatus.textContent = `완료 (exit=${exit}, ${dt}s)`;
    statusBox.textContent = "준비 완료"; statusBox.className = "status ready";
  } catch (e) {
    output.textContent += `\n[오류] ${e}\n`;
    runStatus.textContent = "실행 실패";
    statusBox.textContent = "오류"; statusBox.className = "status error";
  } finally {
    runBtn.disabled = false;
  }
}
runBtn.addEventListener("click", runModel);

/* ---------- 결과 파싱·렌더링 ---------- */
function parseResults(text) {
  const series = new Map(); // name -> [{t, v}]
  for (const ln of (text || "").split("\n")) {
    const m = ln.match(/^RESULT,([^,]+),([^,]+),([^,\s]+)/);
    if (!m) continue;
    const name = m[1], t = parseFloat(m[2]), v = parseFloat(m[3]);
    if (!isFinite(t) || !isFinite(v)) continue;
    if (!series.has(name)) series.set(name, []);
    series.get(name).push({ t, v });
  }
  for (const arr of series.values()) arr.sort((a, b) => a.t - b.t);
  return series;
}

const COLORS = ["#0f4c5c", "#1f9d55", "#b46a0a", "#7c4dbe", "#c23a5c"];

function renderResults(text) {
  const series = parseResults(text);
  drawChart(series);
  fillTable(series);
}

function fillTable(series) {
  const tb = $("result-table").querySelector("tbody");
  tb.innerHTML = "";
  let n = 0;
  for (const [name, pts] of series) {
    for (const p of pts) {
      if (++n > 200) break;
      const tr = document.createElement("tr");
      tr.innerHTML = `<td></td><td></td><td></td>`;
      const c = tr.cells;
      c[0].textContent = name; c[1].textContent = p.t; c[2].textContent = p.v;
      tb.appendChild(tr);
    }
  }
  $("result-table").hidden = true;
  $("chart").parentElement.hidden = false;
  const btn = $("btn-asis");
  btn.hidden = n === 0;
  btn.textContent = "표로 보기";
}

$("btn-asis").addEventListener("click", () => {
  const t = $("result-table");
  const showTable = t.hidden;
  t.hidden = !showTable;
  $("chart").parentElement.hidden = showTable;
  $("btn-asis").textContent = showTable ? "그래프로 보기" : "표로 보기";
});

function drawChart(series) {
  const canvas = $("chart"), ctx = canvas.getContext("2d");
  const W = canvas.width, H = canvas.height;
  const pad = { l: 56, r: 14, t: 14, b: 34 };
  ctx.clearRect(0, 0, W, H);
  $("chart-empty").style.display = series.size ? "none" : "flex";
  if (!series.size) return;

  let tMin = Infinity, tMax = -Infinity, vMin = Infinity, vMax = -Infinity;
  for (const pts of series.values())
    for (const p of pts) {
      tMin = Math.min(tMin, p.t); tMax = Math.max(tMax, p.t);
      vMin = Math.min(vMin, p.v); vMax = Math.max(vMax, p.v);
    }
  if (vMax - vMin < 1e-9) { vMin -= 0.5; vMax += 0.5; }
  if (tMax - tMin < 1e-9) tMax = tMin + 1;
  const X = (t) => pad.l + ((t - tMin) / (tMax - tMin)) * (W - pad.l - pad.r);
  const Y = (v) => H - pad.b - ((v - vMin) / (vMax - vMin)) * (H - pad.t - pad.b);
  const tick = (lo, hi, i, n) => {          // 보기 좋은 눈금 값
    const step = (hi - lo) / n;
    const d = step >= 1 ? 0 : step >= 0.1 ? 1 : step >= 0.01 ? 2 : 4;
    return +(lo + i * step).toFixed(d);
  };

  ctx.strokeStyle = "#e2e8ee"; ctx.lineWidth = 1;
  for (let i = 0; i <= 5; i++) {
    const y = pad.t + (i / 5) * (H - pad.t - pad.b);
    ctx.beginPath(); ctx.moveTo(pad.l, y); ctx.lineTo(W - pad.r, y); ctx.stroke();
  }
  ctx.fillStyle = "#5b6b7a"; ctx.font = "11px Menlo, monospace"; ctx.textAlign = "right";
  for (let i = 0; i <= 5; i++) {
    const v = tick(vMin, vMax, i, 5);
    ctx.fillText(String(v), pad.l - 6, H - pad.b - (i / 5) * (H - pad.t - pad.b) + 4);
  }
  ctx.textAlign = "center";
  for (let i = 0; i <= 6; i++) {
    const t = tick(tMin, tMax, i, 6);
    ctx.fillText(String(t), pad.l + (i / 6) * (W - pad.l - pad.r), H - pad.b + 16);
  }
  ctx.save();
  ctx.translate(12, (H - pad.b + pad.t) / 2); ctx.rotate(-Math.PI / 2);
  ctx.fillText("값", 0, 0); ctx.restore();
  ctx.fillText("시간 t (h)", (pad.l + W - pad.r) / 2, H - 6);

  let ci = 0;
  for (const [name, pts] of series) {
    const color = COLORS[ci++ % COLORS.length];
    ctx.strokeStyle = color; ctx.lineWidth = 2.2; ctx.beginPath();
    pts.forEach((p, i) => (i ? ctx.lineTo(X(p.t), Y(p.v)) : ctx.moveTo(X(p.t), Y(p.v))));
    ctx.stroke();
    ctx.fillStyle = color;
    for (const p of pts) { ctx.beginPath(); ctx.arc(X(p.t), Y(p.v), 2.4, 0, 7); ctx.fill(); }
  }
  ci = 0;
  let lx = pad.l + 6;
  for (const [name] of series) {
    const color = COLORS[ci++ % COLORS.length];
    ctx.fillStyle = color; ctx.fillRect(lx, 4, 10, 8);
    ctx.fillStyle = "#1a2430"; ctx.font = "11px sans-serif"; ctx.textAlign = "left";
    ctx.fillText(name, lx + 14, 12);
    lx += 28 + ctx.measureText(name).width + 8;
  }
}
const fmt = (x) =>
  Math.abs(x) >= 1000 || Number.isInteger(x) ? String(x) : x.toFixed(4).replace(/0+$/, "").replace(/\.$/, "");

/* ---------- 미니 Token Game ---------- */
const tg = { up: 1, down: 0, log: [] };
const SVGNS = "http://www.w3.org/2000/svg";
function el(tag, attrs, parent) {
  const e = document.createElementNS(SVGNS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  (parent || $("pn-svg")).appendChild(e);
  return e;
}
function drawTG() {
  const svg = $("pn-svg");
  svg.innerHTML = "";
  const P = { up: [80, 100], fail: [230, 45], down: [380, 100], repair: [230, 155] };
  const line = (a, b, color, w) =>
    el("line", {
      x1: P[a][0], y1: P[a][1], x2: P[b][0], y2: P[b][1],
      stroke: color, "stroke-width": w, "marker-end": "url(#arrow)",
    });
  el("defs", {}).innerHTML =
    `<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
       <path d="M0,0 L10,5 L0,10 z" fill="#0f4c5c"/></marker>`;
  line("up", "fail", "#0f4c5c", 2);
  line("fail", "down", "#0f4c5c", 2);
  line("down", "repair", "#0f4c5c", 2);
  line("repair", "up", "#0f4c5c", 2);

  const enabled = tg.up >= 1 ? "Fail" : tg.down >= 1 ? "Repair" : null;
  for (const key of ["fail", "repair"]) {
    const name = key === "fail" ? "Fail" : "Repair";
    const on = enabled === name;
    el("rect", {
      x: P[key][0] - 7, y: P[key][1] - 26, width: 14, height: 52, rx: 2,
      fill: on ? "#1f9d55" : "#0a3542",
      style: `cursor:${on ? "pointer" : "not-allowed"}`,
      id: `bar-${key}`,
    });
    el("text", {
      x: P[key][0] + 14, y: P[key][1] + 5, "font-size": 13, "font-weight": 700,
      fill: on ? "#146a3a" : "#0f4c5c",
    }).textContent = name;
  }
  for (const key of ["up", "down"]) {
    const name = key === "up" ? "Up" : "Down";
    el("circle", { cx: P[key][0], cy: P[key][1], r: 32, fill: "#fff", stroke: "#0f4c5c", "stroke-width": 2 });
    const k = key === "up" ? tg.up : tg.down;
    if (k >= 1) el("circle", { cx: P[key][0], cy: P[key][1], r: 7, fill: "#0f1e2e" });
    el("text", {
      x: P[key][0], y: P[key][1] + 50, "font-size": 13, "font-weight": 700,
      "text-anchor": "middle", fill: "#0f1e2e",
    }).textContent = name;
  }
  $("bar-fail").addEventListener("click", () => fire("Fail"));
  $("bar-repair").addEventListener("click", () => fire("Repair"));
  $("tg-marking").textContent = `M = (${tg.up}, ${tg.down})`;
  $("tg-sum").textContent = tg.up + tg.down;
}
function fire(t) {
  if (t === "Fail" && tg.up >= 1) { tg.up--; tg.down++; }
  else if (t === "Repair" && tg.down >= 1) { tg.down--; tg.up++; }
  else return;
  tg.log.unshift(`${tg.log.length + 1}. ${t} 발화 → (${tg.up},${tg.down}) 합=${tg.up + tg.down}`);
  renderTGLog();
  drawTG();
}
function renderTGLog() {
  const ol = $("tg-log");
  ol.innerHTML = "";
  for (const item of tg.log.slice(0, 20)) {
    const li = document.createElement("li");
    li.textContent = item;
    ol.appendChild(li);
  }
}
$("tg-reset").addEventListener("click", () => {
  tg.up = 1; tg.down = 0; tg.log = [];
  renderTGLog(); drawTG();
});

/* ---------- 시작 ---------- */
fillPresets();
drawTG();
renderTGLog();
bootRuntime().catch((e) => {
  statusBox.textContent = "초기화 실패: " + e.message;
  statusBox.className = "status error";
});
