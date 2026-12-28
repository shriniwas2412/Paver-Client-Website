// The photo viewer on the product pages, English and Hindi.
const { test, expect } = require("@playwright/test");
const AxeBuilder = require("@axe-core/playwright").default;
const ZIG = "products/zig-zag-paver-blocks/";

const at = page => page.evaluate(() => {
  const row = document.querySelector(".pv-row"), s = document.querySelectorAll(".pv-s");
  return { slide: Math.round(row.scrollLeft / (s[1].offsetLeft - s[0].offsetLeft)), thumb: [...document.querySelectorAll(".pv-b")].findIndex(b => b.getAttribute("aria-current") === "true"),
    text: document.querySelector(".pv-over .pv-n").textContent };
});
const expectPicture = (page, i, n) => expect.poll(() => at(page)).toEqual({ slide: i, thumb: i, text: `${i + 1} / ${n}` });

for (const path of [ZIG, "hi/" + ZIG]) {
  test(`${path}: arrows, thumbnails and colours all move to the right picture`, async ({ page }) => {
    await page.goto(path);
    const n = await page.locator(".pv-s").count();
    await expect(page.locator(".pv-over .pv-prev")).toHaveAttribute("aria-disabled", "true");
    await page.locator(".pv-over .pv-next").click(); await page.locator(".pv-over .pv-next").click();
    await expectPicture(page, 2, n);
    await page.locator(".pv-b").first().click(); await expectPicture(page, 0, n);
    const chips = page.locator(".pv-c button"), k = await chips.count();
    for (let i = 0; i < k; i++) {
      await chips.nth(i).click(); await expectPicture(page, n - k + i, n);
      await expect(chips.nth(i)).toHaveAttribute("aria-pressed", "true");
      const src = await page.locator(".pv-s").nth(n - k + i).locator("img").getAttribute("src"), dot = await chips.nth(i).locator("i").getAttribute("class");
      expect(src).toContain(`-${dot.replace("c-", "")}.webp`); // the picture is in the colour of the button
    }
  });
}

test("large view: opens on the same picture, moves with the keyboard, closes and gives the focus back", async ({ page }) => {
  await page.goto(ZIG);
  const n = await page.locator(".pv-s").count();
  await page.locator(".pv-over .pv-next").click(); await expectPicture(page, 1, n);
  await page.locator(".pv-f").nth(1).click();
  const box = page.locator("dialog.pv-d"), label = () => box.locator(".pv-n").textContent();
  await expect(box).toBeVisible(); expect(await label()).toBe(`2 / ${n}`);
  await page.keyboard.press("ArrowRight"); await expect.poll(label).toBe(`3 / ${n}`);
  await expect(box.locator("p")).toHaveText(await page.locator(".pv-s figcaption").nth(2).textContent());
  const axe = await new AxeBuilder({ page }).include("dialog.pv-d").analyze();
  expect(axe.violations.filter(v => ["serious", "critical"].includes(v.impact)).map(v => v.id)).toEqual([]);
  await page.keyboard.press("Escape"); await expect(box).toBeHidden();
  expect(await page.evaluate(() => [...document.querySelectorAll(".pv-f")].indexOf(document.activeElement))).toBe(2);
});

test("only the pictures next to the one on screen are loaded", async ({ page }) => {
  await page.goto(ZIG, { waitUntil: "networkidle" });
  const loaded = () => page.evaluate(() => [...document.querySelectorAll(".pv-s img")].map(i => i.naturalWidth > 0));
  expect((await loaded()).slice(2).some(Boolean)).toBe(false);
  await page.locator(".pv-c button").last().click();
  await expect.poll(async () => (await loaded()).at(-1)).toBe(true);
});

test("every picture says what it is", async ({ page }) => {
  await page.goto("products/");
  const links = await page.evaluate(() => [...document.querySelectorAll(".p h3 a")].map(a => a.getAttribute("href")));
  expect(links).toHaveLength(14);
  for (const l of links) {
    await page.goto("products/" + l.replace(/^(\.\.\/)?(products\/)?/, ""));
    const bad = await page.evaluate(() => [...document.querySelectorAll(".pv-s")].filter(s => { const c = s.querySelector("figcaption").textContent, src = s.querySelector("img").getAttribute("src");
      return src.includes("/real/") ? !/^Our photo, 20\d\d/.test(c) : src.includes("/stock/") ? !/^Stock photo/.test(c) : !/computer-generated/i.test(c); }).map(s => s.textContent));
    expect(bad, l).toEqual([]);
  }
});

test("without JavaScript every picture can still be reached", async ({ browser }) => {
  const c = await browser.newContext({ javaScriptEnabled: false }), page = await c.newPage();
  await page.goto(ZIG);
  await expect(page.locator(".pv-b").first()).toBeHidden();
  await page.locator(".pv-s img").last().scrollIntoViewIfNeeded();
  await expect.poll(() => page.locator(".pv-s img").last().evaluate(i => i.naturalWidth)).toBeGreaterThan(0);
  await c.close();
});

test("nothing jumps while a product page loads", async ({ browser }) => {
  const c = await browser.newContext({ viewport: { width: 412, height: 840 } }), page = await c.newPage();
  await page.addInitScript(() => { window.__cls = 0; new PerformanceObserver(l => l.getEntries().forEach(e => { if (!e.hadRecentInput) window.__cls += e.value; })).observe({ type: "layout-shift", buffered: true }); });
  await page.goto(ZIG, { waitUntil: "networkidle" });
  await page.waitForTimeout(500);
  expect(await page.evaluate(() => window.__cls)).toBeLessThan(0.02);
  const order = await page.evaluate(() => [document.querySelector("h1"), document.querySelector(".pv"), document.querySelector(".answer")].map(e => Math.round(e.getBoundingClientRect().top)));
  expect(order).toEqual([...order].sort((a, b) => a - b)); // on a phone: the name, the pictures, the text
  await c.close();
});
