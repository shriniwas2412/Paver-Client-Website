/* Satyam Pavers core script, loaded on every page: navigation, language and theme buttons, enquiry forms, tracking.
   Contact details come from window.SP_CONTACT (an inline script in <head>, written by tools/sitegen/shell.py).
   The home page also loads home.js (pattern studio, paving engine, compare), which uses window.SP below.
   Pages load the minified copy (core.min.js), written by tools/sitegen/minify.py on every build. */
(function(){
"use strict";
/* ---------- basics ---------- */
const C = window.SP_CONTACT, WA = C.wa;
const ROOT = document.documentElement.dataset.root || "";
const waLink = t => "https://wa.me/" + WA + "?text=" + encodeURIComponent(t);
const $ = id => document.getElementById(id);
const fmt = v => Math.round(v).toLocaleString("en-IN");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const store = { get(k){ try{ return localStorage.getItem("sp."+k); }catch(e){ return null; } },
                set(k,v){ try{ localStorage.setItem("sp."+k,v); }catch(e){} } };
/* WhatsApp in a new tab; in this tab only when the browser refuses a new one (with "noopener" the browser would not tell us) */
function openWa(url, stay){ const w=window.open(url,"_blank"); if(w){ try{ w.opener=null; }catch(e){} } else if(!stay) location.href=url; }
function toast(msg){ const t=$("toast"); t.textContent=msg; t.hidden=false; clearTimeout(toast.h); toast.h=setTimeout(()=>t.hidden=true,2200); }
document.querySelectorAll("[data-wa]").forEach(a => a.href = waLink(a.dataset.wa));
function press(group, el){ group.querySelectorAll("[aria-pressed]").forEach(b => b.setAttribute("aria-pressed", b===el)); }

/* ---------- i18n ---------- */
/* strings shared by every page; home.js adds the home-page strings to this object */
const HI = {
  "nav.studio":"पैटर्न स्टूडियो","nav.products":"उत्पाद","nav.bhopal":"भोपाल","nav.mandideep":"मंडीदीप","nav.load":"भार गाइड","nav.visit":"विज़िट","nav.quote":"पूछताछ भेजें",
  "nav.uses":"उपयोग के हिसाब से","nav.guides":"गाइड","nav.about":"हमारे बारे में","nav.factory":"फ़ैक्ट्री","nav.delivery":"डिलीवरी एरिया","nav.mp":"मध्य प्रदेश",
  "nav.desk.home":"होम गाइड","nav.desk.builder":"सप्लाई डेस्क","nav.desk.architect":"स्पेक डेस्क",
  "mode.label":"मैं हूँ","mode.home":"घर मालिक","mode.builder":"बिल्डर","mode.architect":"आर्किटेक्ट",
  "bar.quote":"पूछताछ फ़ॉर्म"
};
const EN = {"q.send":"Send enquiry", "q.next":"Next", "q.back":"Back"};
document.querySelectorAll("[data-i18n]").forEach(el => { if(!EN[el.dataset.i18n]) EN[el.dataset.i18n] = el.textContent; });
const ALT = document.documentElement.dataset.alt;
/* the home page starts in English and changes when its Hindi file has arrived (home.js) */
const HOME = document.body.classList.contains("home");
let LANG = ALT ? (document.documentElement.lang==="hi" ? "hi" : "en") : (!HOME && store.get("lang")==="hi" ? "hi" : "en");
if(ALT && LANG==="hi" && !store.get("lang")) store.set("lang","hi");   /* a reader of the Hindi pages gets the home page in Hindi too */
const L = (en, hi) => ALT && LANG==="hi" ? hi : en;   /* on the home page home-hi.js changes the words */
let MODE = ["home","builder","architect"].includes(store.get("mode")) ? store.get("mode") : "home";
function t(k){ return (LANG==="hi" && HI[k]) || EN[k] || k; }
/* hooks the home page sets: onText runs at the end of applyText, prepare fetches the page's Hindi, onLang runs after an in-page language switch */
const SP = window.SP = {C, ROOT, $, waLink, openWa, fmt, reduce, store, toast, press, t, HI, track, applyText, setLang,
  lang: () => LANG, mode: () => MODE, onText: null, onLang: null, prepare: null};
function applyText(){
  document.documentElement.lang = LANG==="hi" ? "hi" : "en";
  document.querySelectorAll("[data-i18n]").forEach(el => { const k=el.dataset.i18n; if(k.startsWith("nav.desk")) return; el.textContent=t(k); });
  if(SP.onText) SP.onText(LANG, MODE);
  const dk="nav.desk."+MODE; $("navDesk2").textContent = LANG==="hi" ? HI[dk] : ({home:"Home guide",builder:"Supply desk",architect:"Spec desk"})[MODE];
  $("langBtn").textContent = LANG==="hi" ? "EN" : "हिं";
  $("langBtn2").textContent = LANG==="hi" ? "English" : "हिंदी";
  if(HOME){ const a = document.querySelector(".foot-who a[hreflang]"); a.lang = LANG==="hi" ? "en" : "hi"; a.textContent = LANG==="hi" ? "Read in English" : "हिंदी में पढ़ें"; }
  $("langBtn").setAttribute("aria-label", LANG==="hi" ? "EN, switch language to English" : "हिं, switch language to Hindi");
}
function setMode(m, quiet){
  MODE=m; store.set("mode",m); document.body.dataset.mode=m;
  if($("modeSeg")) press($("modeSeg"), $("mode-"+m)); press($("modeSeg2"), $("mode2-"+m)); applyText();
  if(!quiet) toast(({home:L("Showing the homeowner view","घर मालिक वाला पेज दिख रहा है"),builder:L("Showing the builder view","बिल्डर वाला पेज दिख रहा है"),architect:L("Showing the architect view","आर्किटेक्ट वाला पेज दिख रहा है")})[m]);
}
[$("modeSeg"),$("modeSeg2")].filter(Boolean).forEach(g=>g.addEventListener("click", e => { const b=e.target.closest("[data-mode]"); if(b) setMode(b.dataset.mode); }));
function setLang(to){ if(to===LANG) return; LANG = to; applyText(); if(SP.onLang) SP.onLang(to); }
function toggleLang(){
  const to = LANG==="hi" ? "en" : "hi"; store.set("lang", to); if(ALT){ location.href = ALT; return; }
  if(to==="en" || !SP.prepare){ setLang(to); return; }
  const slow = setTimeout(() => toast("हिंदी खुल रही है…"), 400);   /* home page: its Hindi has to arrive first */
  SP.prepare().then(() => setLang("hi"), () => { store.set("lang","en"); toast("Hindi did not load. Please try again."); }).finally(() => clearTimeout(slow));
}
$("langBtn").addEventListener("click", toggleLang);
$("langBtn2").addEventListener("click", toggleLang);
/* the home page changes its words in place, so its language link in the footer does what the header button does */
const footLang = HOME && document.querySelector(".foot-who a[hreflang]");
if(footLang) footLang.addEventListener("click", e => { if(e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); toggleLang(); });
/* phone menu */
$("menuBtn").addEventListener("click", () => $("menu").showModal());
/* "Delivery areas" disclosure in the header: closes on Escape (focus returns to its button), on an outside click and when focus leaves it */
const more = document.querySelector("nav.menu .menu-more");
if(more){
  more.addEventListener("keydown", e => { if(e.key==="Escape" && more.open){ more.open=false; more.querySelector("summary").focus(); } });
  document.addEventListener("click", e => { if(more.open && !more.contains(e.target)) more.open=false; });
  more.addEventListener("focusout", e => { if(more.open && e.relatedTarget && !more.contains(e.relatedTarget)) more.open=false; });
}
$("menu").querySelectorAll(".sheet-nav a").forEach(a => a.addEventListener("click", () => $("menu").close()));
/* every dialog closes on its close button or a click on the backdrop */
document.querySelectorAll("dialog").forEach(d=>{ d.addEventListener("click", e=>{ if(e.target===d || e.target.closest("[data-close]")) d.close(); }); });

/* theme: explicit choice sets data-theme; otherwise follows the system */
function isDark(){ const a=document.documentElement.dataset.theme; return a ? a==="dark" : matchMedia("(prefers-color-scheme: dark)").matches; }
function syncThemeBtn(){ const d=isDark(); $("themeBtn").innerHTML='<svg><use href="#'+(d?"sun":"moon")+'"/></svg>'; $("themeBtn").setAttribute("aria-label", d?L("Switch to light mode","लाइट मोड चालू करें"):L("Switch to dark mode","डार्क मोड चालू करें")); $("themeBtn2").textContent = d ? L("Light mode","लाइट मोड") : L("Dark mode","डार्क मोड"); }
const savedTheme = store.get("theme"); if(savedTheme==="dark"||savedTheme==="light") document.documentElement.dataset.theme=savedTheme;
function toggleTheme(){ const n=isDark()?"light":"dark"; document.documentElement.dataset.theme=n; store.set("theme",n); syncThemeBtn(); }
$("themeBtn").addEventListener("click", toggleTheme);
$("themeBtn2").addEventListener("click", toggleTheme);
syncThemeBtn();

/* ---------- shared: enquiry form, copy number ---------- */
/* the enquiry form (contact page and location pages) composes a WhatsApp message; nothing is sent until the visitor presses send there */
/* analytics: only when a GA4 or Clarity id is set in tools/sitegen/config.py (GA4_ID, CLARITY_ID). The head then carries
   window.SP_ANALYTICS; the scripts load after the page has loaded and an idle moment, so they never delay first paint. */
const AN = window.SP_ANALYTICS;
if(AN){
  window.dataLayer = window.dataLayer || [];
  if(AN.ga4) window.gtag = function(){ dataLayer.push(arguments); };   /* events queue here until gtag.js arrives */
  if(AN.clarity) window.clarity = window.clarity || function(){ (window.clarity.q = window.clarity.q || []).push(arguments); };
  const loadAn = () => {
    const add = src => { const s=document.createElement("script"); s.async=true; s.src=src; document.head.appendChild(s); };
    if(AN.ga4){ gtag("js", new Date()); gtag("config", AN.ga4); add("https://www.googletagmanager.com/gtag/js?id="+encodeURIComponent(AN.ga4)); }
    if(AN.clarity) add("https://www.clarity.ms/tag/"+encodeURIComponent(AN.clarity));
  };
  const idle = () => (window.requestIdleCallback ? requestIdleCallback(loadAn, {timeout:4000}) : setTimeout(loadAn, 1500));
  if(document.readyState==="complete") idle(); else addEventListener("load", idle);
}
function track(name, extra){ try{ if(AN && AN.ga4) gtag("event", name, extra||{}); if(AN && AN.clarity) clarity("event", name); }catch(e){} }
document.addEventListener("click", e=>{ const a=e.target.closest("a"); if(!a) return;
  if(a.href.includes("wa.me/")) track("whatsapp_click"); else if(a.href.startsWith("mailto:")) track("email_click"); });
const ENQ_T = {
  en:{hello:"Hello Satyam Pavers, here is my enquiry.", name:"Name", product:"Product", area:"Area (sq ft)", city:"Site location", message:"Details", need:"Please add your name", badArea:"Please check the area in sq ft", done:"Your enquiry is ready", lead:"WhatsApp should open with this message. If it didn't, use one of these:",
      wa:"Open WhatsApp", copy:"Copy message", copied:"Copied. Paste it in WhatsApp.", nocopy:"Could not copy. Press and hold the message to copy it.", mail:"Send by email"},
  hi:{hello:"नमस्ते Satyam Pavers, मेरी पूछताछ यह है।", name:"नाम", product:"ब्लॉक", area:"एरिया (वर्ग फ़ुट)", city:"साइट की जगह", message:"और जानकारी", need:"कृपया अपना नाम लिखें", badArea:"कृपया एरिया (वर्ग फ़ुट में) जाँच लें", done:"आपकी पूछताछ तैयार है", lead:"WhatsApp इस मैसेज के साथ खुलना चाहिए। न खुले तो इनमें से कोई तरीका अपनाएँ:",
      wa:"WhatsApp खोलें", copy:"मैसेज कॉपी करें", copied:"कॉपी हो गया। WhatsApp में पेस्ट करें।", nocopy:"कॉपी नहीं हुआ। मैसेज को दबाकर रखें और कॉपी करें।", mail:"ईमेल से भेजें"} };
const esc = t => String(t).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[c]);
document.querySelectorAll("form.enq").forEach(f => {
  const T = ENQ_T[f.dataset.lang==="hi" ? "hi" : "en"], box = f.querySelector(".enq-done");
  const v = n => { const x=f.elements[n], s=x && x.value.trim(); return s ? (x.selectedOptions ? x.selectedOptions[0].text : s) : ""; };
  const areaOk = () => { const a=f.elements.area; return !a || !a.validity.badInput && (!a.value || +a.value>=1 && +a.value<=5e6); };   /* up to 50 lakh sq ft, as on the home page */
  const text = () => [T.hello].concat(["name","product","area","city","message"].filter(n => v(n) && (n!=="area" || areaOk())).map(k => T[k]+": "+v(k))).join("\n");
  /* the box under the form has the same message, for when WhatsApp did not open; it follows later changes in the form */
  function fill(){ const m = text();
    box.innerHTML = '<b>'+T.done+'</b><p>'+T.lead+'</p><pre>'+esc(m)+'</pre><div class="row2">'+
      '<a class="btn btn-wa" href="'+esc(waLink(m))+'" target="_blank" rel="noopener">'+T.wa+'</a>'+
      '<button type="button" class="btn btn-line" data-copy-msg>'+T.copy+'</button>'+
      (C.email ? '<a class="btn btn-line" href="mailto:'+esc(C.email)+'?subject='+encodeURIComponent("Paver enquiry")+'&body='+encodeURIComponent(m)+'">'+T.mail+'</a>' : '')+'</div>'; }
  f.addEventListener("submit", e => { e.preventDefault();
    if(!v("name")){ toast(T.need); f.elements.name.focus(); return; }
    if(!areaOk()){ toast(T.badArea); f.elements.area.focus(); return; }
    track("enquiry_submit", {page: location.pathname});
    if(box){ box.removeAttribute("aria-live"); fill(); box.hidden = false; }
    openWa(waLink(text()), !!box);   /* the box shows the same link */
    if(box) box.focus(); });
  if(!box) return;
  f.addEventListener("input", () => { if(box.hidden) return; box.setAttribute("aria-live","off"); if(v("name")) fill(); else box.hidden = true; });   /* "off": a screen reader is not read the whole message at every key */
  box.addEventListener("click", e => { if(!e.target.closest("[data-copy-msg]")) return;
    const no = () => toast(T.nocopy); try{ navigator.clipboard.writeText(text()).then(() => toast(T.copied), no); }catch(err){ no(); } });
});
document.querySelectorAll("[data-copy]").forEach(b => { const label = b.textContent; b.addEventListener("click", () => {
  const done = () => { b.textContent = L("Copied","कॉपी हो गया"); setTimeout(() => b.textContent = label, 1800); };
  try{ navigator.clipboard.writeText(C.display).then(done, () => toast(C.display)); }catch(e){ toast(C.display); } }); });

/* ---------- reels: [data-reel] rows scroll natively (swipe, trackpad, keyboard); a mouse can drag them, and the arrow
   buttons step through them. Without JavaScript they stay plain scrolling rows. ---------- */
const REEL_T = {en:{prev:"Previous", next:"Next", products:"products", photos:"photos"}, hi:{prev:"पिछला", next:"अगला", products:"उत्पाद", photos:"फ़ोटो"}};
function reel(el){
  const nav = document.querySelector('.reel-nav[data-for="'+el.id+'"]'), hi = document.documentElement.lang==="hi", T = REEL_T[hi?"hi":"en"], what = T[el.dataset.reel] || "";
  const items = () => [...el.children].filter(c => !c.hidden && c.offsetWidth);
  const lead = () => parseFloat(getComputedStyle(el).paddingLeft) || 0;
  const max = () => el.scrollWidth - el.clientWidth;
  let prev, next, count, line;
  if(nav){
    const arrow = d => '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+d+'"/></svg>';
    nav.innerHTML = '<span class="reel-count" aria-hidden="true"></span><span style="display:flex;gap:10px"><button type="button" aria-controls="'+el.id+'" aria-label="'+T.prev+" "+what+'">'+arrow("M15 5l-7 7 7 7")+'</button><button type="button" aria-controls="'+el.id+'" aria-label="'+T.next+" "+what+'">'+arrow("M9 5l7 7-7 7")+'</button></span>';
    nav.hidden = false; count = nav.querySelector(".reel-count"); [prev, next] = nav.querySelectorAll("button");
    prev.addEventListener("click", () => go(-1)); next.addEventListener("click", () => go(1));
    const w = document.createElement("div"); w.className = "wrap"; w.innerHTML = '<div class="reel-line"><i></i></div>'; el.after(w); line = w.querySelector("i");
  }
  const starts = it => { const p = lead(); return it.map(i => Math.min(i.offsetLeft - p, max())); };
  function to(left){ el.scrollTo({left, behavior: reduce ? "auto" : "smooth"}); }
  /* one press moves by the cards that are fully in view, less one, so the last card seen stays in sight */
  function go(dir){
    const it = items(); if(!it.length) return;
    const st = starts(it), x = el.scrollLeft, view = el.clientWidth - lead();
    let i = 0; st.forEach((v,k) => { if(v <= x + 8) i = k; });
    const n = Math.max(1, Math.floor(view / (it[i].offsetWidth + 24)) - 1);
    to(st[Math.max(0, Math.min(it.length-1, i + dir*n))]);
  }
  let raf = 0, used = false;
  function sync(){ raf = 0;
    const it = items(), x = el.scrollLeft, m = max();
    if(!it.length) return;
    const right = x + el.clientWidth; let seen = 1;
    it.forEach((c,k) => { if(c.offsetLeft + c.offsetWidth*.7 <= right) seen = k+1; });
    if(x >= m-4) seen = it.length;
    if(x > 4) used = true;
    it.slice(0, seen + (used ? 3 : 1)).forEach(c => c.classList.add("near"));   /* pictures load a little ahead of the visitor */
    if(!nav) return;
    nav.classList.toggle("still", m <= 4); line.parentElement.classList.toggle("still", m <= 4);   /* everything fits: nothing to step through */
    count.textContent = seen+" / "+it.length;
    prev.setAttribute("aria-disabled", x <= 4); next.setAttribute("aria-disabled", x >= m-4);
    line.style.transform = "scaleX("+Math.max(.04, seen/it.length)+")";
  }
  const ask = () => { if(!raf) raf = requestAnimationFrame(sync); };
  el.addEventListener("scroll", ask, {passive:true}); addEventListener("resize", ask); addEventListener("load", ask); sync();
  el.addEventListener("keydown", e => { if(e.target !== el) return; if(e.key==="ArrowRight"){ e.preventDefault(); go(1); } if(e.key==="ArrowLeft"){ e.preventDefault(); go(-1); } });
  /* mouse drag; touch and trackpads scroll natively */
  let down = false, moved = false, x0 = 0, s0 = 0, vx = 0, lx = 0, lt = 0;
  el.addEventListener("dragstart", e => e.preventDefault());
  el.addEventListener("pointerdown", e => { if(e.pointerType!=="mouse" || e.button) return; down = true; moved = false; x0 = lx = e.clientX; s0 = el.scrollLeft; vx = 0; lt = e.timeStamp; });
  addEventListener("pointermove", e => { if(!down) return;
    const dx = e.clientX - x0; if(!moved && Math.abs(dx) < 6) return;
    if(!moved){ moved = true; el.classList.add("drag"); }
    const dt = Math.max(1, e.timeStamp - lt); vx = .7*vx + .3*(lx - e.clientX)/dt; lx = e.clientX; lt = e.timeStamp; el.scrollLeft = s0 - dx; });
  function up(){ if(!down) return; down = false; if(!moved) return;
    const aim = el.scrollLeft + vx*260, st = starts(items());
    to(st.reduce((a,b) => Math.abs(b-aim) < Math.abs(a-aim) ? b : a, st[0]));
    setTimeout(() => { el.classList.remove("drag"); moved = false; }, reduce ? 0 : 420); }
  addEventListener("pointerup", up); addEventListener("pointercancel", up);
  el.addEventListener("click", e => { if(moved){ e.preventDefault(); e.stopPropagation(); } }, true);
  return {sync: ask, reset(){ el.scrollLeft = 0; ask(); }};
}
SP.reels = {}; document.querySelectorAll("[data-reel]").forEach(el => { SP.reels[el.id] = reel(el); });

/* ---------- photo viewer ---------- */
/* pictures swipe natively; this adds thumbnails, arrows, colours, large view */
document.querySelectorAll("[data-pv]").forEach(pv => {
  const all = s => [...pv.querySelectorAll(s)], one = s => pv.querySelector(s);
  const row = one(".pv-row"), strip = one(".pv-t"), box = one("dialog"), big = box.querySelector("img");
  const slides = all(".pv-s"), thumbs = all(".pv-t button"), chips = all(".pv-c button"), N = slides.length;
  let cur = 0, moving = false, rest = 0, width = 0, touch = null;
  const move = (el, left, now) => el.scrollTo({left, behavior: now || reduce ? "instant" : "smooth"});
  const step = () => N > 1 ? slides[1].offsetLeft - slides[0].offsetLeft : 1;
  const link = i => slides[i].querySelector("a");
  function show(){
    const im = slides[cur].querySelector("img"), src = link(cur).href;
    if(big.src !== src){ big.removeAttribute("src"); big.src = src; }
    big.alt = im.alt; big.style.setProperty("--a", im.getAttribute("width") / im.getAttribute("height"));
    box.querySelector("p").textContent = slides[cur].querySelector("figcaption").textContent;
  }
  function mark(i){
    cur = i;
    all(".pv-n").forEach(n => n.textContent = (i+1) + " / " + N);
    all(".pv-prev").forEach(b => b.setAttribute("aria-disabled", i === 0));
    all(".pv-next").forEach(b => b.setAttribute("aria-disabled", i === N-1));
    thumbs.forEach((b,k) => { b.setAttribute("aria-current", k === i); b.tabIndex = k === i ? 0 : -1; });   /* one Tab stop; arrow keys move along */
    chips.forEach(b => b.setAttribute("aria-pressed", +b.dataset.i === i));
    slides.forEach((s,k) => { link(k).tabIndex = k === i ? 0 : -1; if(Math.abs(k - i) < 2) s.classList.add("near"); });
    const t = thumbs[i]; move(strip, t.offsetLeft - (strip.clientWidth - t.offsetWidth) / 2);
    if(box.open) show();
  }
  const at = () => Math.max(0, Math.min(N-1, Math.round(row.scrollLeft / step())));
  function settle(){ moving = false; if(at() !== cur) mark(at()); }
  function go(i, now){ i = Math.max(0, Math.min(N-1, i));
    if(Math.abs(row.scrollLeft - i * step()) > 2){ moving = true; move(row, i * step(), now || Math.abs(i - at()) > 2); clearTimeout(rest); rest = setTimeout(settle, 200); }
    mark(i); }
  mark(at());
  /* pictures passed while a button is moving the row are not marked */
  row.addEventListener("scroll", () => { clearTimeout(rest); rest = setTimeout(settle, 120); if(!moving && at() !== cur) mark(at()); }, {passive:true});
  ["pointerdown","wheel","touchstart"].forEach(t => row.addEventListener(t, () => moving = false, {passive:true}));
  new ResizeObserver(() => { if(row.clientWidth !== width){ width = row.clientWidth; go(cur, true); } }).observe(row);
  pv.addEventListener("click", e => {
    const b = e.target.closest("button"), a = e.target.closest(".pv-f");
    if(a && !(e.ctrlKey || e.metaKey || e.shiftKey)){ e.preventDefault(); box.showModal(); show(); }
    else if(box.open && (!b && e.target !== big && !e.target.closest("p") || b && b.matches(".pv-x"))) box.close();
    else if(!b) return;
    else if(b.matches(".pv-prev,.pv-next")) go(cur + (b.matches(".pv-next") ? 1 : -1), box.open);
    else if(b.dataset.i) go(+b.dataset.i);
    else if(thumbs.includes(b)) go(thumbs.indexOf(b));
  });
  pv.addEventListener("keydown", e => {
    const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
    if(!d || e.altKey || e.ctrlKey || e.metaKey) return;
    e.preventDefault(); const inRow = row.contains(e.target), inStrip = strip.contains(e.target); go(cur + d, box.open);
    if(inRow) link(cur).focus({preventScroll:true}); if(inStrip) thumbs[cur].focus({preventScroll:true});
  });
  box.addEventListener("close", () => link(cur).focus({preventScroll:true}));
  /* one-finger swipe in the large view; two fingers can still zoom */
  box.addEventListener("touchstart", e => touch = e.touches.length === 1 ? e.touches[0].clientX : null, {passive:true});
  box.addEventListener("touchend", e => { if(touch === null || (window.visualViewport?.scale > 1.05)) return;
    const dx = e.changedTouches[0].clientX - touch; if(Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1), true); });
});
/* ---------- end photo viewer ---------- */

