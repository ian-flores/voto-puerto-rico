const q = new URLSearchParams(location.search),
  $ = (s) => document.querySelector(s);
const id = /^[123]$/.test(q.get("paper")) ? q.get("paper") : "1";
const kind = q.get("doc") === "appendix" ? "appendix" : "article",
  file = `papers/paper-${id}-${kind}.pdf`;
const requested = Number(location.hash.match(/^#page=(\d+)$/)?.[1]) || 1;
$("#save").href = file;
$("#direct").href = requested > 1 ? file + "#page=" + requested : file;
$(".return").href = "./#paper-" + id;
$("#retry").onclick = () => location.reload();
function title(text) {
  document.title = (kind === "appendix" ? "Appendix to " : "") + text;
  $("#title").textContent = document.title;
}
// A slow or missing title index must never block the paper or download link.
title("Paper " + id);
fetch("papers.json")
  .then((response) => response.json())
  .then((papers) => {
    const paper = papers.find((p) => String(p.id) === id);
    if (paper) title(paper.title);
  })
  .catch(() => {}); // Keep the numbered title while offline.
const bar = $(".bar");
new ResizeObserver(() => {
  document.body.style.setProperty("--bar-height", bar.offsetHeight + "px");
}).observe(bar);
for (const k of ["article", "appendix"]) {
  const a = $("#" + k);
  a.href = `reader.html?paper=${id}&doc=${k}`;
  if (k === kind) a.setAttribute("aria-current", "page");
}
const box = $("#pages"),
  num = $("#num"),
  views = [];
let pdfjs,
  pdf,
  zoom = 1,
  current = 1,
  seen,
  revision = 0;

function offerRetry(message) {
  $("#msg [role=status]").textContent = message;
  $("#retry").hidden = false;
}

// Each PDF is under 700 KB. Fetch the whole file, allowing extra time on a slow connection.
async function readFile() {
  for (const retry of [false, true]) {
    try {
      const response = await fetch(file, {
        signal: AbortSignal.timeout(retry ? 30000 : 6500),
        cache: retry ? "reload" : "default",
      });
      if (!response.ok) throw Error("PDF request failed (" + response.status + ")");
      return await response.arrayBuffer();
    } catch (error) {
      if (retry) throw error;
      $("#msg [role=status]").textContent = "Retrying the paper download…";
    }
  }
}

async function addText(v, page, viewport, version) {
  const layer = document.createElement("div");
  layer.className = "textLayer";
  v.el.style.setProperty("--total-scale-factor", v.scale);
  await new pdfjs.TextLayer({
    textContentSource: page.streamTextContent(),
    container: layer,
    viewport,
  }).render();
  if (version === revision) v.el.append(layer);
}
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
    if (z !== revision) return;
    v.el.replaceChildren(canvas);
    v.done = z;
    addText(v, page, view, z).catch((error) => console.warn("Reader text layer", error));
  } catch (error) {
    if (z === revision) {
      if (!v.el.isConnected) throw error;
      const link = document.createElement("a");
      link.href = file + "#page=" + v.n;
      link.textContent = "Open page " + v.n + " in the PDF";
      v.el.replaceChildren(link);
    }
    console.warn("Reader page " + v.n, error);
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
const slow = setTimeout(() => offerRetry("This paper is taking longer than usual."), 8000);
try {
  const [library, data] = await Promise.all([import("./pdfjs/pdf.min.mjs"), readFile()]);
  pdfjs = library;
  pdfjs.GlobalWorkerOptions.workerSrc = new URL("./pdfjs/pdf.worker.min.mjs", import.meta.url).href;
  pdf = await pdfjs.getDocument({ data }).promise;
  const start = Math.min(requested, pdf.numPages);
  // The papers all use a uniform page size. Render the requested page first.
  const first = await pdf.getPage(start);
  const { width: w, height: h } = first.getViewport({ scale: 1 });
  for (let n = 1; n <= pdf.numPages; n++) {
    const el = document.createElement("section");
    el.className = "page";
    el.setAttribute("aria-label", `Page ${n}`);
    views.push({ n, w, h, el });
  }
  layout();
  await paint(views[start - 1]);
  clearTimeout(slow);
  box.replaceChildren(...views.map((v) => v.el));
  $("#count").textContent = pdf.numPages;
  num.max = pdf.numPages;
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
  mark(start);
  if (start > 1) go(start);
} catch (e) {
  clearTimeout(slow);
  console.error(e);
  if ($("#msg")) offerRetry("The reader could not open this paper.");
}
