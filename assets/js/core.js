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
function toast(msg){ const t=$("toast"); t.textContent=msg; t.hidden=false; clearTimeout(toast.h); toast.h=setTimeout(()=>t.hidden=true,2200); }
document.querySelectorAll("[data-wa]").forEach(a => a.href = waLink(a.dataset.wa));
function press(group, el){ group.querySelectorAll("[aria-pressed]").forEach(b => b.setAttribute("aria-pressed", b===el)); }

/* ---------- i18n ---------- */
/* strings shared by every page; home.js adds the home-page strings to this object */
const HI = {
  "nav.studio":"पैटर्न स्टूडियो","nav.products":"उत्पाद","nav.bhopal":"भोपाल","nav.mandideep":"मंडीदीप","nav.load":"भार गाइड","nav.visit":"विज़िट","nav.quote":"पूछताछ भेजें",
  "nav.uses":"उपयोग अनुसार","nav.guides":"गाइड","nav.about":"हमारे बारे में","nav.factory":"फ़ैक्टरी","nav.delivery":"डिलीवरी एरिया","nav.mp":"मध्य प्रदेश",
  "nav.desk.home":"होम गाइड","nav.desk.builder":"सप्लाई डेस्क","nav.desk.architect":"स्पेक डेस्क",
  "mode.label":"मैं हूँ","mode.home":"घर मालिक","mode.builder":"बिल्डर","mode.architect":"आर्किटेक्ट",
  "bar.quote":"पूछताछ फ़ॉर्म"
};
const EN = {"q.send":"Send enquiry", "q.next":"Next", "q.back":"Back"};
document.querySelectorAll("[data-i18n]").forEach(el => { if(!EN[el.dataset.i18n]) EN[el.dataset.i18n] = el.textContent; });
const ALT = document.documentElement.dataset.alt;
let LANG = ALT ? (document.documentElement.lang==="hi" ? "hi" : "en") : (store.get("lang")==="hi" ? "hi" : "en");
let MODE = ["home","builder","architect"].includes(store.get("mode")) ? store.get("mode") : "home";
function t(k){ return (LANG==="hi" && HI[k]) || EN[k] || k; }
/* hooks the home page sets: onText runs at the end of applyText, onLang after an in-page language switch */
const SP = window.SP = {C, ROOT, $, waLink, fmt, reduce, store, toast, press, t, HI, track, applyText,
  lang: () => LANG, mode: () => MODE, onText: null, onLang: null};
function applyText(){
  document.documentElement.lang = LANG==="hi" ? "hi" : "en";
  document.querySelectorAll("[data-i18n]").forEach(el => { const k=el.dataset.i18n; if(k.startsWith("nav.desk")) return; el.textContent=t(k); });
  if(SP.onText) SP.onText(LANG, MODE);
  const dk="nav.desk."+MODE; $("navDesk2").textContent = LANG==="hi" ? HI[dk] : ({home:"Home guide",builder:"Supply desk",architect:"Spec desk"})[MODE];
  $("langBtn").textContent = LANG==="hi" ? "EN" : "हिं";
  $("langBtn2").textContent = LANG==="hi" ? "English" : "हिंदी";
  $("langBtn").setAttribute("aria-label", LANG==="hi" ? "EN, switch language to English" : "हिं, switch language to Hindi");
}
function setMode(m, quiet){
  MODE=m; store.set("mode",m); document.body.dataset.mode=m;
  if($("modeSeg")) press($("modeSeg"), $("mode-"+m)); press($("modeSeg2"), $("mode2-"+m)); applyText();
  if(!quiet) toast(({home:"Showing the homeowner view",builder:"Showing the builder view",architect:"Showing the architect view"})[m]);
}
[$("modeSeg"),$("modeSeg2")].filter(Boolean).forEach(g=>g.addEventListener("click", e => { const b=e.target.closest("[data-mode]"); if(b) setMode(b.dataset.mode); }));
function toggleLang(){ LANG = LANG==="hi"?"en":"hi"; store.set("lang",LANG); if(ALT){ location.href = ALT; return; } applyText(); if(SP.onLang) SP.onLang(); }
$("langBtn").addEventListener("click", toggleLang);
$("langBtn2").addEventListener("click", toggleLang);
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
function syncThemeBtn(){ const d=isDark(); $("themeBtn").innerHTML='<svg><use href="#'+(d?"sun":"moon")+'"/></svg>'; $("themeBtn").setAttribute("aria-label", d?"Switch to light mode":"Switch to dark mode"); $("themeBtn2").textContent = d ? "Light mode" : "Dark mode"; }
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
  en:{need:"Please add your name", done:"Your enquiry is ready", lead:"WhatsApp should open with this message. If it didn't, use one of these:",
      wa:"Open WhatsApp", copy:"Copy message", copied:"Copied. Paste it in WhatsApp.", mail:"Send by email"},
  hi:{need:"कृपया अपना नाम लिखें", done:"आपकी पूछताछ तैयार है", lead:"WhatsApp इस मैसेज के साथ खुलना चाहिए। न खुले तो इनमें से कोई तरीका अपनाएँ:",
      wa:"WhatsApp खोलें", copy:"मैसेज कॉपी करें", copied:"कॉपी हो गया। WhatsApp में पेस्ट करें।", mail:"ईमेल से भेजें"} };
