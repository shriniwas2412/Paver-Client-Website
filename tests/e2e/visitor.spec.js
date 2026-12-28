// What a second round of trying the site as homeowner, builder and architect brought up. The real WhatsApp is never opened.
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ context, page }) => {
  await context.route(/wa\.me|whatsapp\.com|google\.com|gstatic/, r => r.abort());
  await page.addInitScript(() => { window.__wa = []; window.open = u => { window.__wa.push(u); return { opener: 1 }; }; });
});
const text = href => decodeURIComponent((href || "").split("text=")[1] || "");
const message = page => page.evaluate(() => window.__wa.at(-1)).then(text);
const next = page => page.locator("#qNext").click();
const chosen = (page, box) => page.evaluate(b => [...document.querySelectorAll(b + ' [aria-pressed="true"]')].map(x => x.textContent), box);

for (const [path, wa] of [["contact/", "Open WhatsApp"], ["hi/contact/", "WhatsApp खोलें"]]) {
  test(`/${path}: the ready message follows later changes in the form`, async ({ page }) => {
    await page.goto(path); const f = page.locator("form.enq"), box = f.locator(".enq-done");
    await f.locator('[name="name"]').fill("Asha Name"); await f.locator('[name="area"]').fill("600"); await f.locator("button[type=submit]").click();
    await expect(box).toBeVisible(); await expect(box.locator("pre")).toContainText("600");
    await f.locator('[name="area"]').fill("950"); await f.locator('[name="product"]').selectOption({ index: 3 });
    const pick = await f.locator('[name="product"]').evaluate(s => s.selectedOptions[0].text);
    for (const want of ["950", pick]) { await expect(box.locator("pre")).toContainText(want); expect(text(await box.getByRole("link", { name: wa }).getAttribute("href"))).toContain(want); }
    await expect(box.locator("pre")).not.toContainText("600");
    await f.locator('[name="name"]').fill(""); await expect(box).toBeHidden();
  });
}

test("the factory's map shows the town and says so, never a search that finds other companies", async ({ page }) => {
  for (const [path, words, note] of [["", "Map of Mandideep", ""], ["contact/", "Map of Mandideep", "exact location"], ["paver-blocks-mandideep/", "Map of Mandideep", "exact location"], ["hi/contact/", "मंडीदीप का नक्शा", "सही लोकेशन"], ["hi/paver-blocks-mandideep/", "मंडीदीप का नक्शा", "सही लोकेशन"]]) {
    await page.goto(path); const maps = await page.evaluate(() => [...document.querySelectorAll('[data-map], a[href*="google.com/maps"]')].map(x => decodeURIComponent(x.dataset.map || x.href)));
    expect(maps.length).toBeGreaterThan(0); for (const m of maps) expect(m).not.toMatch(/Suveesha/);
    await expect(page.getByRole("link", { name: words }).first()).toBeVisible(); if (note) await expect(page.locator("main")).toContainText(note);
  }
});

test("a map is fetched only when the visitor comes near it, and adds no step to the Back button", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 700 });
  for (const path of ["contact/", "hi/contact/"]) {
    await page.goto(path); const box = page.locator("[data-map]").last(), frames = page.locator("[data-map] iframe"), steps = await page.evaluate(() => history.length);
    await page.waitForTimeout(300); const before = await frames.count(), tall = (await box.boundingBox()).height; expect(before, path).toBeLessThan(await page.locator("[data-map]").count());
    await box.scrollIntoViewIfNeeded(); const map = box.locator("iframe"); await expect(map).toHaveAttribute("src", /^https:\/\/maps\.google\.com\/maps\?q=.+output=embed$/); await expect(map).toHaveAttribute("title", path[0] === "h" ? /नक्शा: / : /Map: /);
    const b = await map.boundingBox(); expect(b.height).toBeGreaterThan(200); expect((await box.boundingBox()).height).toBe(tall); expect(await page.evaluate(() => history.length)).toBe(steps);
  }
});

test.describe("without JavaScript", () => {
  test.use({ javaScriptEnabled: false });
  test("the maps are on the page", async ({ page }) => { await page.goto("contact/"); const n = await page.locator(".map").count(); expect(n).toBeGreaterThan(1); await expect(page.locator(".map iframe")).toHaveCount(n); expect((await page.locator(".map iframe").first().boundingBox()).height).toBeGreaterThan(200); });
});

