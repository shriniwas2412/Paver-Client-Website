// What happens when something goes wrong: a file does not arrive, a phone is turned, a visitor changes their mind. The real WhatsApp is never opened.
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ context }) => { await context.route(/wa\.me|whatsapp\.com/, r => r.abort()); });
/* window.open keeps the address instead of opening it */
const catchWa = page => page.addInitScript(() => { window.__wa = []; window.open = u => { window.__wa.push(u); return { opener: 1 }; }; });
const message = page => page.evaluate(() => decodeURIComponent(window.__wa.at(-1) || ""));
const go = (page, id) => page.evaluate(i => document.getElementById(i).scrollIntoView({ block: "start", behavior: "instant" }), id);
const next = page => page.locator("#qNext").click();

test("enquiry: WhatsApp opens once and the page stays", async ({ page, context }) => {
  const asked = []; await context.route(/wa\.me/, r => { asked.push(r.request().url()); r.fulfill({ body: "ok" }); });
  await page.goto(""); await go(page, "quote");
  await page.locator("#qu-drive").click(); await next(page);
  await page.locator("#qa-1000").click(); await next(page); await next(page); await next(page);
  const [popup] = await Promise.all([context.waitForEvent("page"), next(page)]);
  await popup.waitForLoadState(); await page.waitForTimeout(500);
  expect(asked).toHaveLength(1); expect(page.url()).not.toContain("wa.me");
  expect(await popup.evaluate(() => window.opener)).toBeNull();
});

test("a block's extra colours work in the studio and in the enquiry", async ({ page }) => {
  const errors = []; page.on("pageerror", e => errors.push(e.message));
  await catchWa(page); await page.goto(""); await go(page, "load");
  await page.locator('#loadRec [data-open="zigzag"]').click();
  await page.locator("#dc-black").click();
  await expect(page.locator("#dImg")).toHaveAttribute("src", /zigzag-black/);
  await page.locator("#dStudio").click();
  await expect(page.locator("#sf-black")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#designCode")).toContainText("SP-ZZ-ZIG-K");
  await page.locator("#sArea").fill("500"); await page.locator("#sToQuote").click();
  await page.locator("#qu-drive").click(); await next(page); await next(page);
  await expect(page.locator("#qc-black")).toHaveAttribute("aria-pressed", "true");
  await next(page); await next(page); await next(page);
  expect(await message(page)).toContain("Black");
  await page.locator("#ss-square").click();   // square blocks do not come in black
  await expect(page.locator("#sf-black")).toHaveCount(0); await expect(page.locator("#sf-grey")).toHaveAttribute("aria-pressed", "true");
  expect(errors).toEqual([]);
});

test("a studio design in the enquiry follows the area, and goes when another block is chosen", async ({ page }) => {
  await catchWa(page); await page.goto(""); await go(page, "studio");
  await page.locator("#ss-cosmic").click(); await page.locator("#sArea").fill("1200"); await page.locator("#sToQuote").click();
  await page.locator("#qu-drive").click(); await next(page);
  await expect(page.locator("#qArea")).toHaveValue("1200"); await page.locator("#qArea").fill("1000");
  for (let i = 0; i < 4; i++) await next(page);
  let m = await message(page);
  const total = +m.match(/about ([\d,]+) blocks/)[1].replace(/,/g, ""), split = m.match(/Studio design: .+ — (.+)/)[1].match(/[\d,]{2,}/g).map(x => +x.replace(/,/g, ""));
  expect(m).toContain("Block: Cosmic"); expect(split.reduce((a, b) => a + b, 0)).toBe(total);
  await page.locator('[data-quick="colony"]').first().evaluate(a => a.click());   // "Send a bulk enquiry"
  await page.evaluate(() => { while (document.getElementById("qNext").textContent !== "Send enquiry") document.getElementById("qNext").click(); });
  await next(page); m = await message(page);
  expect(m).toContain("Block: Zig-Zag"); expect(m).not.toContain("Studio design");
});

test("a studio design without an area asks for the area", async ({ page }) => {
  await catchWa(page); await page.goto(""); await go(page, "quote");
  await page.locator("#qu-drive").click(); await go(page, "studio");
  await page.locator("#sArea").fill(""); await page.locator("#sToQuote").click();
  await expect(page.locator('.q-pane[data-step="1"]')).toBeVisible();
  await next(page); await expect(page.locator("#qAreaErr")).toBeVisible();
});

test("the studio and the enquiry count the same number of blocks", async ({ page }) => {
  await catchWa(page); await page.goto(""); await go(page, "studio");
  for (const [shape, area, want] of [["ishape", 500, "1,365 blocks"], ["zigzag", 1000, "2,940 blocks"], ["rectangular", 333, "1,609 blocks"]]) {
    await page.locator("#ss-" + shape).click(); await page.locator("#sArea").fill(String(area));
    await expect(page.locator("#sTotal")).toHaveText(want);
  }
});

test("the keyboard stays on the button that was pressed", async ({ page }) => {
  await page.goto(""); await go(page, "studio");
  const on = () => page.evaluate(() => document.activeElement.id);
  for (const id of ["ss-ishape", "sm-checker", "sf-red", "sb-grey"]) { await page.locator("#" + id).focus(); await page.keyboard.press("Enter"); expect(await on()).toBe(id); }
  await go(page, "quote"); await page.locator("#qu-drive").click(); await next(page); await page.locator("#qa-1000").click(); await next(page);
  for (const id of ["qp-square", "qc-red", "qt-60"]) { await page.locator("#" + id).focus(); await page.keyboard.press("Enter"); expect(await on()).toBe(id); }
  await go(page, "load"); await page.locator('#loadRec [data-open="zigzag"]').click();
  for (const id of ["dc-red", "dt-1"]) { await page.locator("#" + id).focus(); await page.keyboard.press("Enter"); expect(await on()).toBe(id); }
});

test("the last step's button keeps its name when the view changes", async ({ page }) => {
  await page.goto(""); await go(page, "quote");
  await page.locator("#qu-drive").click(); await next(page); await page.locator("#qa-1000").click();
  for (let i = 0; i < 3; i++) await next(page);
  await expect(page.locator("#qNext")).toHaveText("Send enquiry");
  await page.locator("#mode-builder").evaluate(b => b.click());
  await expect(page.locator("#qNext")).toHaveText("Send enquiry");
});

test("Hindi chosen earlier, but its file is blocked: the page stays in English and works", async ({ page, context }) => {
  const errors = []; page.on("pageerror", e => errors.push(e.message));
  await context.route(/home-hi/, r => r.abort()); await page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
  await page.goto(""); await expect(page.locator("#heroTitle")).toBeVisible(); await expect(page.locator("#langBtn")).toHaveText("हिं");
  await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await page.locator("#langBtn").click(); await expect(page.locator("#toast")).toContainText("did not load");
  expect(errors).toEqual([]);
});

test("Hindi chosen earlier, and its file is slow: English first, then all of it in Hindi", async ({ page, context }) => {
  const errors = []; page.on("pageerror", e => errors.push(e.message));
  await context.route(/home-hi/, async r => { await new Promise(s => setTimeout(s, 3000)); r.continue(); });
  await page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
  await page.goto("", { waitUntil: "commit" });
  await expect(page.locator("#langBtn")).toHaveText("हिं"); await page.locator("#langBtn").click();   // impatient
  await expect(page.locator("html")).toHaveAttribute("lang", "hi", { timeout: 8000 }); await expect(page.locator("#langBtn")).toHaveText("EN");
  await page.locator("#langBtn").click(); await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await expect(page.locator("#products h2, #catalogue h2").first()).not.toContainText(/[\u0900-\u097F]/);
  expect(errors).toEqual([]);
});

for (const [name, block] of [["the scroll script", /motion/], ["the main script", /core/], ["the animation libraries", /vendor/]]) {
  test(`everything can be read when ${name} does not arrive`, async ({ browser }) => {
    const c = await browser.newContext({ viewport: { width: 390, height: 800 } }), page = await c.newPage();
    await c.route(block, r => r.abort()); await page.goto(""); await page.waitForTimeout(800);
    if (!/vendor/.test(block.source)) await expect(page.locator("html")).not.toHaveClass(/live/);
    const hidden = await page.evaluate(async () => { const out = [];
      for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo({ top: y, behavior: "instant" }); await new Promise(r => setTimeout(r, 40)); }
      await new Promise(r => setTimeout(r, 900));
      document.querySelectorAll("main h2, main h3, main p, .reveal").forEach(e => { if (e.offsetParent && !e.closest("dialog,[hidden],.q-pane") && e.textContent.trim()) for (let x = e; x; x = x.parentElement) if (+getComputedStyle(x).opacity < .1) { out.push(e.textContent.trim().slice(0, 40)); break; } });
      return out; });
    /* with the libraries missing the scroll scene still runs and shows one step at a time */
    expect(/vendor/.test(block.source) ? hidden.filter(t => !/^(Dig|Stone|Sand|Lay|Lock|Joint|Compact|The |Crushed|Pavers|Brush|A |Blocks|Dry|Edge|Kerb)/.test(t)).length : hidden.length).toBeLessThan(/vendor/.test(block.source) ? 9 : 1);
    await c.close();
  });
}

