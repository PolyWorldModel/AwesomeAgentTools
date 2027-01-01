const $ = (s) => document.querySelector(s),
  enc = (s) =>
    String(s)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
const reduced = matchMedia("(prefers-reduced-motion:reduce)"),
  all = data.tools;
const hero = $("#hero"),
  panel = $("#panel"),
  content = $("#content"),
  q = $("#q"),
  category = $("#category"),
  entry = $("#entry"),
  rows = $("#rows");
let stack = false,
  pair = null,
  screens = [];
const options = (arr, zero) =>
  '<option value="">' + zero + "</option>" + arr.map((s) => "<option>" + enc(s) + "</option>").join("");
function reset(isStack = false) {
  stack = isStack;
  pair = null;
  q.value = "";
  category.innerHTML = options(stack ? support : sections, labels.categories);
  entry.innerHTML = options(
    [...new Set(all.map((t) => t.entry).filter((e) => e !== "Supporting"))].sort(),
    labels.interfaces,
  );
  entry.hidden = stack;
  $("#core").classList.toggle("selected", !stack);
  $("#stack").classList.toggle("selected", stack);
  render();
}
const normalize = (s) => s.normalize("NFKC").toLowerCase().replace(/\s+/g, " ").trim();
const taskSteps = new Map(Object.values(scenarios).flatMap(({ steps }) => Object.entries(steps)));
const taskTerms = Object.values(scenarios).map(({ tools, terms }) => ({
  tools,
  terms: terms.map(normalize),
}));
function recommendations(query) {
  if (!query || stack || pair || all.some((t) => normalize(t.name) === query)) return [];
  const matches = new Map();
  for (const [title, first, use, second, alternative] of pairs) {
    if (query === normalize(title)) return [first, second];
    if (query === normalize(use)) return [first];
    if (query === normalize(alternative)) return [second];
  }
  for (const { terms, tools } of taskTerms) {
    for (const term of terms) {
      const hit = /^[a-z0-9 ]+$/.test(term)
        ? (" " + query.replace(/[^a-z0-9]+/g, " ") + " ").includes(" " + term + " ")
        : query.includes(term);
      if (hit)
        for (const name of tools) matches.set(name, Math.max(matches.get(name) || 0, term.length));
    }
  }
  return [...matches.keys()].sort((a, b) => matches.get(b) - matches.get(a));
}
function render() {
  const query = normalize(q.value);
  const words = query.split(/\s+/);
  const suggested = recommendations(query);
  let res = all.filter(
    (t) =>
      stack === (t.entry === "Supporting") &&
      (!pair || pair.includes(t.name)) &&
      (!category.value || t.category === category.value) &&
      (!entry.value || t.entry === entry.value) &&
      (suggested.includes(t.name) ||
        words.every((x) => normalize([t.name, t.use, t.entry, t.category].join(" ")).includes(x))),
  );
  if (suggested.length) {
    const order = (name) => (suggested.includes(name) ? suggested.indexOf(name) : suggested.length);
    res.sort((a, b) => order(a.name) - order(b.name));
  }
  $("#count").textContent = (res.length === 1 ? labels.result : labels.results).replace(
    "{n}",
    res.length,
  );
  rows.innerHTML =
    res
      .map(
        (t, i) =>
          "<details " +
          (i === 0 || pair || suggested.includes(t.name) ? "open" : "") +
          "><summary><small>" +
          (stack ? "S" : "T") +
          "." +
          String(i + 1).padStart(3, "0") +
          " /</small>" +
          enc(t.name) +
          '<b></b></summary><div class="detail"><p>' +
          enc((suggested.includes(t.name) && taskSteps.get(t.name)) || t.use) +
          "</p><small>" +
          enc(t.category) +
          (stack ? "" : " · " + enc(t.entry)) +
          '</small><a href="' +
          enc(t.url) +
          '" target="_blank" rel="noopener noreferrer">' +
          enc(labels.open) +
          " ↗</a></div></details>",
      )
      .join("") || "<p>" + enc(labels.none) + "</p>";
}
q.oninput =
  category.onchange =
  entry.onchange =
    () => {
      pair = null;
      render();
    };
