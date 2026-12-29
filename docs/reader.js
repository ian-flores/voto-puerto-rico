import * as pdfjs from "./pdfjs/pdf.min.mjs";
pdfjs.GlobalWorkerOptions.workerSrc = new URL("./pdfjs/pdf.worker.min.mjs", import.meta.url).href;
const papers = await (await fetch("papers.json")).json();
const q = new URLSearchParams(location.search),
  $ = (s) => document.querySelector(s);
const paper = papers.find((p) => String(p.id) === q.get("paper")) || papers[0];
const kind = q.get("doc") === "appendix" ? "appendix" : "article",
  file = `papers/paper-${paper.id}-${kind}.pdf`;
document.title = (kind === "appendix" ? "Appendix to " : "") + paper.title;
$("#title").textContent = document.title;
$("#save").href = file;
$(".return").href = "./#paper-" + paper.id;
const bar = $(".bar");
new ResizeObserver(() => {
  document.body.style.setProperty("--bar-height", bar.offsetHeight + "px");
}).observe(bar);
for (const k of ["article", "appendix"]) {
  const a = $("#" + k);
  a.href = `reader.html?paper=${paper.id}&doc=${k}`;
  if (k === kind) a.setAttribute("aria-current", "page");
}
const box = $("#pages"),
  num = $("#num"),
  views = [];
let pdf,
  zoom = 1,
  current = 1,
  seen,
  revision = 0;
async function paint(v) {
  if (v.done === revision || v.busy) return;
  v.busy = true;
  const z = revision;
  try {
    const page = await pdf.getPage(v.n),
      view = page.getViewport({ scale: v.scale }),
      ratio = Math.min(devicePixelRatio || 1, 2);
    const canvas = document.createElement("canvas");
    canvas.width = Math.floor(view.width * ratio);
    canvas.height = Math.floor(view.height * ratio);
    canvas.setAttribute("aria-hidden", "true");
    await page.render({ canvas, viewport: view, transform: [ratio, 0, 0, ratio, 0, 0] }).promise;
    const text = document.createElement("div");
    text.className = "textLayer";
    v.el.style.setProperty("--total-scale-factor", v.scale);
    await new pdfjs.TextLayer({
      textContentSource: page.streamTextContent(),
      container: text,
      viewport: view,
    }).render();
    if (z === revision) {
      v.el.replaceChildren(canvas, text);
      v.done = z;
    }
  } finally {
    v.busy = false;
    if (z !== revision && v.near) paint(v);
  }
}
function layout() {
  revision += 1;
  const width = Math.min(box.clientWidth - 16, 860) * zoom;
  for (const v of views) {
    v.scale = width / v.w;
    v.done = 0;
    v.el.style.width = width + "px";
    v.el.style.height = v.h * v.scale + "px";
  }
  views.filter((v) => v.near).forEach(paint);
  $("#out").disabled = zoom <= 0.6;
  $("#in").disabled = zoom >= 2.4;
}
function go(n, smooth) {
  n = Math.min(views.length, Math.max(1, Math.round(n) || 1));
  views[n - 1].el.scrollIntoView({
    behavior: smooth && !matchMedia("(prefers-reduced-motion:reduce)").matches ? "smooth" : "auto",
  });
  mark(n);
}
function mark(n) {
  current = n;
  if (document.activeElement !== num) num.value = n;
  $("#prev").disabled = n === 1;
  $("#next").disabled = n === views.length;
}
function rescale(z) {
  const n = current;
  zoom = Math.round(Math.min(2.4, Math.max(0.6, z)) * 10) / 10;
  layout();
  go(n);
}
try {
  pdf = await pdfjs.getDocument({ url: file }).promise;
  for (let n = 1; n <= pdf.numPages; n++) {
    const { width: w, height: h } = (await pdf.getPage(n)).getViewport({ scale: 1 }),
      el = document.createElement("section");
    el.className = "page";
    el.setAttribute("aria-label", `Page ${n}`);
    views.push({ n, w, h, el });
  }
  $("#msg").remove();
  box.append(...views.map((v) => v.el));
  $("#count").textContent = pdf.numPages;
  num.max = pdf.numPages;
  layout();
  seen = new IntersectionObserver(
    (es) =>
      es.forEach((e) => {
        const v = views.find((v) => v.el === e.target);
        v.near = e.isIntersecting;
        if (v.near) paint(v);
      }),
    { rootMargin: "900px 0px" },
  );
  views.forEach((v) => seen.observe(v.el));
  addEventListener(
    "scroll",
    () => {
      const mid = innerHeight * 0.4;
      const v = views.find((v) => v.el.getBoundingClientRect().bottom > mid);
      if (v) mark(v.n);
    },
    { passive: true },
  );
  let wide = innerWidth,
    timer;
  addEventListener("resize", () => {
    if (innerWidth === wide) return;
    wide = innerWidth;
    clearTimeout(timer);
    timer = setTimeout(() => rescale(zoom), 150);
  });
  $("#prev").onclick = () => go(current - 1, true);
  $("#next").onclick = () => go(current + 1, true);
  num.onchange = () => {
    const n = num.valueAsNumber;
    num.blur();
    go(n, true);
  };
  $("#in").onclick = () => rescale(zoom + 0.2);
  $("#out").onclick = () => rescale(zoom - 0.2);
  mark(1);
  const start = +(location.hash.match(/^#page=(\d+)$/) || [])[1];
  if (start) go(start);
} catch (e) {
  console.error(e);
  $("#msg")?.replaceChildren(
    "The reader could not open this paper. ",
    Object.assign(document.createElement("a"), { href: file, textContent: "Open the PDF directly" }),
  );
}
