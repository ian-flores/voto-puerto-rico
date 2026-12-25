const {island, towns} = await (await fetch("map.json")).json();
const NS = "http://www.w3.org/2000/svg", years = Object.keys(island);
const $ = s => document.querySelector(s), svg = $("#map"), pick = $("#town");
const stops = [[100, 233, 220, 192], [70, 221, 106, 69], [50, 138, 47, 18]];
let year = "2024", town = "";
function colour(v) {
  const [a, b] = v >= 70 ? stops.slice(0, 2) : stops.slice(1);
  const t = Math.min(1, Math.max(0, (a[0] - v) / (a[0] - b[0])));
  return `rgb(${[1, 2, 3].map(i => Math.round(a[i] + (b[i] - a[i]) * t))})`;
}
const paths = towns.map(d => {
  const p = document.createElementNS(NS, "path"), title = document.createElementNS(NS, "title");
  p.setAttribute("d", d.d); title.textContent = d.name; p.append(title); svg.append(p);
  p.onclick = () => { town = town === d.name ? "" : d.name; pick.value = town; draw(); };
  pick.add(new Option(d.name, d.name));
  return p;
});
function draw() {
  const i = years.indexOf(year);
  towns.forEach((d, k) => { paths[k].style.fill = colour(d.v[i]); paths[k].classList.toggle("on", d.name === town); });
  const chosen = paths[towns.findIndex(d => d.name === town)];
  if (chosen) svg.append(chosen);
  const v = town ? towns.find(d => d.name === town).v[i] : island[year];
  $("#share").textContent = v.toFixed(1) + "%";
  $("#where").textContent = `of the ${year} vote for governor in ${town || "Puerto Rico"} went to the PNP and PPD together.`;
}
document.querySelectorAll("[name=year]").forEach(r => { r.checked = r.value === year; r.onchange = () => { year = r.value; draw(); }; });
pick.onchange = () => { town = pick.value; draw(); };
draw();
document.querySelectorAll("button.film").forEach(b => b.onclick = () => {
  document.querySelectorAll("video").forEach(v => v.pause());
  const box = document.createElement("div"), v = document.createElement("video");
  box.className = "film";
  Object.assign(v, {src: b.dataset.src, controls: true, playsInline: true, autoplay: true, poster: b.querySelector("img").src});
  v.setAttribute("aria-label", b.getAttribute("aria-label").replace("Play ", ""));
  box.append(v); b.replaceWith(box); v.focus();
});
