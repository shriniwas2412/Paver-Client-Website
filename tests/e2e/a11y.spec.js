// A7: axe scan of key pages at 375px and 1280px, in light and dark mode.
// Fails on serious or critical violations.
const { test, expect } = require("@playwright/test");
const AxeBuilder = require("@axe-core/playwright").default;

const PAGES = {
  home: "",
  product: "products/rectangular-paver-blocks/",
  contact: "contact/",
  guide: "guides/how-to-lay-paver-blocks/",
  about: "about/",
  calculator: "tools/paver-calculator/",
  hindi: "hi/",
};
const SIZES = { mobile: { width: 375, height: 812 }, desktop: { width: 1280, height: 800 } };

for (const [name, path] of Object.entries(PAGES)) {
  for (const [sname, size] of Object.entries(SIZES)) {
    for (const scheme of ["light", "dark"]) {
      test(`axe: ${name} ${sname} ${scheme}`, async ({ page }) => {
        await page.setViewportSize(size);
        await page.emulateMedia({ colorScheme: scheme });
        await page.goto(path);
        await page.waitForLoadState("networkidle");
        const res = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"]).analyze();
        const bad = res.violations.filter(v => ["serious", "critical"].includes(v.impact));
        const msg = bad.map(v => `${v.id} (${v.impact}): ` + v.nodes.slice(0, 6).map(n => n.target.join(" ") + " :: " + (n.any[0]?.message || n.all[0]?.message || n.none[0]?.message || "")).join(" | ")).join("\n");
        expect(msg).toBe("");
      });
    }
  }
}

test("keyboard: before/after slider moves with arrow keys and shows a focus ring", async ({ page }) => {
  await page.goto("");
  const range = page.locator("#baRange");
  await range.scrollIntoViewIfNeeded();
  await range.focus();
  const before = Number(await range.inputValue());
  await page.keyboard.press("ArrowRight");
  await page.keyboard.press("ArrowRight");
  expect(Number(await range.inputValue())).toBeGreaterThan(before);
  const cut = await page.locator("#ba").evaluate(el => el.style.getPropertyValue("--cut"));
  expect(parseFloat(cut)).toBeGreaterThan(before);
  const outline = await page.locator("#ba").evaluate(el => getComputedStyle(el).outlineStyle);
  expect(outline).toBe("solid");
});

test("keyboard: pattern studio controls are reachable and operable without a mouse", async ({ page }) => {
  await page.goto("");
  const controls = page.locator("#studio button:visible, #studio input:visible");
  expect(await controls.count()).toBeGreaterThan(8);
  // every control is a native button or input, so it is in the tab order and unnamed ones fail axe above
  for (const el of await controls.all()) expect(await el.evaluate(n => n.tabIndex)).toBeGreaterThanOrEqual(0);
  const chip = page.locator("#sShape button").nth(1);
  await chip.scrollIntoViewIfNeeded();
  const id = await chip.getAttribute("id");
  await chip.focus();
  await page.keyboard.press("Enter");
  await expect(page.locator("#" + id)).toHaveAttribute("aria-pressed", "true");   // panel re-renders, so re-query by id
  const walk = page.locator("#v-walk");
  await walk.focus();
  await page.keyboard.press("Space");
  await expect(walk).toHaveAttribute("aria-pressed", "true");
});