const esc = t => String(t).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[c]);
document.querySelectorAll("form.enq").forEach(f=>f.addEventListener("submit", e=>{ e.preventDefault();
  const T=ENQ_T[f.dataset.lang==="hi"?"hi":"en"];
  const v=n=>(f.elements[n]&&f.elements[n].value.trim())||"";
  if(!v("name")){ toast(T.need); f.elements.name.focus(); return; }
  let m="Hello Satyam Pavers, here is my enquiry.\nName: "+v("name");
  [["product","Product"],["area","Area (sq ft)"],["city","Site location"],["message","Details"]].forEach(([k,l])=>{ if(v(k)) m+="\n"+l+": "+v(k); });
  track("enquiry_submit", {page: location.pathname});
  const url=waLink(m);
  const box=f.querySelector(".enq-done");
  if(box){
    box.innerHTML='<b>'+T.done+'</b><p>'+T.lead+'</p><pre>'+esc(m)+'</pre><div class="row2">'+
      '<a class="btn btn-wa" href="'+esc(url)+'" target="_blank" rel="noopener">'+T.wa+'</a>'+
      '<button type="button" class="btn btn-line" data-copy-msg>'+T.copy+'</button>'+
      (C.email ? '<a class="btn btn-line" href="mailto:'+esc(C.email)+'?subject='+encodeURIComponent("Paver enquiry")+'&body='+encodeURIComponent(m)+'">'+T.mail+'</a>' : '')+'</div>';
    box.hidden=false;
    box.querySelector("[data-copy-msg]").addEventListener("click", ()=>{ try{ navigator.clipboard.writeText(m).then(()=>toast(T.copied), ()=>toast(T.copied)); }catch(err){} });
  }
  const w=window.open(url,"_blank","noopener");
  if(!w && !box) location.href=url;
  if(box) box.focus(); }));
document.querySelectorAll("[data-copy]").forEach(b=>b.addEventListener("click", ()=>{
  const done=()=>{ b.textContent="Copied"; setTimeout(()=>b.textContent="Copy number",1800); };
  try{ navigator.clipboard.writeText(C.display).then(done, ()=>toast(C.display)); }catch(e){ toast(C.display); } }));

/* ---------- boot ---------- */
document.body.dataset.mode=MODE; if($("modeSeg")) press($("modeSeg"),$("mode-"+MODE)); press($("modeSeg2"),$("mode2-"+MODE)); applyText();
})();

/* gentle reveal on scroll (content stays visible without JS or with reduced motion) */
document.documentElement.classList.add("js");
(()=>{ const els=document.querySelectorAll(".reveal"); if(!("IntersectionObserver" in window)){ els.forEach(x=>x.classList.add("in")); return; }
  const io=new IntersectionObserver(es=>es.forEach(en=>{ if(en.isIntersecting){ en.target.classList.add("in"); io.unobserve(en.target); } }),{rootMargin:"0px 0px 15% 0px"});
  els.forEach(x=>io.observe(x)); })();
