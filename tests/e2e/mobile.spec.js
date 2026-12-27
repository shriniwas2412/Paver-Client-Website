// Key pages on a phone: no sideways scroll, quick-action bar visible. Saves a screenshot of each.
const { test, expect } = require("@playwright/test");

const pages = ["", "uses/paver-blocks-for-driveway/", "guides/paver-block-price-bhopal/", "hi/", "hi/products/zig-zag-paver-blocks/", "paver-blocks-indore/", "contact/"];
for (const p of pages) {
  test(`mobile /${p}`, async ({ page }, info) => {
    await page.goto(p);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    expect(overflow).toBeLessThanOrEqual(0);
    await expect(page.locator("nav.mbar")).toBeVisible();
    await page.screenshot({ path: info.outputPath("page.png"), fullPage: false });
  });
}

// A4: image bytes the home page needs up to two screens down stay under 400 KB, and only the first
// product card is eager. (Chromium preloads lazy images up to ~3000 px away in headless runs, so
// "before scroll" is measured as images within two viewport heights of the top.)
test("mobile home: initial image transfer under 400 KB", async ({ page }) => {
  const sizes = {};
  page.on("response", async r => {
    if (r.request().resourceType() !== "image") return;
    const len = Number((await r.allHeaders())["content-length"] || 0);
    sizes[r.url()] = len || (await r.body().catch(() => Buffer.alloc(0))).length;
  });
  await page.goto("", { waitUntil: "networkidle" });
  const near = await page.evaluate(() => [...document.images].filter(i => i.currentSrc && i.getBoundingClientRect().top < 2 * innerHeight).map(i => i.currentSrc));
  const bytes = near.reduce((n, u) => n + (sizes[u] || 0), 0);
  expect(near.length).toBeGreaterThan(0);
  expect(bytes).toBeLessThan(400 * 1024);
  expect(await page.locator('.p .ph img[loading="eager"]').count()).toBeLessThanOrEqual(1);
});

// guards against lazy section layout (content-visibility) or late images moving the target after the jump
for (const id of ["studio", "load", "desk", "faq"]) {
  test(`mobile home: menu link lands on #${id}`, async ({ page }) => {
    await page.goto("");
    await page.locator("#menuBtn").click();
    await page.locator(`#menu a[href$="#${id}"]`).click();
    await expect.poll(async () => Math.abs(await page.locator("#" + id).evaluate(n => n.getBoundingClientRect().top)), { timeout: 10_000 }).toBeLessThan(200);
  });
}