$("#core").onclick = () => reset();
$("#stack").onclick = () => reset(true);
$("#reset").onclick = () => reset(stack);
function openIndex() {
  if (panel.open) panel.close();
  $("#index").scrollIntoView();
}
function download() {
  const blob = URL.createObjectURL(
    new Blob([JSON.stringify(data, null, 2) + "\n"], { type: "application/json" }),
  );
  const a = document.createElement("a");
  a.href = blob;
  a.download = catalogName;
  a.click();
  setTimeout(() => URL.revokeObjectURL(blob), 3000);
}
function row(key, label, sub = "") {
  return (
    '<button class="row" data-fn="' +
    enc(key) +
    '"><span>' +
    enc(label) +
    (sub ? "<small>" + enc(sub) + "</small>" : "") +
    "</span><span>↗</span></button>"
  );
}
const shortcuts = [
  ["index", labels["tools"]],
  ["stack", labels["Supporting stack"]],
  ["compare", labels["byTask"]],
  ["repo", labels["repo"]],
  ["json", labels["get"]],
  ["more", labels["more"]],
];
function showTask(key) {
  if (!Object.hasOwn(scenarios, key)) return;
  reset();
  q.value = scenarios[key].title;
  render();
  openIndex();
}
function action(k, pop = false) {
  if (k.startsWith("task-")) return showTask(k.slice(5));
  if (k === "home") {
    panel.close();
    scrollTo(0, 0);
    return;
  }
  if (k === "json") return download();
  if (k === "repo") {
    if (location.protocol === "file:") return action("README");
    window.open("https://github.com/PolyWorldModel/AwesomeAgentTools", "_blank", "noopener,noreferrer");
    return;
  }
  if (k === "index" || k === "stack") {
    reset(k === "stack");
    openIndex();
    return;
  }
  if (k.startsWith("pair-")) {
    reset();
    const p = pairs[Number(k.slice(5))];
    pair = [p[1], p[3]];
    render();
    openIndex();
    return;
  }
  if (!panel.open) screens = [];
  if (!pop) screens.push(k);
  panel.classList.toggle("doc", !!docs[k]);
  $("#back").hidden = screens.length <= 1;
  content.innerHTML =
    docs[k] ||
    (k === "compare"
      ? "<h2>" +
        enc(labels.byTask) +
        "</h2>" +
        Object.entries(scenarios)
          .map(([key, value]) => row("task-" + key, value.title, value.tools.join(" · ")))
          .join("") +
        pairs
          .map(([title, a, b, c, d], i) =>
            row(
              "pair-" + i,
              title,
              a +
                labels.for +
                b +
                labels.separator +
                c +
                labels.for +
                d +
                (document.documentElement.lang === "en" ? "." : ""),
            ),
          )
          .join("")
      : k === "menu" || k === "map"
        ? shortcuts.map((a) => row(...a)).join("")
        : "<h2>AwesomeAgentTools</h2>" +
          [
            ["repo", labels["github"]],
            ["README", labels["readme"]],
            ["Supporting stack", labels["Supporting stack"]],
            ["Contributing", labels["Contribute"]],
            ["json", labels["download"]],
            ["Credits", labels["credits"]],
          ]
            .map((a) => row(...a))
            .join(""));
  if (!panel.open) panel.showModal();
  panel.scrollTop = 0;
}
$("#back").onclick = () => {
  screens.pop();
  action(screens.at(-1), true);
};
$("#close").onclick = () => panel.close();
document.addEventListener("click", (e) => {
  let b = e.target.closest("[data-fn]");
  if (b) {
    action(b.dataset.fn);
    return;
  }
  if (e.target === panel) {
    const r = panel.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)
      panel.close();
  }
  const h = e.target.closest("a")?.getAttribute("href");
  if (Object.hasOwn(files, h)) {
    e.preventDefault();
    action(files[h]);
    return;
  }
  if (h?.startsWith("#")) {
    e.preventDefault();
    content.querySelector('[id="' + h.slice(1) + '"]')?.scrollIntoView({ block: "center" });
  }
});
document.onkeydown = (e) => {
  if (e.key === "/" && !panel.open && !e.ctrlKey && !e.metaKey && document.activeElement !== q) {
    e.preventDefault();
    openIndex();
    q.focus({ preventScroll: true });
  }
};
reset();
const startTask = new URLSearchParams(location.search).get("task");
if (startTask) showTask(startTask);
$("#language").onchange = (event) => {
  const taskKey = Object.keys(scenarios).find((key) => scenarios[key].title === q.value);
  const target = taskKey
    ? "?task=" + taskKey + "#index"
    : scrollY >= hero.offsetHeight * 0.6
      ? "#index"
      : "";
  location.href = event.target.value + target;
};
const openDoc = { README: "README", STACK: "Supporting stack", CONTRIBUTING: "Contributing" };
if (Object.hasOwn(openDoc, location.hash.slice(1))) action(openDoc[location.hash.slice(1)]);
const { sin, cos, PI, max, min } = Math,
  tau = 2 * PI;
const wheel = $("#wheel"),
  ctx = wheel.getContext("2d", { alpha: false }),
  mini = $("#minimap").getContext("2d");
let w,
  h,
  small,
  last = 0,
  mx = 0,
  my = 0,
  phase = 0,
  paused = false;