/* ---------- turning the phone ---------- */
/* The width changes the height of everything above, so the page would jump to another part. Remember what is in the middle of
   the screen (and its parents, in case it is hidden in the other layout) and bring it back there. */
(() => { let width = innerWidth, seen = [], hold = false, rest = 0, timers = [];
  const line = () => innerHeight*.4;
  function note(){ if(hold || innerWidth !== width) return; seen = []; if(scrollY < 40) return;
    let e = document.elementsFromPoint(innerWidth/2, line()).find(x => x.closest("main,footer"));
    for(let x = e; x && x !== document.body; x = x.parentElement) if(/sticky|fixed/.test(getComputedStyle(x).position)) e = x.parentElement;   /* what stays in place on the screen says nothing about the scroll position */
    for(let x = e; x && x !== document.body; x = x.parentElement){ const r = x.getBoundingClientRect(); if(r.height) seen.push([x, (line()-r.top)/r.height]); } }
  function back(){ const q = seen.find(([x]) => x.isConnected && x.offsetHeight); if(!q) return;
    const r = q[0].getBoundingClientRect(), d = r.top + q[1]*r.height - line(); if(Math.abs(d) > 3) scrollBy({top:d, behavior:"instant"}); }
  function free(){ timers.forEach(clearTimeout); timers = []; if(hold){ hold = false; note(); } }
  const soon = () => { clearTimeout(rest); rest = setTimeout(note, 140); };
  addEventListener("scroll", soon, {passive:true}); addEventListener("click", soon); addEventListener("load", soon);
  addEventListener("resize", () => { if(innerWidth === width) return; width = innerWidth; hold = true; timers.forEach(clearTimeout); back();
    timers = [setTimeout(back, 120), setTimeout(back, 400), setTimeout(() => { back(); free(); }, 900)]; });
  ["touchstart","wheel","keydown"].forEach(t => addEventListener(t, free, {passive:true}));
})();