test("the copy button says so in the language of the page", async ({ page, context, browserName }) => {
  if (browserName === "chromium") await context.grantPermissions(["clipboard-read", "clipboard-write"]);
  for (const [path, done] of [["contact/", "Copied"], ["hi/contact/", "कॉपी हो गया"]]) {
    await page.goto(path); const b = page.locator("[data-copy]").first(), label = await b.textContent();
    await b.click(); await expect(b).toHaveText(done); await expect(b).toHaveText(label, { timeout: 4000 });
    expect(await page.evaluate(() => navigator.clipboard.readText())).toBe("+91 91711 10110");
  }
});

for (const lang of ["en", "hi"]) {
  test(`load guide ${lang}: the enquiry suggests and selects the same block and thickness`, async ({ page }) => {
    if (lang === "hi") await page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
    await page.goto(""); await expect(page.locator("html")).toHaveAttribute("lang", lang);
    for (let i = 0; i < 5; i++) {
      await page.locator("#lt-" + i).click(); await page.locator("#loadToQuote").click();
      await expect(page.locator("#qUse [aria-pressed=true]")).toHaveCount(1);
      if (await page.locator('.q-pane[data-step="0"]').isVisible()) await next(page);
      if (await page.locator('.q-pane[data-step="1"]').isVisible()) { await page.locator("#qa-1000").click(); await next(page); }
      const note = await page.locator("#qRecNote").textContent(), [block] = await chosen(page, "#qProduct"), [mm] = await chosen(page, "#qThick");
      expect(note, "load " + i).toContain(block); expect(note, "load " + i).toContain(mm);
      if (lang === "hi") expect(note.replace(/\bmm\b/, "")).not.toMatch(/[A-Za-z]/);
      await page.locator("#qBack").click(); await page.locator("#qBack").click();
    }
  });
}

test("load guide: every block it names is made in that thickness, and its quick view asks about it", async ({ page }) => {
  await page.goto("");
  for (let i = 0; i < 5; i++) {
    await page.locator("#lt-" + i).click(); const mm = await page.locator("#loadRec .big b").first().textContent();
    for (const id of await page.locator("#loadRec [data-open]").evaluateAll(b => b.map(x => x.dataset.open))) {
      await page.locator('#loadRec [data-open="' + id + '"]').click();
      expect(text(await page.locator("#dAsk").getAttribute("href")), id).toContain(", " + mm + " ("); await page.keyboard.press("Escape"); await expect(page.locator("#dAsk")).toBeHidden();
    }
  }
});

test("studio: the accent is never the main colour", async ({ page }) => {
  await page.goto(""); await page.locator("#studio").scrollIntoViewIfNeeded();
  const colours = () => page.evaluate(() => ["sField", "sAccent"].map(id => document.querySelector("#" + id + ' [aria-pressed="true"]').dataset.c));
  await page.locator("#sf-red").click(); expect(await colours()).toEqual(["red", "grey"]);   // red was the accent: the two swap
  for (const c of ["yellow", "grey", "orange", "red"]) { await page.locator("#sf-" + c).click(); const [a, b] = await colours(); expect(b).not.toBe(a); await expect(page.locator("#sa-" + a)).toBeDisabled(); }
  await page.locator("#sm-solid").click(); await page.locator("#sf-grey").click(); await page.locator("#sm-band").click(); { const [a, b] = await colours(); expect(b).not.toBe(a); }
  await page.locator("#lt-2").click(); await page.locator('#loadRec [data-open="rectangular"]').click(); await page.locator("#dc-red").click(); await page.locator("#dStudio").click();
  { const [a, b] = await colours(); expect(a).toBe("red"); expect(b).not.toBe("red"); }
  await expect(page.locator("#sTotal")).toHaveText(/^[\d,]+ blocks$/);
});

