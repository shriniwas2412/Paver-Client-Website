// Faults that customers ran into while trying the site. The real WhatsApp is never opened.
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ context }) => { await context.route(/wa\.me|whatsapp\.com|google\.com|gstatic/, r => r.abort()); });
const catchWa = page => page.addInitScript(() => { window.__wa = []; window.open = u => { window.__wa.push(u); return { opener: 1 }; }; });
const message = page => page.evaluate(() => decodeURIComponent((window.__wa.at(-1) || "").split("text=")[1] || ""));
const hindi = page => page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
const wide = page => page.evaluate(() => Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - document.documentElement.clientWidth);
const next = page => page.locator("#qNext").click();

for (const [w, h] of [[360, 740], [412, 915], [740, 360]]) for (const lang of ["en", "hi"]) {
  test(`enquiry ${w}x${h} ${lang}: no step makes the page wider than the screen`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h }); if (lang === "hi") await hindi(page);
    await page.goto(""); await expect(page.locator("html")).toHaveAttribute("lang", lang);
    await page.locator("#quote").scrollIntoViewIfNeeded(); await page.locator("#qu-drive").click(); expect(await wide(page)).toBe(0);
    await next(page); await page.locator("#qa-1000").click();
    for (let i = 1; i < 5; i++) {
      expect(await wide(page), "step " + (i + 1)).toBe(0);
      for (const id of ["#qNext", "#qBack"]) { const b = await page.locator(id).boundingBox(); expect(b.x).toBeGreaterThanOrEqual(0); expect(b.x + b.width).toBeLessThanOrEqual(w); }
      if (i < 4) await next(page);
    }
  });
}

