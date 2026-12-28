// The home page's moving parts: product and photo carousels, the scroll scene, and what is left without motion or JavaScript.
const { test, expect } = require("@playwright/test");

const state = page => page.evaluate(() => {
  const g = document.getElementById("grid"), pad = parseFloat(getComputedStyle(g).paddingLeft);
  return { x: Math.round(g.scrollLeft), count: document.querySelector('.reel-nav[data-for="grid"] .reel-count').textContent,
    off: Math.min(...[...g.children].map(c => Math.abs(c.offsetLeft - pad - g.scrollLeft)), Math.abs(g.scrollWidth - g.clientWidth - g.scrollLeft)) };
});
const still = async page => { let last = -1; await expect.poll(async () => { const x = (await state(page)).x, same = x === last; last = x; return same; }, { intervals: [150] }).toBe(true); };
async function toProducts(page) {
  await page.goto("");
  await page.evaluate(() => scrollTo({ top: document.getElementById("grid").getBoundingClientRect().top + scrollY - 200, behavior: "instant" }));
  await page.waitForTimeout(1500); // the first cards slide in once
}

test("product carousel: arrows step through all 14 ranges", async ({ page }) => {
  await toProducts(page);
  expect((await state(page)).x).toBe(0);
  const [prev, next] = [0, 1].map(i => page.locator('.reel-nav[data-for="grid"] button').nth(i));
  await expect(prev).toHaveAttribute("aria-disabled", "true");
  for (let i = 0; i < 6 && (await next.getAttribute("aria-disabled")) !== "true"; i++) { await next.click(); await still(page); }
  expect((await state(page)).count).toBe("14 / 14");
  await prev.click(); await still(page);
  expect((await state(page)).off).toBeLessThan(3); // rests on a card
});

test("product carousel: a mouse drag moves it and does not open a product", async ({ page }) => {
  await toProducts(page);
  const url = page.url(), box = await page.locator("#grid").boundingBox();
  await page.mouse.move(900, box.y + 120); await page.mouse.down();
  for (let i = 1; i <= 10; i++) await page.mouse.move(900 - i * 45, box.y + 120);
  await page.mouse.up(); await still(page);
  expect((await state(page)).x).toBeGreaterThan(250);
  expect(page.url()).toBe(url);
  await page.waitForTimeout(500);
  await page.locator("#grid .p").nth(2).locator("h3 a").click();
  await expect(page).toHaveURL(/\/products\/[a-z-]+\/$/);
});

test("product carousel: filters start again at the first match, with its picture", async ({ page }) => {
  await toProducts(page);
  for (const f of ["heavy", "edge", "all"]) {
    await page.locator(`.filters [data-f="${f}"]`).click();
    await expect.poll(async () => (await state(page)).x).toBe(0);
    const blank = await page.evaluate(() => [...document.querySelectorAll("#grid .p:not([hidden])")].filter(c => c.getBoundingClientRect().left < innerWidth && getComputedStyle(c.querySelector("img")).display === "none").length);
    expect(blank, f).toBe(0);
  }
});

test("scroll scene: the steps follow the scroll and the drawing changes", async ({ page }) => {
  await page.goto("");
  const at = async f => { await page.evaluate(async f => { const t = document.getElementById("buildTrack"), h = document.getElementById("buildPin").offsetHeight, r = t.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + f * (r.height - h), behavior: "instant" }); }, f); await page.waitForTimeout(700); };
  await at(0);
  await expect(page.locator("#buildCanvas")).toBeVisible({ timeout: 20_000 });
  const seen = [];
  for (const f of [0.05, 0.25, 0.42, 0.6, 0.95]) {
    await at(f);
    seen.push(await page.evaluate(() => [...document.querySelectorAll("#buildSteps li")].findIndex(l => l.classList.contains("on"))));
  }
  expect(seen).toEqual([0, 1, 2, 3, 4]);
  await expect(page.locator("#buildArt .pins i.show")).toHaveCount(5);
});

test("less motion: still picture, no effect libraries, nothing hidden", async ({ browser }) => {
  const page = await (await browser.newContext({ reducedMotion: "reduce" })).newPage(), got = [];
  page.on("request", r => got.push(r.url()));
  await page.goto("", { waitUntil: "load" });
  await page.waitForTimeout(3000);
  expect(got.filter(u => /vendor|img\/build\/[dp]\//.test(u))).toEqual([]);
  await expect(page.locator("#buildCanvas")).toBeHidden();
  expect(await page.evaluate(() => document.getElementById("buildTrack").offsetHeight < 2 * innerHeight)).toBe(true);
  expect(await page.evaluate(() => [...document.querySelectorAll("main h2, main .p, main .shot")].filter(e => getComputedStyle(e).opacity === "0" || getComputedStyle(e).visibility === "hidden").length)).toBe(0);
});

test("without JavaScript: every product, step and answer is on the page", async ({ browser }) => {
  const page = await (await browser.newContext({ javaScriptEnabled: false })).newPage();
  await page.goto("");
  await expect(page.locator("#grid .p .ph img")).toHaveCount(14);
  for (const s of ["#grid .p:nth-child(14) .ph img", "#buildSteps li:nth-child(5)", "#shots .shot >> nth=0", "#heroTitle"]) await expect(page.locator(s)).toBeVisible();
});

test("effects never leave a heading or card hidden", async ({ page }) => {
  await page.goto("", { waitUntil: "load" });
  await page.waitForFunction(() => window.ScrollTrigger);
  await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo({ top: y, behavior: "instant" }); await new Promise(r => setTimeout(r, 60)); } });
  await page.waitForTimeout(1600);
  expect(await page.evaluate(() => [...document.querySelectorAll("main h2, main .reel > *, main .reel > * > *")].filter(e => e.offsetParent && (getComputedStyle(e).opacity === "0" || getComputedStyle(e).visibility === "hidden")).map(e => e.textContent.trim().slice(0, 40)))).toEqual([]);
  expect(await page.locator("main .ln").count()).toBe(0); // split headings are whole again
});

for (const width of [320, 360, 768, 2200]) {
  test(`no sideways scroll at ${width} px`, async ({ browser }) => {
    const page = await (await browser.newContext({ viewport: { width, height: 800 } })).newPage();
    for (const p of ["", "products/", "hi/products/zig-zag-paver-blocks/"]) {
      await page.goto(p);
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), p || "home").toBeLessThanOrEqual(0);
    }
  });
}