function drawMap() {
  let off = scrollY > hero.offsetHeight * 0.55;
  $(".links button").classList.toggle("active", off);
  mini.clearRect(0, 0, 192, 108);
  mini.fillStyle = "#ffffff2a";
  mini.fillRect(off ? 0 : 96, 0, off ? 192 : 96, 108);
  mini.fillStyle = "#ffffff99";
  if (!off) {
    for (let [x, y, u, v] of [
      [10, 27, 47, 3],
      [10, 34, 71, 8],
      [10, 43, 59, 4],
      [38, 67, 20, 6],
    ])
      mini.fillRect(x, y, u, v);
  } else {
    mini.fillRect(9, 30, 48, 7);
    for (let i = 0; i < 12; i++) mini.fillRect(85, 5 + i * 9, 78 + sin(i) * 15, 3);
    mini.fillStyle = "#ff9a00";
    mini.fillRect(0, (104 * scrollY) / max(1, document.body.scrollHeight - innerHeight), 192, 3);
  }
}
function seal() {
  let c = $("#seal").getContext("2d");
  c.fillStyle = "#ddd";
  for (let i = 0; i < 15; i++)
    for (let j = 0; j < 15; j++)
      if ((i + j) % 3 === 0 || sin(i * 0.7 + j * 0.43) > 0.6) {
        c.fillRect(i * 4, j * 4, 2, 2);
        c.fillRect(i * 4 + 2, j * 4 - 2, 2, 2);
      }
  const a = document.createElement("canvas");
  a.width = 1060;
  a.height = 350;
  let pen = a.getContext("2d");
  pen.font = "10px Mono";
  pen.fillStyle = "#eee";
  pen.letterSpacing = "1.8px";
  let txt = all
    .map((t) => t.name)
    .join("  /  ")
    .toUpperCase();
  for (let i = 0; i < 25; i++) pen.fillText(txt.slice(i * 43, i * 43 + 155), 0, 11 + i * 14);
  $(".texture").style.backgroundImage = "url(" + a.toDataURL() + ")";
}
function resize() {
  const box = wheel.getBoundingClientRect();
  w = box.width;
  h = box.height;
  small = innerWidth <= 760;
  const dpi = min(devicePixelRatio, 2);
  wheel.width = w * dpi;
  wheel.height = h * dpi;
  ctx.setTransform(dpi, 0, 0, dpi, 0, 0);
  drawMap();
  paint(phase);
}
function paint(time) {
  ctx.fillStyle = "#232323";
  ctx.fillRect(0, 0, w, h);
  ctx.save();
  ctx.translate(w / 2, h / 2);
  const amp = small ? 0.61 : 1,
    steps = small ? 13.3 : 21.75,
    txt = "AWESOME AGENT TOOLS  ";
  for (let j = 0, r = 26 * amp; r < Math.hypot(w, h) * 0.51; r += steps, j++) {
    const size = small ? 8.3 + 0.012 * r : 9.8 + 0.0185 * r,
      n = Math.round((tau * r) / (size * 0.685));
    let offset =
      0.58 * j +
      2 * sin(78 * j) +
      time * (0.044 + 0.09 * sin(j * 4.25)) +
      0.26 * sin(time * 0.46 + j) +
      mx * 0.32 +
      my * 0.08 * j;
    ctx.globalAlpha = small ? min(1, max(0, (218 + scrollY * 0.65 - r) / 85)) : 1;
    ctx.font = "400 " + size + "px Mono";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const spacing = tau / Math.round((tau * r) / (10.8 * amp));
    ctx.fillStyle = "#eeeeee55";
    for (let a = offset; a < offset + tau - 0.0001; a += spacing)
      ctx.fillRect(r * cos(a), r * sin(a), 0.95, 0.95);
    for (let i = 0; i < n; i++) {
      const a = (-tau * i) / n + offset,
        alpha =
          sin(a * 2 + 0.95 * j - time * 0.23) +
          0.66 * cos(a * 3 - 1.24 * j + time * 0.12) +
          0.26 * sin(0.2 * j + time * 0.45) +
          0.245 * sin(i * 17 + j * 41 + time * 0.93),
        ch = txt[(i + j * 5) % txt.length];
      if (ch === " " || alpha < -0.02) continue;
      let fade = min(1, alpha * 4) * (small ? 0.14 + 0.86 * min(1, scrollY / 300) : 1);
      ctx.fillStyle = "rgba(255,255,255," + fade * min(0.94, 0.68 + r * 0.00082) + ")";
      ctx.save();
      ctx.translate(cos(a) * r, sin(a) * r);
      ctx.rotate(a - PI / 2);
      ctx.fillText(ch, 0, 0);
      ctx.restore();
    }
  }
  ctx.restore();
}
function frame(t) {
  if (
    t - last > 42 &&
    !paused &&
    !document.hidden &&
    !reduced.matches &&
    !panel.open &&
    scrollY < hero.offsetHeight
  ) {
    phase += Math.min(0.075, (t - last) / 1000);
    paint(phase);
    last = t;
  }
  requestAnimationFrame(frame);
}
wheel.onpointermove = (e) => {
  let b = wheel.getBoundingClientRect();
  mx = (e.clientX - b.left) / w - 0.5;
  my = (e.clientY - b.top) / h - 0.5;
};
wheel.onclick = () => {
  paused = !paused;
  wheel.setAttribute("aria-pressed", String(paused));
};
wheel.onkeydown = (e) => {
  if (e.key === "Enter" || e.key === " ") {
    e.preventDefault();
    wheel.click();
  }
};
window.addEventListener("scroll", drawMap, { passive: true });
window.addEventListener("resize", resize);
Promise.all([document.fonts.load("400 16px Mono"), document.fonts.load("500 40px Geist")]).then(() => {
  seal();
  resize();
  requestAnimationFrame(frame);
});