/* ---------- boot ---------- */
document.body.dataset.mode=MODE; if($("modeSeg")) press($("modeSeg"),$("mode-"+MODE)); press($("modeSeg2"),$("mode2-"+MODE)); applyText();
})();

/* maps: Google's scripts for one weigh more than the page, so a map comes only when the visitor is near it (maps_frame in tools/sitegen/util.py) */
document.querySelectorAll("[data-map]").forEach(d=>{
  const put=()=>{ const f=document.createElement("iframe"); f.title=d.dataset.title; f.referrerPolicy="no-referrer-when-downgrade"; f.src=d.dataset.map; d.append(f); };
  if(!("IntersectionObserver" in window)){ put(); return; }
  const io=new IntersectionObserver(es=>{ if(es.some(x=>x.isIntersecting)){ io.disconnect(); put(); } },{rootMargin:"150px 0px"}); io.observe(d); });

/* gentle reveal on scroll (content stays visible without JS or with reduced motion) */
document.documentElement.classList.add("js");
(()=>{ const els=document.querySelectorAll(".reveal"); if(!("IntersectionObserver" in window)){ els.forEach(x=>x.classList.add("in")); return; }
  const io=new IntersectionObserver(es=>es.forEach(en=>{ if(en.isIntersecting){ en.target.classList.add("in"); io.unobserve(en.target); } }),{rootMargin:"0px 0px 15% 0px"});
  els.forEach(x=>io.observe(x)); })();
