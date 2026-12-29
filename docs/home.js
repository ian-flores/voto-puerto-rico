import { shareColor, shareLegend } from "./share-scale.js";

const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];
const map = $("#map");
const town = $("#town");
const tooltip = $(".tooltip");
const animate = $("#animate");
const radios = $$("[name=year]");

async function json(url) {
  const response = await fetch(url);
  if (!response.ok) throw Error(url + " could not be loaded.");
  return response.json();
}

// The same fixed scale is used in all six elections, including during playback.
$(".scale i").style.background = "linear-gradient(90deg, " + shareLegend + ")";

let timer;
function stop() {
  clearInterval(timer);
  timer = null;
  animate.removeAttribute("data-running");
  animate.setAttribute("aria-label", (animate.title = "Play election timeline"));
  animate.querySelector("use").setAttribute("href", "#play");
}
function buildMap({ island, towns }) {
  const years = Object.keys(island);
  const places = new Map(towns.map((d) => [d.name, d]));
  const municipalities = $("#municipalities");
  const outline = $$("#outline path");
  let year = years.length - 1;
  let hover;
  // Keep the outline above neighboring boundaries without changing hit targets.
  function highlight(place) {
    for (const line of outline) line.setAttribute("d", place?.d ?? "");
  }
  function draw() {
    const name = town.value;
    const values = places.get(name)?.v ?? Object.values(island);
    const delta = values[year] - values[0];
    const chosen = places.get(name);
    municipalities.classList.toggle(
      "light",
      towns.every((d) => d.v[year] > 85),
    );
    for (const d of towns) {
      d.path.style.fill = shareColor(d.v[year]);
    }
    if (hover) show(hover);
    else highlight(chosen);
    $("#where").textContent = (name || "Puerto Rico") + " in " + years[year] + ", combined vote share";
    $("#share").textContent = values[year].toFixed(1) + "%";
    $("#change").hidden = year === 0;
    $("#change").firstChild.data = (delta < 0 ? "−" : "+") + Math.abs(delta).toFixed(1) + " pts ";
    $("#reset").hidden = !name;
    radios[year].checked = true;
    $(".years").style.setProperty("--portion", (100 * year) / (years.length - 1) + "%");
    map.setAttribute(
      "aria-label",
      "PNP and PPD vote share by municipality in " +
        years[year] +
        ". Use the municipality list to choose a place.",
    );
  }
  function show(d) {
    hover = d;
    highlight(d);
    tooltip.textContent = d.name + " · " + d.v[year].toFixed(1) + "%";
    tooltip.hidden = false;
    const box = d.path.getBoundingClientRect();
    const panel = map.getBoundingClientRect();
    const half = tooltip.offsetWidth / 2;
    const center = box.x - panel.x + box.width / 2;
    tooltip.style.left = Math.max(half, Math.min(panel.width - half, center)) + "px";
    tooltip.style.top = box.y - panel.y + "px";
  }
  function hide() {
    hover = null;
    highlight(places.get(town.value));
    tooltip.hidden = true;
  }
  function choose(name) {
    stop();
    hide();
    town.value = name;
    draw();
  }
  for (const d of towns) {
    const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    d.path = path;
    path.setAttribute("d", d.d);
    path.dataset.town = d.name;
    path.addEventListener("click", () => choose(town.value === d.name ? "" : d.name));
    path.addEventListener("pointerenter", (event) => {
      if (event.pointerType === "mouse") show(d);
    });
    path.addEventListener("pointerleave", hide);
    town.add(new Option(d.name, d.name));
    municipalities.append(path);
  }
  radios.forEach(
    (r, i) =>
      (r.onchange = () => {
        stop();
        year = i;
        draw();
      }),
  );
  town.onchange = () => choose(town.value);
  $("#reset").onclick = () => {
    choose("");
    town.focus();
  };
  animate.onclick = () => {
    if (timer) return stop();
    const step = () => {
      year = (year + 1) % years.length;
      draw();
      if (year === years.length - 1) stop();
    };
    animate.setAttribute("data-running", "");
    animate.setAttribute("aria-label", (animate.title = "Pause election timeline"));
    animate.querySelector("use").setAttribute("href", "#pause");
    timer = setInterval(step, 1650);
    if (year === years.length - 1) step();
  };
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) stop();
  });
  $(".years").disabled = town.disabled = animate.disabled = false;
  draw();
}

json("map.json")
  .then(buildMap)
  .catch((error) => {
    console.error(error);
    const message = document.createElement("p");
    message.textContent = "The map couldn’t load. Refresh the page to try again.";
    $(".map-panel").replaceChildren(message);
  });