test("sliders: the coloured part follows the knob, whatever moves it", async ({ page }) => {
  await page.goto("");
  const right = async id => expect(await page.evaluate(i => { const r = document.getElementById(i); return Math.abs(parseFloat(r.style.getPropertyValue("--at")) - (r.value - r.min) / (r.max - r.min) * 100); }, id), id).toBeLessThan(.1);
  await right("loadRange"); await right("sMix");
  for (let i = 0; i < 5; i++) { await page.locator("#lt-" + i).click(); await right("loadRange"); expect(await page.locator("#loadRange").inputValue()).toBe(String(i)); }
  await page.locator("#loadRange").focus(); await page.keyboard.press("ArrowLeft"); await right("loadRange"); await expect(page.locator("#lt-3")).toHaveAttribute("aria-pressed", "true");
  const looks = await page.locator("#looks button").all(); expect(looks.length).toBeGreaterThan(3);
  for (const b of looks) { await b.click(); await right("sMix"); }
  for (let i = 0; i < 6; i++) { await page.locator("#surprise").click(); await right("sMix"); }
  await page.locator("#sm-blend").click(); await page.locator("#sMix").focus(); await page.keyboard.press("ArrowRight"); await right("sMix"); await expect(page.locator("#mixVal")).toHaveText(await page.locator("#sMix").inputValue() + "%");
});

test("studio: a design needs the same blocks on every screen and in every view", async ({ browser }) => {
  const seen = {};
  for (const [width, height, isMobile] of [[390, 844, true], [820, 1180, true], [1440, 900, false]]) {
    const c = await browser.newContext({ viewport: { width, height }, isMobile, hasTouch: isMobile, reducedMotion: "reduce", baseURL: test.info().project.use.baseURL }), page = await c.newPage();
    await c.route(/wa\.me|whatsapp\.com|google\.com|gstatic/, r => r.abort());
    await page.goto(""); await page.locator("#studio").scrollIntoViewIfNeeded(); await page.waitForTimeout(300);
    const click = s => page.evaluate(s => document.querySelector(s).click(), s);
    for (const shape of ["zigzag", "rectangular", "ishape", "cobble"]) for (const mode of ["band", "checker", "blend", "lanes"]) for (const view of ["walk", "top"]) {
      await click("#ss-" + shape); await click("#sm-" + mode); await click("#v-" + view);
      const got = await page.locator("#sSplit").innerText(), key = shape + " " + mode; expect(got, key + " " + width + " " + view).toBe(seen[key] = seen[key] || got);
      if (mode === "lanes") { const n = got.match(/[\d,]+/g).map(x => +x.replace(/,/g, "")); expect(n.length).toBeGreaterThan(1); }
    }
    await c.close();
  }
});

for (const [lang, L] of Object.entries({
  en: { noArea: "Area: not measured yet", colours: "Colours: Grey, Red\n", tiles: / tiles\)/, load: "Heaviest traffic: Scooters and bikes", other: "Delivery: a place not in the list", town: "Delivery to: Itarsi", city: "Delivery: Indore" },
  hi: { noArea: "एरिया: अभी नापा नहीं है", colours: "रंग: ग्रे, लाल\n", tiles: / टाइल\)/, load: "सबसे भारी ट्रैफ़िक: स्कूटर और बाइक", other: "डिलीवरी: ऐसी जगह जो सूची में नहीं है", town: "डिलीवरी: Itarsi", city: "डिलीवरी: इंदौर" } })) {
  test(`messages ${lang}: no area, a very small one, tiles, the load and a town that is not in the list`, async ({ page }) => {
    if (lang === "hi") await page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
    await page.goto(""); await expect(page.locator("html")).toHaveAttribute("lang", lang); await page.locator("#studio").scrollIntoViewIfNeeded();
    const design = () => page.locator("#sSend").getAttribute("href").then(text);
    await page.locator("#sArea").fill(""); await expect.poll(design).toContain(L.noArea); expect(await design()).toContain(L.colours); expect(await design()).not.toMatch(/\d/);
    await page.locator("#sArea").fill("1"); await expect.poll(design).toMatch(/: 1 /); expect(await design()).not.toMatch(/ -?0\b/); expect(await page.locator("#sSplit").innerText()).not.toMatch(/(^|\s)0(\s|$)/);
    await page.locator("#ss-tiles").click(); await page.locator("#sArea").fill("1200"); await expect.poll(design).toMatch(L.tiles);
    await page.locator("#lt-1").click(); await page.locator("#loadToQuote").click(); await next(page); await page.locator("#qa-1000").click(); await next(page); await next(page);
    await expect(page.locator("#qTown")).toBeHidden(); await page.locator("#qCity").selectOption("Other (tell us)"); await expect(page.locator("#qTown")).toBeVisible();
    await next(page); await expect(page.locator("#qSummary > div")).toHaveCount(2); await next(page); let m = await message(page); expect(m).toContain(L.load); expect(m).toContain(L.other); if (lang === "hi") expect(m.replace("Satyam Pavers", "")).not.toMatch(/[A-Za-z]{3}/);
    await page.locator("#qBack").click(); await page.locator("#qTown").fill("Itarsi <b>1</b>"); await next(page);
    await expect(page.locator("#qSummary")).toContainText("Itarsi <b>1</b>"); await expect(page.locator("#qSummary")).toContainText(lang === "hi" ? "डिलीवरी की जगह" : "your delivery town"); await next(page); expect(await message(page)).toContain(L.town);
    await page.locator("#qBack").click(); await page.locator("#qCity").selectOption("Indore"); await expect(page.locator("#qTown")).toBeHidden(); await next(page); await next(page);
    m = await message(page); expect(m).toContain(L.city); expect(m).not.toContain("Itarsi");
  });
}