test("Hindi home page: links lead to the Hindi pages, and to the English ones after switching back", async ({ page }) => {
  await hindi(page); await page.goto(""); await expect(page.locator("html")).toHaveAttribute("lang", "hi");
  const hrefs = () => page.evaluate(() => [...document.querySelectorAll("body a[href]")].map(a => a.getAttribute("href")).filter(h => !/^(https?:|#|mailto:)/.test(h)));
  const inHindi = await hrefs();
  for (const p of ["contact/", "products/", "uses/", "guides/", "about/", "products/zig-zag-paver-blocks/"]) { expect(inHindi).toContain("hi/" + p); expect(inHindi).not.toContain(p); }
  expect(await page.locator(".mbar a").first().getAttribute("href")).toBe("hi/contact/");
  await page.locator("#langBtn").click(); await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await expect.poll(async () => (await hrefs()).filter(h => h.startsWith("hi/") && h !== "hi/").length).toBeLessThan(12);   // the short list of Hindi pages in the footer stays
  expect(await hrefs()).toContain("contact/");
});

test("Hindi pages: menu, buttons and bottom bar lead to Hindi pages", async ({ page }) => {
  for (const path of ["hi/", "hi/products/zig-zag-paver-blocks/", "hi/contact/"]) {
    await page.goto(path);
    const bad = await page.evaluate(() => [...document.querySelectorAll("header.top a, #menu a, .mbar a")].map(a => a.href).filter(h => h.startsWith(location.origin) && !h.includes("/hi/") && !/\/(#.*)?$/.test(h.slice(location.origin.length))));
    expect(bad, path).toEqual([]);
    const nav = await page.evaluate(() => [...document.querySelectorAll("nav.menu > a, #menu .sheet-nav a")].map(a => a.textContent).filter(t => /[A-Za-z]/.test(t)));
    expect(nav, path).toEqual([]);
  }
});

test("a reader of the Hindi pages gets the home page in Hindi too", async ({ page }) => {
  await page.goto("hi/products/zig-zag-paver-blocks/"); await page.locator("header .brand").click();
  await expect(page.locator("html")).toHaveAttribute("lang", "hi"); await expect(page.locator("#heroTitle")).toHaveText(/[\u0900-\u097F]/);
});

test("in Hindi the WhatsApp messages are in Hindi, and the visitor's own words stay as typed", async ({ page }) => {
  await catchWa(page); await hindi(page); await page.goto(""); await expect(page.locator("html")).toHaveAttribute("lang", "hi");
  const english = s => s.replace(/Satyam Pavers|WhatsApp|SP-[\w:/-]+|\bmm\b|Asha Name/g, "").match(/[A-Za-z]{2,}/g);
  await page.locator("#studio").scrollIntoViewIfNeeded(); await page.locator("#ss-cosmic").click(); await page.locator("#sArea").fill("700");
  const studio = decodeURIComponent((await page.locator("#sSend").getAttribute("href")).split("text=")[1]); expect(english(studio), studio).toBeNull();
  await page.locator("#sToQuote").click(); await page.locator("#qu-drive").click(); await next(page); await next(page); await next(page); await next(page);
  await page.locator("#qName").fill("Asha Name"); await next(page);
  const quote = await message(page); expect(english(quote), quote).toBeNull(); expect(quote).toContain("नाम: Asha Name"); expect(quote).toContain("कॉस्मिक");
  const links = await page.evaluate(() => [...document.querySelectorAll('a[href*="wa.me/"]')].map(a => decodeURIComponent(a.href.split("text=")[1] || "")));
  for (const m of links) expect(english(m), m).toBeNull();
  await page.goto("hi/contact/"); const f = page.locator("form.enq").first();
  await f.locator('[name="name"]').fill("Asha Name"); await f.locator('[name="product"]').selectOption({ index: 2 }); await f.locator('[name="area"]').fill("500"); await f.locator("button[type=submit]").click();
  const contact = await message(page); expect(english(contact), contact).toBeNull(); expect(contact).toContain("नाम: Asha Name");
});

test("the enquiry does not go on with an area that cannot be right", async ({ page }) => {
  await page.goto(""); await page.locator("#quote").scrollIntoViewIfNeeded(); await page.locator("#qu-drive").click(); await next(page);
  for (const v of ["", "0", "-5", "99999999"]) { await page.locator("#qArea").fill(v); await next(page); await expect(page.locator("#qAreaErr")).toBeVisible(); await expect(page.locator('.q-pane[data-step="1"]')).toBeVisible(); }
  await expect(page.locator("#qAreaErr")).toContainText("50,00,000");
  await page.locator("#qArea").fill("800"); await next(page); await expect(page.locator('.q-pane[data-step="2"]')).toBeVisible();
});

test("very large text: menu button and bottom bar stay on the screen", async ({ page }) => {
  for (const [w, path] of [[412, ""], [412, "hi/contact/"], [360, "products/"], [820, "hi/"]]) {
    await page.setViewportSize({ width: w, height: 900 }); await page.goto(path); await page.addStyleTag({ content: "html{font-size:200%!important}" });
    const right = await page.evaluate(() => Math.max(...["#menuBtn", "#langBtn", ".brand", ".mbar a.go"].map(s => document.querySelector(s).getBoundingClientRect().right)));
    expect(right, path + " " + w).toBeLessThanOrEqual(w); expect(await wide(page), path + " " + w).toBe(0);
  }
});

test("the header is one line at every usual width", async ({ page }) => {
  for (const path of ["products/", "hi/products/"]) { await page.goto(path);
    for (const w of [320, 344, 360, 375, 389, 390, 393, 412, 430, 480, 540, 600, 641, 700, 768, 820, 912, 1024, 1060, 1061, 1100, 1180, 1280, 1366, 1440, 1920, 2560]) {
      await page.setViewportSize({ width: w, height: 800 });
      const r = await page.evaluate(() => { const t = document.querySelector("header.top .wrap"), k = [...t.children].filter(c => c.offsetWidth).map(c => c.getBoundingClientRect()); return { h: t.offsetHeight, over: Math.max(...k.map(b => b.right)) - innerWidth, rows: Math.max(...k.map(b => b.top)) >= Math.min(...k.map(b => b.bottom)) }; });
      expect(r.rows, path + w).toBe(false); expect(r.h, path + w).toBeLessThanOrEqual(w > 2200 ? 90 : 76); expect(r.over, path + w).toBeLessThanOrEqual(0);
    } }
});

for (const [w, h] of [[740, 360], [800, 360], [915, 412], [720, 450]]) {
  test(`scroll scene on a low screen ${w}x${h}: the whole picture and the current step are visible`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h }); await page.goto("");
    await page.evaluate(async () => { const t = document.getElementById("buildTrack"), y = t.getBoundingClientRect().top + scrollY + (t.offsetHeight - innerHeight) * .55; for (let i = 1; i <= 20; i++) { scrollTo({ top: y * i / 20, behavior: "instant" }); await new Promise(r => setTimeout(r, 30)); } });
    await page.waitForTimeout(900);
    const r = await page.evaluate(() => { const box = s => { const b = document.querySelector(s).getBoundingClientRect(); return { t: b.top, b: b.bottom, l: b.left, r: b.right }; };
      const bar = document.querySelector(".mbar"), low = bar.offsetHeight ? bar.getBoundingClientRect().top : innerHeight; return { art: box(".build-art"), step: box(".build-steps li.on"), top: document.querySelector("header.top").getBoundingClientRect().bottom, low, w: innerWidth }; });
    for (const k of ["art", "step"]) { expect(r[k].t, k + " top").toBeGreaterThanOrEqual(r.top - 1); expect(r[k].b, k + " bottom").toBeLessThanOrEqual(r.low + 1); expect(r[k].l).toBeGreaterThanOrEqual(-1); expect(r[k].r).toBeLessThanOrEqual(r.w + 1); }
    expect(r.step.r).toBeLessThanOrEqual(r.art.l + 1);
  });
}
