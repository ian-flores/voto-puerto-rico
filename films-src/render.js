// Run from films-src. The website and the films share one map and one set of chapters.
import { createCanvas, Path2D, GlobalFonts } from "@napi-rs/canvas";
import { existsSync, readFileSync, writeFileSync, renameSync } from "node:fs";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { shareColor } from "../docs/share-scale.js";

const read = (f) => JSON.parse(readFileSync(f));
const data = read("build/data.json"),
  films = read("../docs/films/index.json");
const paths = data.towns.map((d) => new Path2D(d.d));
GlobalFonts.registerFromPath("build/hanken.ttf", "Hanken");
GlobalFonts.registerFromPath("build/fraunces.ttf", "Fraunces");
const W = 1920,
  H = 1080,
  canvas = createCanvas(W, H),
  c = canvas.getContext("2d");
const paper = "#fcfaf6",
  ink = "#242321",
  graphite = "#393733",
  ochre = "#925d1c",
  umber = "#665543",
  muted = "#58554f",
  pale = "#e7e1d7",
  rule = "#cec7bb",
  inactive = "#c9c1b4";
const pct = (x) => x.toFixed(1) + "%",
  clamp = (x) => Math.min(1, Math.max(0, x));
const ease = (x) => 1 - (1 - clamp(x)) ** 3;
const font = (n, w = 600, face = "Hanken") => {
  c.font = w + " " + n + "px " + face;
};
function text(s, x, y, n = 42, col = ink, w = 600, align = "left", face = "Hanken", max = W - x - 60) {
  font(n, w, face);
  c.textAlign = align;
  c.fillStyle = col;
  c.fillText(String(s), x, y, align === "left" ? max : W);
}
const serif = (s, x, y, n, col = ink, max) => text(s, x, y, n, col, 600, "left", "Fraunces", max);
function rect(x, y, w, h, col) {
  c.fillStyle = col;
  c.fillRect(x, y, w, h);
}
function line(x, y, u, v, col = rule, w = 3) {
  c.beginPath();
  c.moveTo(x, y);
  c.lineTo(u, v);
  c.strokeStyle = col;
  c.lineWidth = w;
  c.stroke();
}
function dot(x, y, r, col) {
  c.beginPath();
  c.arc(x, y, r, 0, 2 * Math.PI);
  c.fillStyle = col;
  c.fill();
}
function fade(a, draw) {
  if (a <= 0) return;
  c.save();
  c.globalAlpha *= clamp(a);
  draw();
  c.restore();
}
function flag(x, y, w) {
  c.save();
  c.translate(x, y);
  c.scale(w / 90, w / 90);
  rect(0, 0, 90, 60, "white");
  for (let i of [0, 24, 48]) rect(0, i, 90, 12, "#db382e");
  c.fillStyle = "#154ba3";
  c.fill(new Path2D("M0 0L51 30L0 60Z"));
  c.fillStyle = "white";
  c.fill(new Path2D("M18 19L20.6 26.5L29 26.5L22.3 31.5L25 39L18 34.5L11 39L13.7 31.5L7 26.5L15.4 26.5Z"));
  c.restore();
}
function brand() {
  flag(100, 66, 72);
  serif("Voto PR", 195, 110, 58);
}
const number = (i) => ("0" + i).slice(-2);
function frame(label, index, chapters, t) {
  brand();
  line(490, 65, 490, 114);
  text(label.toUpperCase(), 530, 104, 35, graphite, 750);
  text(chapters[index][1], 1795, 105, 40, ink, 650, "right");
  const end = 1800,
    gap = 12,
    l = (end - 100 + gap) / (chapters.length - 1) - gap;
  chapters.slice(0, -1).forEach(([start], i) => {
    const x = 100 + i * (l + gap);
    rect(x, 158, l, 8, i < index ? graphite : pale);
    if (i === index) rect(x, 158, l * clamp((t - start) / (chapters[i + 1][0] - start)), 8, ochre);
  });
}
function title(s, sub) {
  serif(s, 100, 284, 80, ink, 1720);
  if (sub) text(sub, 103, 353, 43, muted, 500);
}
function stat(n, lines, x = 1260, y = 575, col = graphite, size = 151, max = 550) {
  serif(n, x, y, size, col, max);
  lines.forEach((r, i) => text(r, x + 5, y + 78 + i * 57, 48, ink, 550, "left", "Hanken", max));
}
function map(x, y, width, fill) {
  c.save();
  c.translate(x, y);
  c.scale(width / 220.7, width / 220.7);
  c.translate(-109.5, 277.7);
  paths.forEach((p, i) => {
    c.fillStyle = fill(data.towns[i], i);
    c.fill(p);
    c.lineWidth = 0.29;
    c.strokeStyle = paper;
    c.stroke(p);
  });
  c.restore();
}
function legend(s, x, y, col) {
  dot(x, y - 13, 13, col);
  text(s, x + 30, y, 37, ink, 600);
}
function curve(values, X, Y, progress, col, w) {
  c.beginPath();
  c.moveTo(X(0), Y(values[0]));
  for (let i = 1; i < values.length; i++) {
    const a = clamp(progress * (values.length - 1) - i + 1);
    c.lineTo(X(i - 1 + a), Y(values[i - 1] * (1 - a) + a * values[i]));
    if (a < 1) break;
  }
  c.lineJoin = "round";
  c.lineWidth = w;
  c.strokeStyle = col;
  c.stroke();
}
function trend(t, local = false) {
  const years = Object.keys(data.island),
    vals = Object.values(data.island);
  const X = (i) => 245 + i * 182,
    Y = (v) => 396 + (100 - v) * 7.6;
  const p = local ? 1 : ease((t - 3.3) / 5.6);
  title(
    "Two parties, six elections",
    "New Progressive Party (PNP) and Popular Democratic Party (PPD) combined",
  );
  for (let a = 50; a <= 100; a += 10) {
    line(241, Y(a), 1170, Y(a), rule, 2);
    text(a + "%", 204, Y(a) + 12, 36, muted, 550, "right");
  }
  if (local) {
    data.towns.forEach((d) => curve(d.v, X, Y, p, "#897b694d", 3));
    fade(ease(t / 1.6), () => {
      legend("78 municipalities", 580, 895, "#958976");
      legend("Puerto Rico", 935, 895, graphite);
    });
  }
  curve(vals, X, Y, p, graphite, 12);
  years.forEach((s, i) => {
    text(s, X(i), 835, 40, ink, 650, "center");
    if (i <= p * 5) {
      dot(X(i), Y(vals[i]), 17, paper);
      dot(X(i), Y(vals[i]), 12, graphite);
    }
  });
  if (local) {
    [3, 4].forEach((i, k) => fade(ease((t - k * 4 - 2) / 0.8), () => dot(X(i), Y(vals[i]), 18, ochre)));
    stat(
      "78 of 78",
      ["municipalities saw", "the pair lose share in", "both 2016 and 2020."],
      1260,
      546,
      graphite,
      130,
    );
    return;
  }
  const last = t >= 5.9;
  stat(
    last ? "62.7%" : "97.1%",
    ["of votes for governor", "in " + (last ? "2024" : "2004") + "."],
    1260,
    570,
  );
  if (last) fade(ease(t - 6.1), () => text("Down 34.4 points", 1265, 801, 46, ochre, 750));
}
function rank(t, prior = false) {
  title(
    prior ? "An earlier shift in the rankings" : "The PPD falls to third place",
    prior ? "Counting the two future allies together in 2020" : "Local results for governor in 2024",
  );
  map(85, 426, 1100, (d, i) => (d.out && t > i / 46 ? (prior && d.earlier ? ink : ochre) : inactive));
  if (prior) {
    legend("Already third in 2020", 115, 857, ink);
    legend("Third only in 2024", 590, 857, ochre);
    stat(
      "14 of 46",
      ["would already have", "ranked the PPD third", "four years earlier."],
      1255,
      546,
      ink,
      130,
    );
  } else {
    legend("PPD outside the top two", 118, 854, ochre);
    legend("PPD in the top two", 650, 854, inactive);
    stat("46 of 78", ["municipalities, with", "72% of all valid votes."], 1260, 565, ochre, 128);
  }
}
function stable(t, share) {
  title("Which places can we follow?", "Voting units with stable boundaries in Puerto Rico, 2012–2024");
  for (let i = 0; i < 1291; i++) {
    dot(
      112 + (i % 58) * 18.7,
      427 + Math.floor(i / 58) * 18.5,
      7.2,
      i < 182 * ease(t / 2) ? graphite : inactive,
    );
  }
  legend("Stable unit", 115, 907, graphite);
  legend("Excluded unit", 470, 907, inactive);
  if (share) stat("11%", ["of ordinary ballots", "were cast in those", "182 voting units."]);
  else stat("182", ["of 1,291 units passed", "the boundary test."]);
}
function share(t, end) {
  const X = (i) => 210 + i * 294,
    Y = (v) => 782 - v * 9.4;
  title("The gap grows over time", "Independence Party share of ordinary ballots");
  for (let value = 0; value <= 40; value += 10) {
    line(206, Y(value), 1130, Y(value), rule, 2);
    text(value + "%", 174, Y(value) + 12, 35, muted, 550, "right");
  }
  const p = end ? ease((t + 0.1) / 3) : 0;
  [0, 1].forEach((i) => {
    const col = i ? graphite : ochre,
      values = data.shares.map((d) => d[i]);
    curve(values, X, Y, p, col, 10);
    values.forEach((v, k) => {
      if (k <= 3 * p) dot(X(k), Y(v), 11, col);
    });
  });
  [2012, 2016, 2020, 2024].forEach((y, i) => text(y, X(i), 836, 38, ink, 600, "center"));
  legend("All ordinary ballots", 210, 903, graphite);
  legend("Stable places", 684, 903, ochre);
  const [low, high] = data.shares[end ? 3 : 0];
  stat((high - low).toFixed(1), ["points short in " + (end ? "2024" : "2012")], 1250, 527, ochre, 142);
  text(pct(high) + "   All ordinary ballots", 1255, 718, 42, graphite, 700);
  text(pct(low) + "   Stable places", 1255, 789, 42, ochre, 700);
}
function scatter(t) {
  title("Places with more graduates", "Juan Dalmau’s share of ordinary votes for governor, 2024");
  const X = (x) => 215 + x * 9.7,
    Y = (y) => 784 - 4.6 * y;
  for (let i = 0; i <= 80; i += 20) {
    line(X(0), Y(i), X(100), Y(i), rule, 2);
    text(i + "%", 175, Y(i) + 12, 36, muted, 550, "right");
  }
  for (let i = 0; i <= 100; i += 25) text(i + "%", X(i), 835, 35, ink, 600, "center");
  text("Adults with a bachelor’s degree or higher", 210, 901, 39, muted);
  data.dots.forEach(([x, y], i) => {
    if (i / data.dots.length < ease(t / 3)) dot(X(x), Y(y), 7, "#39342e65");
  });
  stat(
    "1,285",
    ["voting units. Each dot", "represents one place,", "with many voters."],
    1260,
    556,
    graphite,
    132,
  );
}
function row(name, value, max, Y, col, t, suffix = "%", start = 560, length = 850, label = null) {
  text(name, 100, Y, 46, ink, 620, "left", "Hanken", start - 135);
  rect(start, Y - 42, length, 45, "#e9e3d9");
  rect(start, Y - 42, ((length * value) / max) * ease(t), 45, col);
  fade(ease(t), () => text(label ?? value + suffix, start + length + 42, Y + 2, 56, col, 740));
}
function gap(t, municipal = false) {
  title("What would a tie require?", "Minimum average difference in Dalmau support under equal turnout");
  row("Within voting units", 5.42, 6, 520, graphite, municipal ? 1 : t / 1.6, "", 655, 815, "5.4 pts");
  if (municipal) row("Within municipalities", 2.6, 6, 655, umber, t / 1.6, "", 655, 815, "2.6 pts");
  text(
    "Graduates and other voters could tie overall, even while differing locally.",
    100,
    815,
    47,
    muted,
    500,
  );
}
function overview(t) {
  if (t < 11.9) trend(t);
  else if (t < 19.23) {
    title("Twenty years of elections", "Combined PNP and PPD share of the vote for governor in 2024");
    const swatches = [54, 65, 75, 88].map(shareColor);
    map(85, 418, 1140, (d) => swatches[d.v[5] < 60 ? 0 : d.v[5] < 70 ? 1 : d.v[5] < 80 ? 2 : 3]);
    stat("6 elections", ["78 municipalities", "3 research papers"], 1270, 566, graphite, 112);
    ["Under 60%", "60–70%", "70–80%", "80% or more"].forEach((s, i) =>
      legend(s, 125 + i * 296, 874, swatches[i]),
    );
  } else if (t < 30.6) trend(t - 19.23, true);
  else if (t < 45.33) rank(t - 30.6, t >= 35.77);
  else if (t < 51.2) stable(t - 45.33, false);
  else if (t < 64.9) share(t - 56.53, t >= 56.53);
  else if (t < 77.1) scatter(t - 64.9);
  else if (t < 82.1) equal();
  else gap(t - 82.1);
}
function equal() {
  title(
    "A gap without local differences",
    "Suppose both groups turn out and vote alike within each voting unit.",
  );
  stat("+5.0", ["percentage points"], 105, 635, graphite, 190);
  serif("Dalmau would still do better", 736, 528, 68);
  serif("among graduates overall.", 736, 612, 68);
  text("More graduates live in places where he did well.", 738, 741, 47, muted, 500);
}
function comparison(t) {
  title("The 2024 alliance", "Share of the vote for governor, counting PIP and MVC together in both years");
  const X = (v) => 660 + v * 21;
  for (let j = 0; j <= 40; j += 10) {
    line(X(j), 417, X(j), 795, rule, 2);
    text(j + "%", X(j), 858, 37, muted, 580, "center");
  }
  [
    ["New Progressive", 33.16, 41.22, graphite, 7.63],
    ["PIP and MVC", 27.464, 30.852, graphite, 0],
    ["Popular Democratic", 31.67, 21.444, graphite, 10.42],
  ].forEach(([s, v, z, col, delay], i) => {
    const y = 481 + i * 137;
    text(s, 100, y + 17, 48, ink);
    const p = ease((t - delay) / 1.3),
      x = X(v + p * (z - v));
    line(X(v), y, x, y, col, 10);
    dot(X(v), y, 21, col);
    dot(X(v), y, 12, paper);
    fade(p, () => {
      dot(x, y, 23, col);
      text(
        (z > v ? "+" : "−") + Math.abs(z - v).toFixed(1) + " pts",
        Math.max(X(v), x) + 42,
        y + 14,
        43,
        col,
        750,
      );
    });
  });
  dot(126, 859, 17, ink);
  dot(126, 859, 9, paper);
  text("2020", 164, 873, 40);
  legend("2024", 350, 872, ink);
}
function paper1(t) {
  if (t < 11.6) return trend(t);
  if (t < 28.63) return trend(t - 11.6, true);
  if (t < 45.2) return rank(t - 28.63);
  if (t < 53.53) {
    title("Two parties backed Dalmau in 2024", "Four years earlier, their candidates ran separately.");
    [
      "New Progressive Party",
      "Popular Democratic Party",
      "Independence Party",
      "Citizens’ Victory Movement",
    ].forEach((s, i) => {
      row(
        s,
        [33.2, 31.7, 13.5, 13.9][i],
        35,
        481 + 107 * i,
        graphite,
        (t - 45.2 - i * 0.22) / 1.8,
        "%",
        779,
        763,
      );
    });
    text("Share of all valid votes in 2020", 775, 906, 40, muted);
  } else if (t < 61.37) rank(t - 53.53, true);
  else if (t < 79.9) comparison(t - 61.37);
  else if (t < 95.93) {
    title("Two ways to read San Juan", "Combined share of the vote for governor");
    text("2020", 802, 436, 44, muted, 700, "center");
    text("2024", 1460, 436, 44, muted, 700, "center");
    [
      ["PNP and PPD", 57, 50, ochre, 82.58],
      ["Top two candidates", 57, 82, graphite, 86.52],
      ["Allies counted together¹", 70, 82, umber, 90.3],
    ].forEach(([label, a, b, col, s], i) => {
      const y = 533 + i * 127;
      if (i === 2 && t < s) return;
      text(label, 100, y, 47, ink, 600, "left", "Hanken", 590);
      serif(a + "%", 724, y, 68, col);
      const p = ease((t - s) / 1.5);
      line(933, y - 24, 1307, y - 24, pale, 9);
      line(933, y - 24, 933 + p * 374, y - 24, col, 9);
      fade(p, () => serif(b + "%", 1373, y, 68, col));
    });
    if (t >= 90.3) text("¹ The top two after pooling PIP and MVC votes.", 100, 889, 38, muted);
  } else if (t < 107.7) {
    const high = t >= 101.7;
    title(
      "The leading pair gained ground",
      "Where the PNP and PPD lost share as the two leading candidates gained, 2020–2024",
    );
    map(90, 410, 1100, (d) => (Math.min(d.fall, d.rise) > (high ? 0.5 : 0) ? graphite : inactive));
    legend(high ? "Both changes exceeded half a point" : "Changes of any size", 120, 855, graphite);
    stat(high ? "22" : "29", ["municipalities, with", (high ? "46%" : "56%") + " of valid votes."]);
  } else {
    title("When did the change happen?");
    [
      "The PNP and PPD begin a sustained decline.",
      "The future allies together pass one of them in 20 towns.",
      "The official top two change in 46 municipalities.",
    ].forEach((s, i) => {
      fade(ease((t - [107.7, 114.9, 121.2][i]) / 0.9), () => {
        const y = 458 + i * 154;
        serif(2016 + i * 4, 102, y, 87, graphite);
        dot(426, y - 24, 16, ochre);
        text(s, 492, y - 6, 51, ink, 550);
        line(102, y + 52, 1790, y + 52, rule, 2);
      });
    });
    if (t > 124.53) text("The results cannot trace individual voters.", 103, 900, 42, muted);
  }
}
function boundaries(t) {
  title("What if the boundary moves?", "An invented example with the same voters in both elections");
  const p = ease((t - 5.7) / 2.6);
  // With a vertical split the left half has 44 supporters. With a horizontal
  // split the upper half has 60. Neither the dots nor their votes move.
  const count = [30, 30, 14, 30];
  for (let i = 0; i < 192; i++) {
    const x = i % 16,
      y = Math.floor(i / 16),
      n = (x % 8) + 8 * (y % 6),
      q = (x >= 8 ? 1 : 0) + (y >= 6 ? 2 : 0);
    dot(624 + x * 43, 407 + y * 36, 13, (n * 19 + 7 * q) % 48 < count[q] ? graphite : inactive);
  }
  const dx = 365 * Math.sin((p * Math.PI) / 2),
    dy = 228 * Math.cos((p * Math.PI) / 2);
  line(946 - dx, 605 + dy, 946 + dx, 605 - dy, ochre, 8);
  if (p === 0 || p === 1) {
    stat(p ? "63%" : "46%", [p ? "Upper area" : "Left area"], 113, 610, ink, 120, 410);
    stat(p ? "46%" : "63%", [p ? "Lower area" : "Right area"], 1434, 610, ink, 120, 370);
  }
  legend("For the party", 585, 903, graphite);
  legend("Other votes", 1024, 903, inactive);
}
function spread(t) {
  title(
    "Support spreads out across the island",
    "Independence Party vote share in each of the 78 municipalities",
  );
  const p = ease((t - 81.63) / 3.2);
  const X = (n) => 150 + n * 20.5;
  for (let i = 0; i <= 50; i += 10) {
    line(X(i), 417, X(i), 769, rule, 2);
    text(i + "%", X(i), 822, 36, muted, 600, "center");
  }
  data.spread[2012].forEach((a, i) => {
    dot(X(a + p * (data.spread[2024][i] - a)), 435 + ((i * 43) % 78) * 4.05, 11, "#443e36cf");
  });
  if (p > 0) stat("2024", ["34 points separated", "the strongest and", "weakest places."]);
  else stat("2012", ["Municipal shares", "were all below 5%."]);
}
function states(t, after) {
  title(
    "How close is the estimated swing?",
    "Error in the change in Democratic vote share, 2016–2020, in percentage points",
  );
  const X = (a) => 700 + 350 * a;
  for (let j = -1.5; j <= 1.5; j += 0.5) {
    line(X(j), 417, X(j), 774, j === 0 ? ink : rule, 2);
    text((j > 0 ? "+" : "") + j, X(j), 829, 36, ink, 580, "center");
  }
  data.states.forEach(([state, v, a], i) => {
    const y = 433 + ((i * 23) % 49) * 6.8;
    const p = after ? ease((t - 123.47) / 2) : 0;
    dot(X(v + (a - v) * p), y, 12, state === "NY" ? ochre : graphite);
  });
  legend("New York", 172, 907, ochre);
  legend("47 other states and Washington, DC", 494, 907, graphite);
  if (after)
    stat(
      "0.07",
      ["points on average", "after reweighting.", "13 errors grew."],
      1308,
      533,
      graphite,
      136,
      495,
    );
  else stat("0.14", ["points on average", "in either direction."], 1308, 554, graphite, 136, 495);
}
function paper2(t) {
  if (t < 16.6) return boundaries(t);
  if (t < 32.3) return stable(t - 16.6, t >= 25.5);
  if (t < 51.03) return share(t - 38.5, t >= 38.5);
  if (t < 64.03) {
    title("San Juan counts too little", "San Juan’s share of Puerto Rico’s ordinary votes in 2024");
    row("All voting units", 10, 12, 501, graphite, t - 51.03);
    row("Stable units only", 3, 12, 645, ochre, t - 55.25);
    fade(ease(t - 59.3), () =>
      text("Across the island, unequal weights explain 4.5 points of the 6.3-point gap.", 100, 808, 47, ink),
    );
  } else if (t < 72.27) {
    title("The test changes the result", "Shortfall in percentage points by required boundary overlap");
    data.cuts.forEach(([cut, n, mix, gap], i) => {
      const y = 442 + i * 75,
        p = ease((t - 64.03 - i * 0.18) / 1.25);
      text(+(cut * 100).toFixed(1) + "%", 100, y, 42);
      text(n + " units", 335, y, 40, muted, 550);
      rect(590, y - 36, -gap * 92 * p, 36, inactive);
      rect(590, y - 36, -mix * 92 * p, 36, graphite);
      fade(p, () => text((-gap).toFixed(1), 624 - gap * 92, y, 42, ink, 700));
    });
    legend("Unequal municipal weights", 591, 912, graphite);
    legend("Remaining gap", 1229, 912, inactive);
  } else if (t < 91.63) spread(t);
  else if (t < 103.47) states(t, false);
  else if (t < 112.13) {
    title("New York City is underrepresented", "Share of the statewide vote cast in New York City");
    row("Full count", 35, 40, 531, graphite, t - 103.47);
    row("Matched precincts", 20, 40, 694, ochre, t - 108);
  } else if (t < 123.47) {
    title("The city and the rest of New York", "Change in Democratic share of the two-party vote, 2016–2020");
    line(1240, 394, 1240, 860, ink, 4);
    ["New York City", "Rest of the state", "Matched precincts", "Full count"].forEach((s, i) => {
      const v = [-4.4, 2.6, 1.01, -0.05][i],
        y = 478 + i * 111;
      const col = graphite;
      fade(ease(t - [112.13, 114.25, 117, 120.5][i]), () => {
        text(s, 100, y, 49);
        rect(1240, y - 46, 99 * v, 48, col);
        text(
          (v > 0 ? "+" : "−") + Math.abs(v) + " pts",
          1240 + 99 * v + Math.sign(v) * 30,
          y,
          46,
          col,
          700,
          v > 0 ? "left" : "right",
        );
      });
    });
  } else if (t < 134) states(t, true);
  else {
    title(
      "A check on the choice of places",
      "Independence Party vote share using complete municipal returns, Puerto Rico, 2024",
    );
    row("Stable places’ weights", 29.5, 40, 507, ochre, t - 134, "%", 641, 829);
    row("True weights", 34.5, 40, 639, graphite, t - 135, "%", 641, 829);
    text(
      t < 145.8
        ? "The same local results yield a five-point difference in party share."
        : "Even a match could hide differences within municipalities.",
      100,
      804,
      49,
      ink,
    );
  }
}
function imaginary(t) {
  const both = t >= 26.5;
  title(
    both ? "Put the two places together" : "Two places, two levels of support",
    "Invented example. Each circle represents one voter.",
  );
  const grid = (x, y, n, k) => {
    for (let i = 0; i < n; i++)
      dot(x + (i % 10) * 47, y + Math.floor(i / 10) * 48, 16, i < k ? graphite : inactive);
  };
  ["Graduates", "Everyone else"].forEach((s, i) => {
    const x = both ? 174 + 886 * i : 100;
    text(s, x, both ? 470 : 565 + 179 * i, 48, ink, 650);
    if (both) {
      grid(x + 16, 536, 30 + i * 20, i ? 18 : 14);
      serif(i ? "36%" : "47%", x + 530, 616, 92, graphite);
      text(i ? "18 of 50" : "14 of 30", x + 533, 690, 41, muted);
    } else {
      text(i ? "Place B  ·  20%" : "Place A  ·  60%", 563 + i * 692, 459, 47, graphite, 700);
    }
  });
  if (!both) {
    grid(581, 536, 20, 12);
    grid(581, 696, 20, 12);
    grid(1271, 536, 10, 2);
    grid(1271, 696, 30, 6);
  }
  legend("Supports the candidate", 175, 907, graphite);
  legend("Other voters", 870, 907, inactive);
}
function paper3(t) {
  if (t < 18.1) return scatter(t);
  if (t < 35.77) return imaginary(t);
  if (t < 47.97) return equal();
  if (t < 60.73) return gap(t - (t >= 56.1 ? 56.1 : 47.97), t >= 56.1);
  if (t >= 111.33) {
    title("What can the returns tell us?");
    serif("Each claim requires a minimum", 103, 495, 93, graphite);
    serif("difference between neighbors.", 103, 613, 93, graphite);
    text("The actual votes of individual graduates remain unknown.", 106, 779, 55, ink, 550);
    return;
  }
  title(
    "How far apart must neighbors be?",
    "Minimum average difference in support for Dalmau, in percentage points",
  );
  const X = (v) => 752 + v * 19;
  if (t >= 86.97) rect(X(7), 392, 38, 453, "#e5cca5");
  [
    "Equal support",
    "Survey, first reading",
    "Survey, second reading",
    "Survey, third reading",
    "Model 1, graduates lower",
    "Model 2, graduates higher",
  ].forEach((s, i) => {
    const v = [5.4, 12.8, 18.1, 28.9, 37.6, 45.1][i],
      y = 444 + 75 * i;
    const p = ease((t - [60.73, 69.53, 73.65, 75.5, 77.6, 82.97][i]) / 1.3);
    const col = [graphite, umber, umber, umber, ochre, ochre][i];
    fade(p, () => {
      text(s, 101, y, 44);
      line(X(0), y - 15, X(v * p), y - 15, col, 11);
      dot(X(v * p), y - 15, 17, col);
      text(v, X(v * p) + 40, y + 2, 48, col, 700);
    });
  });
  if (t >= 86.97)
    legend(
      t < 106.63
        ? "Two US surveys on Trump support, about 7–9 points"
        : "This comparison sets no limit for Puerto Rico.",
      117,
      915,
      "#b9925d",
    );
}
const scenes = [
  [0, 5, 9, 16, 26, 34, 42, 49, 54, 62, 70, 80, 88, 94],
  [9, 22, 38, 52, 58, 74, 94, 99, 106, 127, 130],
  [2, 13, 24, 31, 36, 49, 63, 70, 80, 89, 101, 111, 123, 131, 148, 153],
  [8, 25, 32, 44, 54, 59, 68, 76, 85, 96, 109, 117, 121],
];
const titles = [
  "Puerto Rico’s changing vote",
  "When the leading pair changes",
  "Who gets left off the map?",
  "From places to voters",
];
const breaks = [90.5, 128.75, 151.35, 118.95];
// Two-party share in the 2024 returns. The end card doubles as the overview poster.
function outro(idx) {
  map(1140, 309, 704, (d) => shareColor(d.v[5]));
  line(100, 183, 1810, 183, rule);
  line(100, 183, 340, 183, ochre, 7);
  brand();
  text(idx ? "PAPER 0" + idx : "THREE PAPERS   /   FOUR FILMS", 105, 277, 40, graphite, 700);
  const rows = [
    ["Puerto Rico’s", "changing vote"],
    ["When the leading", "pair changes"],
    ["Who gets left", "off the map?"],
    ["From places", "to voters"],
  ][idx];
  rows.forEach((s, j) => serif(s, 100, 423 + j * 125, 115, ink, 977));
  text("Ian Flores Siaca    /    CC BY 4.0", 105, 674, 42, muted, 600);
}
function draw(idx, f, t) {
  rect(0, 0, W, H, paper);
  if (t >= breaks[idx]) return outro(idx);
  const chapters = [...f.chapters, [f.duration, ""]];
  const i = chapters.findLastIndex(([s]) => t >= s);
  frame(idx ? "Paper " + number(idx) : "Overview", i, chapters, t);
  c.save();
  c.translate(0, 19 * (1 - ease((t - chapters[i][0]) / 0.52)));
  [overview, paper1, paper2, paper3][idx](t);
  c.restore();
}
function poster(i, key) {
  rect(0, 0, W, H, [paper, "#332f2a", "#bda581", "#3e3c38"][i]);
  if (!i) {
    outro(0);
  }
  if (i === 1) {
    map(-183, 164, 2300, (d) => (d.out ? (d.earlier ? "#ce984e" : "#f6ecdb") : "#67635d"));
  }
  if (i === 2) {
    // One mark per voting unit, with the 182 stable units in cream.
    for (let j = 0; j < 1291; j++) {
      dot(58 + (j % 48) * 38.4, 46 + Math.floor(j / 48) * 38, 13, j < 182 ? "#fff9ef" : "#494239");
    }
  }
  if (i === 3) {
    for (const [a, b] of data.dots) dot(a * 31 - 120, 1540 - b * 32, 16, "#f4ebd68a");
    line(-40, 1090, 1970, 70, "#f8cb81", 19);
  }
  const thumb = createCanvas(960, 540);
  thumb.getContext("2d").drawImage(canvas, 0, 0, 960, 540);
  writeFileSync("../docs/films/" + key + ".jpg", thumb.toBuffer("image/jpeg", 91));
}
function proof(i, f, key) {
  const sheet = createCanvas(1440, Math.ceil(scenes[i].length / 3) * 270),
    ctx = sheet.getContext("2d");
  scenes[i].forEach((t, j) => {
    draw(i, f, t);
    ctx.drawImage(canvas, (j % 3) * 480, Math.floor(j / 3) * 270, 480, 270);
  });
  writeFileSync("build/" + key + ".jpg", sheet.toBuffer("image/jpeg", 93));
}
async function render(i, f, key) {
  const out = "../docs/films/" + key + ".mp4",
    audio = "build/" + key + ".m4a",
    tmp = "build/" + key + ".mp4";
  // Copy the selected AAC track bit-for-bit, including on subsequent renders.
  const enc = spawn(
    "ffmpeg",
    [
      "-v",
      "error",
      "-y",
      "-f",
      "rawvideo",
      "-pixel_format",
      "rgba",
      "-video_size",
      "1920x1080",
      "-framerate",
      "30",
      "-i",
      "pipe:0",
      "-i",
      existsSync(audio) ? audio : out,
      "-i",
      "../docs/films/" + key + ".vtt",
      "-i",
      "build/" + key + ".meta",
      "-map",
      "0:v",
      "-map",
      "1:a:0",
      "-map",
      "2:0",
      "-map_metadata",
      "3",
      "-map_chapters",
      "3",
      "-metadata",
      "title=" + titles[i],
      "-metadata:s:s:0",
      "language=eng",
      "-metadata:s:a:0",
      "language=eng",
      "-c:a",
      "copy",
      "-c:s",
      "mov_text",
      "-c:v",
      "libx264",
      "-preset",
      "fast",
      "-crf",
      "20",
      "-pix_fmt",
      "yuv420p",
      "-g",
      "120",
      "-movflags",
      "+faststart",
      tmp,
    ],
    { stdio: ["pipe", "inherit", "inherit"] },
  );
  const exit = once(enc, "close");
  for (let frame = 0; frame < Math.round(f.duration * 30); frame++) {
    draw(i, f, frame / 30);
    if (!enc.stdin.write(canvas.data())) await once(enc.stdin, "drain");
    if (frame % 900 === 0) console.log(key, frame / 30);
  }
  enc.stdin.end();
  if ((await exit)[0] !== 0) throw Error("Encoding failed");
  renameSync(tmp, out);
}
const args = process.argv.slice(2);
for (const [i, [key, film]] of Object.entries(films).entries()) {
  if (args.some((a) => !a.startsWith("--")) && !args.includes(key)) continue;
  proof(i, film, key);
  if (!args.includes("--proof")) {
    poster(i, key);
    await render(i, film, key);
  }
}
