// Enquiries go to WhatsApp only: forms build the right message, show the fallback panel, and no page offers a call.
const { test, expect } = require("@playwright/test");

async function stubOpen(page) {
  await page.addInitScript(() => { window.__opened = []; window.open = u => { window.__opened.push(u); return null; }; });
}

test("enquiry form needs a name", async ({ page }) => {
  await stubOpen(page);
  await page.goto("contact/");
  await page.locator("form.enq button[type=submit]").click();
  await expect(page.locator("#toast")).toHaveText(/your name/);
  await expect(page.locator(".enq-done")).toBeHidden();
});

test("enquiry form opens WhatsApp and shows the fallback panel", async ({ page }) => {
  await stubOpen(page);
  await page.goto("contact/");
  const f = page.locator("form.enq");
  await f.locator('[name="name"]').fill("Test Buyer");
  await f.locator('[name="product"]').selectOption({ label: "Zig-Zag (Uni) Interlocking Paver Blocks" });
  await f.locator('[name="area"]').fill("600");
  await f.locator('[name="city"]').fill("Kolar Road, Bhopal");
  await f.locator("button[type=submit]").click();
  const opened = await page.evaluate(() => window.__opened);
  expect(opened).toHaveLength(1);
  const text = decodeURIComponent(new URL(opened[0]).searchParams.get("text"));
  expect(text).toContain("Name: Test Buyer");
  expect(text).not.toContain("Mobile");
  expect(text).toContain("Product: Zig-Zag (Uni) Interlocking Paver Blocks");
  expect(text).toContain("Area (sq ft): 600");
  expect(text).toContain("Site location: Kolar Road, Bhopal");
  const panel = f.locator(".enq-done");
  await expect(panel).toBeVisible();
  await expect(panel.locator("pre")).toContainText("Name: Test Buyer");
  await expect(panel.getByRole("link", { name: "Open WhatsApp" })).toHaveAttribute("href", opened[0]);
  await expect(panel.locator('a[href^="tel:"]')).toHaveCount(0);
  await expect(panel.getByRole("button", { name: "Copy message" })).toBeVisible();
});

test("question card on a product page opens WhatsApp about that product", async ({ page }) => {
  await page.goto("products/zig-zag-paver-blocks/");
  const href = await page.locator(".ask-card a").getAttribute("href");
  expect(new URL(href).host).toBe("wa.me");
  expect(new URL(href).searchParams.get("text")).toBe("Hello Satyam Pavers, I have a question about Zig-Zag (Uni) Interlocking Paver Blocks.");
});

for (const p of ["", "contact/", "about/", "products/zig-zag-paver-blocks/", "paver-blocks-bhopal/", "paver-blocks-mandideep/", "hi/", "hi/contact/", "hi/about/", "hi/uses/paver-blocks-for-driveway/"]) {
  test(`no call links on /${p}`, async ({ page }) => {
    await page.goto(p);
    await expect(page.locator('a[href^="tel:"], input[type="tel"], [data-kind="callback"]')).toHaveCount(0);
    expect(await page.locator('a[href*="wa.me/919171110110"]').count()).toBeGreaterThan(0);
  });
}

test("Hindi form shows Hindi fallback text", async ({ page }) => {
  await stubOpen(page);
  await page.goto("hi/");
  const f = page.locator("form.enq");
  await f.locator('[name="name"]').fill("परीक्षण");
  await f.locator("button[type=submit]").click();
  await expect(f.locator(".enq-done")).toContainText("आपकी पूछताछ तैयार है");
});