test("going back to the first question keeps the keyboard on the answer", async ({ page }) => {
  await page.goto(""); await page.locator("#quote").scrollIntoViewIfNeeded(); await page.locator("#qu-parking").click(); await next(page); await page.locator("#qa-1000").click(); await next(page);
  await page.locator("#qBack").focus(); await page.keyboard.press("Enter"); await expect(page.locator("#qBack")).toBeFocused();
  await page.keyboard.press("Enter"); await expect(page.locator("#qu-parking")).toBeFocused();
});

for (const [path, line] of [["contact/", "Area (sq ft): "], ["hi/contact/", "एरिया (वर्ग फ़ुट): "]]) {
  test(`/${path}: an area that cannot be right is not sent`, async ({ page }) => {
    await page.goto(path); const f = page.locator("form.enq"), area = f.locator('[name="area"]'), send = f.locator("button[type=submit]"), sent = () => page.evaluate(() => window.__wa.length);
    await f.locator('[name="name"]').fill("Asha Name");
    for (const v of ["-5", "0", "99999999"]) { await area.fill(v); await send.click(); await expect(area).toBeFocused(); expect(await sent(), v).toBe(0); }
    await area.fill(""); await send.click(); expect(await message(page)).not.toContain(line);
    await area.fill("600"); await send.click(); expect(await message(page)).toContain(line + "600");
    await area.fill("-600"); await expect(f.locator(".enq-done pre")).not.toContainText("600");
  });
}

test("kerb stones and a note go into the enquiry", async ({ page }) => {
  await page.goto(""); await page.locator("#quote").scrollIntoViewIfNeeded(); await page.locator("#qu-colony").click(); await next(page); await page.locator("#qa-5000").click(); await next(page);
  await page.getByText("I also need kerb stones").click(); await next(page); await next(page);
  await page.locator("#qNote").fill("Two gates, need by 10 March"); await next(page);
  const m = await message(page); expect(m).toContain("Also needed: kerb stones"); expect(m).toContain("Notes: Two gates, need by 10 March");
  await page.locator("#qBack").click(); await page.locator("#qBack").click(); await page.getByText("I also need kerb stones").click(); await next(page); await next(page); await page.locator("#qNote").fill(""); await next(page);
  const plain = await message(page); expect(plain).not.toContain("kerb"); expect(plain).not.toContain("Notes");
});

test("architect: no block is chosen beforehand; a name and a block are asked for", async ({ page }) => {
  await page.goto(""); await page.locator("#mode-architect").click(); await page.locator("#kitForm").scrollIntoViewIfNeeded();
  expect(await chosen(page, "#kProducts")).toEqual([]); const send = page.locator("#kitForm button[type=submit]");
  await send.click(); await expect(page.locator("#toast")).toHaveText("Please add your name"); await expect(page.locator("#kName")).toBeFocused();
  await page.locator("#kName").fill("Asha Name"); await send.click(); await expect(page.locator("#toast")).toHaveText("Pick at least one block"); expect(await page.evaluate(() => window.__wa.length)).toBe(0);
  await page.locator("#kp-cosmic").click(); await send.click();
  expect(await message(page)).toBe("Hello Satyam Pavers, I'm an architect and would like to see samples.\nName: Asha Name\nProducts: Cosmic");
  await expect(page.locator("#dimRows a")).toHaveCount(14);
});

