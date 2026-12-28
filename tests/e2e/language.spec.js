// The Hindi button goes to the matching Hindi page; the home page changes its words in place.
const { test, expect } = require("@playwright/test");

test("Bhopal page ⇄ Hindi page", async ({ page }) => {
  await page.goto("paver-blocks-bhopal/");
  await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await page.locator("#langBtn").click();
  await expect(page).toHaveURL(/\/hi\/$/);
  await expect(page.locator("html")).toHaveAttribute("lang", "hi");
  await expect(page.locator("h1")).toHaveText("भोपाल में पेवर ब्लॉक");
  await page.locator("#langBtn").click();
  await expect(page).toHaveURL(/\/paver-blocks-bhopal\/$/);
});

test("Hindi product page pairs with the English one", async ({ page }) => {
  await page.goto("hi/products/zig-zag-paver-blocks/");
  await page.locator("#langBtn").click();
  await expect(page).toHaveURL(/\/products\/zig-zag-paver-blocks\/$/);
  await expect(page.locator("h1")).toHaveText("Zig-Zag (Uni) Interlocking Paver Blocks");
});

test("about page ⇄ Hindi about page, with a Hindi menu", async ({ page }) => {
  await page.goto("about/");
  await page.locator("#langBtn").click();
  await expect(page).toHaveURL(/\/hi\/about\/$/);
  await expect(page.locator('nav.menu a[data-i18n="nav.products"]')).toHaveText("उत्पाद");
  await page.locator("#langBtn").click();
  await expect(page).toHaveURL(/[^i]\/about\/$/);
});

// ---------- the home page switches in place (assets/js/home-hi.js) ----------
/** every text and label on the page, in order */
const grab = () => {
  const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const n = w.currentNode, v = n.nodeValue.replace(/\s+/g, " ").trim(); if (v && !/^(SCRIPT|STYLE|NOSCRIPT)$/.test(n.parentElement.tagName)) out.push(v); }
  document.body.querySelectorAll("*").forEach(e => ["aria-label", "placeholder", "alt", "title", "aria-valuetext"].forEach(a => e.getAttribute(a) && out.push(e.getAttribute(a))));
  return out;
};
/** names, units and codes that stay in Latin letters */
const LATIN = /WhatsApp|Google Maps|Read in English|\bA4\b|IS 15658(:\d+)?|\bM\d\d\b|\b(mm|cm|kg)\b|3D|\bI(?= )|Satyam Pavers|Suveesha Engineers & Industries Pvt\. Ltd\.|SP-[A-Z0-9:/-]+|\b(EN|English|NH|BHEL|II)\b/g;

test("home page: Hindi loads only when chosen, and leaves no English behind", async ({ page }) => {
  const got = [], left = new Set(); page.on("request", r => got.push(r.url()));
  await page.addInitScript(() => { window.open = u => { window.__wa = u; return {}; }; });   // never open WhatsApp from a test
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("", { waitUntil: "load" });
  expect(got.filter(u => u.includes("home-hi"))).toEqual([]);
  await page.locator("#langBtn").click();
  await expect(page.locator("html")).toHaveAttribute("lang", "hi");
  await expect(page.locator("#heroTitle")).toHaveText("भोपाल का भार उठाने वाले फ़र्श");
  const look = async () => { for (const v of await page.evaluate(grab)) if (/[A-Za-z]/.test(v.replace(LATIN, ""))) left.add(v); };
  const click = async s => { await page.evaluate(s => document.querySelector(s).click(), s); await look(); };
  await look();
  await page.evaluate(() => document.getElementById("studio").scrollIntoView()); await page.waitForTimeout(500); await look();
  for (const s of ["#mode-builder", "#mode-architect", "#mode-home", "#lt-0", "#lt-1", "#lt-3", "#lt-4", "#lt-2", "#look-1", "#look-2", "#look-3", "#look-4", "#ss-tiles", "#ss-cosmic", "#b-off", "#v-walk", "#themeBtn", "#themeBtn"]) await click(s);
  for (const id of await page.$$eval("#grid .cmp", b => b.map(x => x.id))) await click("#" + id);        // includes "up to three" and the tray
  await click("#trayGo"); await page.keyboard.press("Escape");
  for (const id of await page.$$eval("#loadRec [data-open]", b => b.map(x => x.dataset.open))) { await click(`#loadRec [data-open="${id}"]`); for (let i = 0; i < 4; i++) await click(`#dt-${i}`); await page.keyboard.press("Escape"); }
  await click("#qNext");
  for (const id of ["drive", "path", "colony", "parking", "yard", "other"]) await click("#qu-" + id);
  await click("#qNext"); await click("#qNext"); await click("#qa-2500"); await click("#qNext"); await click("#qNext");
  await page.locator("#qCity").selectOption("Indore"); await click("#qNext");
  await expect(page.locator("#qSummary")).toContainText("मंडीदीप से इंदौर");
  await expect(page.locator("#qSummary")).toContainText("215 किमी");
  expect([...left]).toEqual([]);
  // the message is in the language the visitor is reading
  await page.locator("#qNext").click();
  expect(decodeURIComponent(await page.evaluate(() => window.__wa))).toContain("डिलीवरी: इंदौर");
});

test("home page: switching back to English puts every text back", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("", { waitUntil: "load" });
  await page.evaluate(() => document.getElementById("studio").scrollIntoView()); await expect(page.locator("#sTotal")).toHaveText(/\d/);   // the studio draws itself when it comes near
  const before = await page.evaluate(grab), link = page.locator(".foot-who a[hreflang]");
  await page.locator("#langBtn").click();
  await expect(page.locator("html")).toHaveAttribute("lang", "hi"); await expect(link).toHaveText("Read in English");
  await link.click();                                                                      // the link in the footer changes the language too
  await expect(page.locator("html")).toHaveAttribute("lang", "en"); await expect(link).toHaveText("हिंदी में पढ़ें");
  expect(await page.evaluate(grab)).toEqual(before);
});

test("home page: a returning Hindi reader gets Hindi from the start", async ({ page }) => {
  await page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
  await page.goto("", { waitUntil: "load" });
  await expect(page.locator("#heroTitle")).toHaveText("भोपाल का भार उठाने वाले फ़र्श");
  await expect(page.locator("#heroTitle")).toBeVisible();
  await expect(page.locator("html")).not.toHaveClass(/hi-wait/);
});
