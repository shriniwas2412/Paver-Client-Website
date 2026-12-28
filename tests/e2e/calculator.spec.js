// Calculator: blocks per sq ft (the same numbers as on every other page) × area × 1.05 for cutting, rounded up.
const { test, expect } = require("@playwright/test");

const M2 = 10.7639;   // sq ft in a square metre
const cases = [
  { label: "Rectangular 200×100 mm", l: 20, w: 10, u: "ft", sqft: 200, per: 4.6, want: "966" },
  { label: "Zig-Zag (Uni) interlocking", l: 20, w: 30, u: "ft", sqft: 600, per: 2.8, want: "1,764" },
  { label: "I-Shape (Behaton)", l: 10, w: 5, u: "m", sqft: 50 * M2, per: 2.6, want: "1,470" },
  { label: "Cosmic interlocking", l: 10, w: 10, u: "ft", sqft: 100, per: 1.85, want: "195" },
];
for (const c of cases) {
  test(`calculator: ${c.label} ${c.l}×${c.w} ${c.u}`, async ({ page }) => {
    await page.goto("tools/paver-calculator/");
    const f = page.locator("#calc");
    await f.locator('[name="b"]').selectOption({ label: c.label });
    await f.locator('[name="u"]').selectOption(c.u);
    await f.locator('[name="l"]').fill(String(c.l));
    await f.locator('[name="w"]').fill(String(c.w));
    const n = Math.ceil(c.sqft * c.per * 1.05 - 1e-6); expect(n.toLocaleString("en-IN")).toBe(c.want);
    await expect(page.locator("#c-blocks")).toHaveText(n.toLocaleString("en-IN"));
    await expect(page.locator("#c-sqft")).toHaveText(Math.round(c.sqft).toLocaleString("en-IN"));
    const wa = decodeURIComponent(await page.locator("#c-wa").getAttribute("href"));
    expect(wa).toContain(`I need about ${n.toLocaleString("en-IN")} blocks (${c.label})`);
  });
}

for (const [path, blocks, help] of [["tools/paver-calculator/", "I need about", "help me count"], ["hi/tools/paver-calculator/", "लगभग", "गिनती में मदद चाहिए"]]) {
  test(`calculator ${path}: a size that cannot be right gives no count`, async ({ page }) => {
    await page.goto(path);
    const f = page.locator("#calc"), wa = async () => decodeURIComponent(await page.locator("#c-wa").getAttribute("href"));
    await expect(page.locator("#c-note")).toHaveText(""); expect(await wa()).toContain(blocks);
    for (const [l, w] of [["-5", "10"], ["0", "10"], ["", ""], ["9999999", "9999"]]) {
      await f.locator('[name="l"]').fill(l); await f.locator('[name="w"]').fill(w);
      await expect(page.locator("#c-blocks")).toHaveText("–"); await expect(page.locator("#c-note")).not.toHaveText("");
      expect(await wa()).toContain(help);
    }
  });
}