// The MP4 links remain usable even if chapter metadata fails to load.
const dialog = $("#cinema");
const video = $("video");
const switches = $$(".switch button");
const chapters = $("#chapters");
const transcript = $("#transcript");
let captions = true;
function selectPanel(button) {
  for (const tab of switches) {
    const active = tab === button;
    tab.setAttribute("aria-pressed", String(active));
    document.getElementById(tab.getAttribute("aria-controls")).hidden = !active;
  }
  reveal(transcript.hidden ? chapters : transcript);
}
function reveal(list) {
  const current = list.querySelector("[aria-current]");
  if (!current) return;
  const relative = current.getBoundingClientRect().top - list.getBoundingClientRect().top;
  if (relative < 0 || relative + current.offsetHeight > list.clientHeight) list.scrollTop += relative;
}
function markTime() {
  for (const list of [chapters, transcript]) {
    const active = [...list.children].findLast((el) => Number(el.dataset.time) <= video.currentTime + 0.02);
    const previous = list.querySelector("[aria-current]");
    if (previous === active) continue;
    previous?.removeAttribute("aria-current");
    active?.setAttribute("aria-current", "true");
    if (!list.hidden && !list.matches(":hover,:focus-within")) reveal(list);
  }
}
function play() {
  video.play().catch((error) => {
    if (error.name === "NotSupportedError") $("#play-error").hidden = false;
  });
}
function cue(time, label) {
  const item = document.createElement("button");
  const stamp = document.createElement("time");
  stamp.textContent = Math.floor(time / 60) + ":" + String(Math.floor(time % 60)).padStart(2, "0");
  stamp.dateTime = "PT" + time + "S";
  item.dataset.time = time;
  item.append(stamp, document.createTextNode(label));
  item.onclick = () => {
    video.currentTime = time;
    play();
  };
  return item;
}
function openFilm(link, details) {
  stop();
  const film = link.dataset.film;
  const track = document.createElement("track");
  track.kind = "captions";
  track.srclang = "en";
  track.label = "English";
  track.src = "films/" + film + ".vtt";
  track.default = captions;
  $("#film-title").textContent = link.dataset.title;
  $("#save-film").href = link.href;
  $("#save-film").download = film + ".mp4";
  $("#save-vtt").href = track.src;
  $("#save-vtt").download = film + ".vtt";
  $("#film-paper").hidden = film === "overview";
  $("#film-paper").href = "reader.html?paper=" + film.slice(-1);
  $("#play-error").hidden = true;
  chapters.replaceChildren(...details.chapters.map(([time, label]) => cue(time, label)));
  transcript.textContent = "Loading transcript…";
  selectPanel(switches[0]);
  chapters.scrollTop = 0;
  track.onload = () => {
    if (!track.isConnected) return;
    transcript.replaceChildren(...Array.from(track.track.cues, (part) => cue(part.startTime, part.text)));
    markTime();
  };
  track.onerror = () => {
    transcript.textContent = "Transcript unavailable.";
  };
  video.replaceChildren(track);
  video.poster = "films/" + film + ".jpg";
  video.src = link.href;
  track.track.mode = captions ? "showing" : "hidden";
  dialog.showModal();
  markTime();
  play();
}
switches.forEach((button) => (button.onclick = () => selectPanel(button)));
video.addEventListener("timeupdate", markTime);
new ResizeObserver(() => {
  if (dialog.open) reveal(transcript.hidden ? chapters : transcript);
}).observe(dialog);
video.addEventListener("error", () => {
  if (dialog.open) $("#play-error").hidden = false;
});
dialog.addEventListener("click", (event) => {
  if (event.target !== dialog) return;
  const bounds = dialog.getBoundingClientRect();
  if (
    event.clientX < bounds.left ||
    event.clientX > bounds.right ||
    event.clientY < bounds.top ||
    event.clientY > bounds.bottom
  )
    dialog.close();
});
dialog.addEventListener("close", () => {
  const track = video.querySelector("track");
  if (track) captions = track.track.mode === "showing";
  video.pause();
  video.removeAttribute("src");
  video.removeAttribute("poster");
  video.replaceChildren();
  video.load();
});
json("films/index.json")
  .then((films) => {
    for (const link of $$("[data-film]")) {
      link.setAttribute("aria-haspopup", "dialog");
      link.addEventListener("click", (event) => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || !films[link.dataset.film])
          return;
        event.preventDefault();
        openFilm(link, films[link.dataset.film]);
      });
    }
  })
  .catch(console.error);