test("every section of the home page starts at the same left edge", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 }); await page.goto("");
  const left = await page.evaluate(() => [...document.querySelectorAll("main > section .wrap")].filter(w => w.offsetWidth && !w.closest(".hero")).map(w => [w.closest("section").id || w.closest("section").className, Math.round(w.getBoundingClientRect().left), Math.round(w.getBoundingClientRect().width)]));
  expect(left.length).toBeGreaterThan(9); for (const [id, x, w] of left) expect([id, x, w]).toEqual([id, left[0][1], left[0][2]]);
});

test.describe("phone", () => {
  test.use({ viewport: { width: 412, height: 915 }, isMobile: true, hasTouch: true });
  for (const path of ["", "#hi", "products/", "products/zig-zag-paver-blocks/", "hi/products/zig-zag-paver-blocks/", "uses/paver-blocks-for-driveway/", "hi/contact/"]) {
    test(`no text smaller than 12 px, drawings included: /${path}`, async ({ page }) => {
      if (path === "#hi") await page.addInitScript(() => localStorage.setItem("sp.lang", "hi"));
      await page.goto(path); await page.waitForTimeout(500);
      expect(await page.evaluate(() => {
        const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (w.nextNode()) {
          const e = w.currentNode.parentElement, t = w.currentNode.nodeValue.trim(), b = e.getBoundingClientRect();
          if (!t || !b.width || !b.height || /^(SCRIPT|STYLE|NOSCRIPT|TITLE)$/i.test(e.tagName)) continue;
          let s = parseFloat(getComputedStyle(e).fontSize); if (e.ownerSVGElement) { const m = e.getScreenCTM(); s *= Math.hypot(m.b, m.d); }
          if (s < 11.95) out.push(s.toFixed(1) + " " + t.slice(0, 30));
        }
        return out;
      })).toEqual([]);
    });
  }
  test("turning the phone keeps the enquiry on the screen", async ({ page }) => {
    await page.goto(""); await page.locator("#qForm").scrollIntoViewIfNeeded(); await page.waitForTimeout(600);
    await page.locator("#qu-drive").click(); await next(page); await page.locator("#qa-1000").click(); await page.waitForTimeout(500);
    for (const [width, height] of [[915, 412], [412, 915]]) {
      await page.setViewportSize({ width, height }); await page.waitForTimeout(1300);
      const r = await page.evaluate(() => { const b = document.querySelector("#qAreaChips").getBoundingClientRect(); return { top: b.top, bottom: b.bottom, h: innerHeight }; });
      expect(r.bottom, width + "px").toBeGreaterThan(0); expect(r.top, width + "px").toBeLessThan(r.h);
    }
  });
});

for (const [width, height] of [[667, 375], [740, 360], [844, 390], [932, 430]]) {
  test(`studio on a phone held sideways ${width}x${height}: the whole drawing and the controls are visible together`, async ({ page }) => {
    await page.setViewportSize({ width, height }); await page.goto(""); await page.evaluate(() => scrollTo({ top: document.querySelector("#sField").getBoundingClientRect().top + scrollY - innerHeight * .4, behavior: "instant" })); await page.waitForTimeout(400);
    const r = await page.evaluate(() => { const b = s => document.querySelector(s).getBoundingClientRect(), bar = document.querySelector(".mbar"); return { stage: b(".stagebox").toJSON(), dots: b("#sField").toJSON(), head: b("header.top").bottom, low: bar.offsetHeight ? b(".mbar").top : innerHeight }; });
    expect(r.stage.top).toBeGreaterThanOrEqual(r.head - 1); expect(r.stage.bottom).toBeLessThanOrEqual(r.low + 1); expect(r.stage.height).toBeGreaterThan(180); expect(r.dots.left).toBeGreaterThanOrEqual(r.stage.right);
  });
}