test("turning a phone: the scroll scene changes to the wide pictures and is not stretched", async ({ browser }) => {
  const c = await browser.newContext({ viewport: { width: 390, height: 800 } }), page = await c.newPage(); await page.goto("");
  const shape = () => page.evaluate(() => { const v = document.getElementById("buildCanvas"), b = v.getBoundingClientRect(); return v.hidden ? 9 : Math.abs(b.width / b.height - v.width / v.height); });
  const toScene = () => page.evaluate(() => { const t = document.getElementById("buildTrack"); scrollTo({ top: t.getBoundingClientRect().top + scrollY + t.offsetHeight * .4, behavior: "instant" }); });
  await toScene(); await expect.poll(shape, { timeout: 8000 }).toBeLessThan(.02); expect(await page.evaluate(() => document.getElementById("buildCanvas").width)).toBe(640);
  await page.setViewportSize({ width: 800, height: 390 }); await toScene();
  await expect.poll(shape, { timeout: 8000 }).toBeLessThan(.02); expect(await page.evaluate(() => document.getElementById("buildCanvas").width)).toBe(1040);
  await c.close();
});

test("copying a message that the browser refuses is not called a success", async ({ page }) => {
  await catchWa(page); await page.goto("contact/");
  await page.evaluate(() => Object.defineProperty(navigator, "clipboard", { value: { writeText: () => Promise.reject(new Error("no")) } }));
  await page.locator('form.enq [name="name"]').first().fill("Test"); await page.locator("form.enq button[type=submit]").first().click();
  await page.locator("[data-copy-msg]").click(); await expect(page.locator("#toast")).toContainText("Could not copy");
});
