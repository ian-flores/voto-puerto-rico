import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { once } from "node:events";
import httpServer from "http-server";
import { chromium } from "playwright";
import { AxeBuilder } from "@axe-core/playwright";
import { shareColor, shareLegend } from "../docs/share-scale.js";

const json = (name) => JSON.parse(readFileSync("docs/" + name));
const { island, towns } = json("map.json");
const films = json("films/index.json");
const live = process.argv.includes("--live");
let app;
let base = "https://ian-flores.github.io/voto-puerto-rico/";
if (!live) {
  app = httpServer.createServer({ root: "docs", cache: -1 });
  app.listen(0, "127.0.0.1");
  await once(app.server, "listening");
  base = "http://127.0.0.1:" + app.server.address().port + "/";
}
const errors = [];
let browser;
try {
  browser = await chromium.launch({ channel: process.env.BROWSER_CHANNEL || "chrome" });
  const context = await browser.newContext({
    viewport: { width: 1360, height: 880 },
    reducedMotion: "reduce",
    hasTouch: true,
  });
  const page = await context.newPage();
  page.setDefaultTimeout(live ? 22000 : 10000);
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("response", (r) => {
    if (r.status() >= 400) errors.push(r.status() + " " + r.url());
  });
  const $ = (s) => page.locator(s);
  const click = (s) => $(s).click();
  async function audit(name) {
    const { violations } = await new AxeBuilder({ page }).analyze();
    assert.deepEqual(
      violations.map((v) => [v.id, v.nodes[0].target, v.nodes[0].failureSummary]),
      [],
    );
    console.log("PASS  axe, " + name);
  }
  assert.equal((await page.goto(base)).status(), 200);
  console.log("PASS  HTTP 200 " + base);
  await $("#municipalities path").first().waitFor();
  await page.evaluate(() => document.fonts.ready);
  assert.equal(await $("#municipalities path").count(), 78);
  assert.equal(await $("#town option").count(), 79);
  await audit("homepage");
  await click(".explore");
  assert.equal(page.url(), base + "#papers");
  await click("nav a[href='#elections']");
  assert.equal(page.url(), base + "#elections");
  await click(".terms");
  assert(await $("#parties").isVisible());
  await page.keyboard.press("Escape");
  for (const name of ["San Juan", "Ponce"]) {
    const path = $('[data-town="' + name + '"]');
    await path.hover();
    assert((await $(".tooltip").innerText()).includes(name));
    await path.click();
    assert.equal(await $("#town").inputValue(), name);
    const shape = await path.getAttribute("d");
    assert.deepEqual(
      await $("#outline path").evaluateAll((lines) => lines.map((line) => line.getAttribute("d"))),
      [shape, shape],
    );
  }
  await click("#reset");
  assert.equal(await $("#outline path").first().getAttribute("d"), "");
  // A higher combined share always produces a lighter neutral tone, across years.
  let previous = -1;
  for (let share = 50; share <= 100; share++) {
    const [r, g, b] = shareColor(share).match(/\d+/g).map(Number);
    assert(r >= g && g >= b && r - b < 50, "Expected a neutral swatch at " + share);
    assert(r + g + b > previous, "Scale reversed at " + share);
    previous = r + g + b;
  }
  const legend = await $(".scale i").evaluate((e) => getComputedStyle(e).backgroundImage);
  assert.equal(
    legend.replaceAll(" ", ""),
    ("linear-gradient(90deg," + shareLegend + ")").replaceAll(" ", ""),
  );
  for (const [year, expected] of Object.entries(island)) {
    await click('[value="' + year + '"]');
    assert.equal(await $("#share").innerText(), expected.toFixed(1) + "%");
    const yearIndex = Object.keys(island).indexOf(year);
    const fills = await $("#municipalities path").evaluateAll((paths) =>
      paths.map((p) => [p.dataset.town, getComputedStyle(p).fill.replaceAll(" ", "")]),
    );
    assert.deepEqual(
      fills,
      towns.map((town) => [town.name, shareColor(town.v[yearIndex])]),
    );
  }
  console.log("PASS  Neutral legend and all 468 municipal map fills");
  await $("#town").selectOption("San Juan");
  assert.equal(await $("#share").innerText(), "50.5%");
  await page.keyboard.press("Tab");
  await $("input:checked").focus();
  await page.keyboard.press("ArrowLeft");
  assert.equal(await $("#share").innerText(), "57.3%");
  await click("#reset");
  await click('[value="2024"]');
  await click("#animate");
  assert.equal(await $("input:checked").inputValue(), "2004");
  await $('input[value="2008"]:checked').waitFor({ state: "attached" });
  await click("#animate");
  assert.equal(await $("#animate").getAttribute("data-running"), null);
  assert.equal(await $("#share").innerText(), "94.5%");
  // Check all 468 local results against the research file, not just the labels.
  const actual = await page.evaluate(() => {
    const select = document.querySelector("#town");
    return Array.from(document.querySelectorAll("[name=year]"), (radio) => {
      radio.click();
      return [...select.options].slice(1).map((o) => {
        select.value = o.value;
        select.dispatchEvent(new Event("change"));
        return [o.value, document.querySelector("#share").textContent];
      });
    });
  });
  assert.deepEqual(
    actual,
    Object.keys(island).map((_, i) => towns.map((d) => [d.name, d.v[i].toFixed(1) + "%"])),
  );
  console.log("PASS  468 municipal and 6 island results, map clicks, hover, reset, keyboard and timeline");
  await click("#reset");
  for (const width of [320, 360, 390, 688, 700, 820, 890, 1024, 1280, 1440, 1920]) {
    await page.setViewportSize({ width, height: 844 });
    assert(
      await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
      "Overflow at " + width,
    );
  }
  await page.setViewportSize({ width: 390, height: 844 });
  await $('[data-town="Ponce"]').tap();
  assert.equal(await $("#town").inputValue(), "Ponce");
  await click('nav a[href="#about"]');
  assert(page.url().endsWith("#about"));
  await click('.credits a[href="#top"]');
  console.log("PASS  Touch selection, section navigation and widths from 320 to 1920 px");
  for (const [name, { duration, chapters }] of Object.entries(films)) {
    const title = $('[data-film="' + name + '"]').first();
    const mobile = ["overview", "paper-2"].includes(name);
    await page.setViewportSize(mobile ? { width: 390, height: 844 } : { width: 1360, height: 900 });
    await title.click();
    await page.waitForFunction(() => document.querySelector("video").currentTime > 0.08);
    const v = $("video");
    const [w, h, t] = await v.evaluate((el) => [el.videoWidth, el.videoHeight, el.duration]);
    assert.deepEqual([w, h], [1920, 1080]);
    assert(Math.abs(t - duration) < 0.1, name + " duration");
    assert.equal(await $("#chapters button").count(), chapters.length);
    assert.equal(await $("#save-film").getAttribute("href"), base + "films/" + name + ".mp4");
    const transcript = readFileSync("docs/films/" + name + ".vtt", "utf8");
    await page.waitForFunction(() => document.querySelector("#transcript button"));
    assert.equal(await $("#transcript button").count(), transcript.match(/-->/g).length);
    assert.equal(await v.evaluate((el) => el.controls), !mobile);
    assert.equal(await v.evaluate((el) => el.textTracks[0].mode), mobile ? "hidden" : "showing");
    if (name === "overview") await audit("film viewer");
    for (const [index, [start]] of chapters.entries()) {
      const chapter = $("#chapters button").nth(index);
      await chapter.click();
      await page.waitForFunction((time) => {
        const el = document.querySelector("video");
        return !el.seeking && Math.abs(el.currentTime - time) < 2;
      }, start);
      await page.waitForFunction(
        (i) => document.querySelectorAll("#chapters button")[i].hasAttribute("aria-current"),
        index,
      );
    }
    if (mobile) {
      // The final chapters in both films used to lose chart labels to the caption overlay.
      const checkCaption = () =>
        page.waitForFunction(() => {
          const video = document.querySelector("video");
          const cue = video.textTracks[0].activeCues?.[0];
          const line = document.querySelector("#captions");
          const controls = document.querySelector("#film-controls");
          return (
            !video.controls &&
            cue &&
            line.textContent === cue.text &&
            line.getBoundingClientRect().top >= video.getBoundingClientRect().bottom &&
            controls.getBoundingClientRect().top >= line.getBoundingClientRect().bottom
          );
        });
      await checkCaption();
      await $("#play-film").tap();
      assert(await v.evaluate((el) => el.paused));
      await $("#toggle-captions").tap();
      assert(await $("#captions").isHidden());
      assert.equal(await $("#toggle-captions").getAttribute("aria-pressed"), "false");
      await $("#toggle-captions").tap();
      await checkCaption();
      await $("#mute-film").tap();
      assert(await v.evaluate((el) => el.muted));
      await $("#mute-film").tap();
      await $("#expand-film").tap();
      await page.waitForFunction(() => document.fullscreenElement?.textTracks[0].mode === "showing");
      assert(await $("#captions").isHidden());
      await page.evaluate(() => document.exitFullscreen());
      await checkCaption();
      await $("#seek").press("Home");
      await page.waitForFunction(() => document.querySelector("video").currentTime === 0);
      await $("#play-film").tap();
      await checkCaption();
      console.log("PASS  " + name + " chart clearance, playback controls, CC toggle and full screen");
    }
    await click('[aria-controls="transcript"]');
    const cue = $("#transcript button").nth(2);
    const time = Number(await cue.getAttribute("data-time"));
    await cue.click();
    await page.waitForFunction(
      (start) => Math.abs(document.querySelector("video").currentTime - start) < 2,
      time,
    );
    if (mobile) await click("dialog form button");
    else await page.keyboard.press("Escape");
    await page.waitForFunction(
      () => !document.querySelector("dialog").open && !document.querySelector("video").getAttribute("src"),
    );
    assert(await v.evaluate((el) => el.paused));
    console.log(
      "PASS  " +
        name +
        " played at 1080p, captions, " +
        chapters.length +
        " chapter seeks, transcript seek and close",
    );
  }
  await page.setViewportSize({ width: 1360, height: 900 });
  await click('nav a[href="#papers"]');
  assert.equal(page.url(), base + "#papers");
  for (const i of [1, 2, 3]) {
    const paper = "#paper-" + i;
    await click(paper + " summary");
    assert(await $(paper + " details h4").isVisible());
    assert.equal(await $(paper + " [download]").getAttribute("href"), "papers/paper-" + i + "-article.pdf");
    await click(paper + " .primary");
    await $(".page canvas").first().waitFor();
    await $("#title")
      .filter({ hasText: json("papers.json")[i - 1].title })
      .waitFor({ state: "attached" });
    assert(Number(await $("#count").innerText()) > 2);
    if (i === 1) await audit("paper reader");
    await click("#next");
    await page.waitForFunction(() => document.querySelector("#num").value === "2");
    await click("#prev");
    await page.waitForFunction(() => document.querySelector("#num").value === "1");
    const width = await $(".page")
      .first()
      .evaluate((el) => el.clientWidth);
    await click("#in");
    assert(
      (await $(".page")
        .first()
        .evaluate((el) => el.clientWidth)) > width,
    );
    await click("#out");
    await click("#appendix");
    await $(".page canvas").first().waitFor();
    assert.equal(await $("#save").getAttribute("href"), "papers/paper-" + i + "-appendix.pdf");
    assert.equal(await $("#appendix").getAttribute("aria-current"), "page");
    await click(".return");
    await $(paper).waitFor();
    assert.equal(page.url(), base + paper);
    if (i === 1) await page.setViewportSize({ width: 360, height: 800 });
  }
  console.log("PASS  All articles, appendices, abstracts, zoom, paging, PDF links and return navigation");
  // Simulate network failures inside this browser after checking the unmodified site.
  const paper = "papers/paper-1-article.pdf";
  let attempts = 0;
  await page.route("**/papers.json", (route) => route.abort());
  await page.route(base + paper, (route) => (++attempts === 1 ? route.abort("timedout") : route.continue()));
  await page.goto(base + "reader.html?paper=1#page=7");
  await $('[aria-label="Page 7"] canvas').waitFor();
  await $('[aria-label="Page 7"] .textLayer span').first().waitFor({ state: "attached" });
  assert.equal(attempts, 2);
  assert.equal(await $("#num").inputValue(), "7");
  assert.equal(await $("#save").getAttribute("href"), paper);
  await page.unrouteAll();
  await page.route(base + paper, (route) => route.abort("timedout"));
  await page.reload();
  await $("#retry").waitFor();
  assert.equal(await $("#direct").getAttribute("href"), paper + "#page=7");
  await page.unrouteAll();
  await click("#retry");
  await $('[aria-label="Page 7"] canvas').waitFor();
  console.log("PASS  Missing titles, PDF retry, direct link and manual recovery at page 7");
  assert.deepEqual(errors, []);
  console.log("PASS  No browser exceptions or failed HTTP responses");
} finally {
  await browser?.close();
  app?.close();
}
