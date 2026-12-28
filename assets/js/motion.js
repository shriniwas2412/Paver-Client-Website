/* Satyam Pavers motion script, home page only: the see-through header, the scroll scene "how a floor is built", and the scroll
   effects. Everything here is extra: the page is complete without it. It does nothing when <html> lacks the class "live"
   (set in the head unless the visitor asked for less motion or less data; see tools/sitegen/shell.py).
   GSAP, ScrollTrigger, SplitText and Lenis (assets/vendor/) are fetched after the page has loaded and are only needed for the effects
   at the end of this file. Pages load the minified copy (motion.min.js), written by tools/sitegen/minify.py on every build. */
(function(){
"use strict";
const SP = window.SP, H = document.documentElement;
if(!SP || !H.classList.contains("live")) return;
const {$, ROOT} = SP, small = matchMedia("(max-width:760px) and (min-height:501px)"), phone = small.matches;
const clamp = (v,a,b) => v<a ? a : v>b ? b : v;

/* ---------- header: clear over the photo, solid after it ---------- */
const bar = document.querySelector(".top"), hero = $("hero");
if(bar && hero){
  const set = () => bar.classList.toggle("clear", scrollY < 40);
  addEventListener("scroll", set, {passive:true}); set();
}

/* ---------- scene: 72 pictures (48 on phones) that follow the scroll ---------- */
const track = $("buildTrack"), pin = $("buildPin"), art = $("buildArt"), cv = $("buildCanvas");
if(track && cv && "IntersectionObserver" in window){
  /* where each numbered dot sits: x,y in thousandths of the picture, for soil, stone, sand, block, joint, at 13 even moments */
  const SPOTS = {
    phone: [781,726,742,618,705,567,638,490,515,395,777,745,740,634,703,579,637,497,516,393,771,763,735,649,700,591,636,504,517,393,762,778,728,662,695,602,633,512,519,396,751,794,720,675,689,613,630,520,520,399,737,815,708,692,680,627,624,530,522,403,720,837,695,710,670,641,618,540,522,406,708,852,685,720,663,650,613,545,523,407,697,864,676,729,656,656,609,549,523,407,687,878,669,738,651,663,606,552,524,407,683,906,666,755,650,676,606,559,528,410,688,959,674,781,660,696,615,568,538,419,708,1055,695,818,685,721,637,578,561,439],
    wide: [699,684,669,589,640,546,591,482,500,407,690,700,662,602,635,557,588,488,501,404,682,714,656,615,630,567,585,495,502,404,673,728,649,628,626,577,583,502,503,405,665,742,642,640,621,587,580,509,504,407,655,757,635,652,615,597,577,516,506,409,645,769,627,661,609,605,574,521,508,411,636,776,620,666,604,609,571,523,509,410,627,781,612,669,598,611,567,524,511,409,616,784,604,670,592,612,564,523,512,408,602,781,592,664,584,606,559,519,514,408,581,766,576,645,572,591,552,507,518,409,550,740,552,615,554,567,542,490,522,413]};
  const STEP = [0,.13,.34,.47,.78,1];            /* when each step of the text begins, along the picture sequence */
  const SHOW = [.10,.31,.45,.70,.88];            /* when each numbered dot appears */
  const lis = [...$("buildSteps").children], dots = [...art.querySelectorAll(".pins i")], ctx = cv.getContext("2d", {alpha:false});
  let want = 0, now = 0, drawn = -1, raf = 0, last = 0, begun = false, size = [1,1];
  /* phones and wide screens have their own set of pictures; turning a phone can switch to the other one */
  let N, W, HH, DIR, AT, pics, set = 0;
  function choose(){ const p = small.matches; N = p ? 48 : 72; W = p ? 640 : 1040; HH = p ? 678 : 780; DIR = ROOT+"assets/img/build/"+(p ? "p/" : "d/"); AT = SPOTS[p ? "phone" : "wide"];
    pics = new Array(N); set++; drawn = -1; cv.hidden = true; cv.width = W; cv.height = HH; }
  choose();

  /* coarse to fine, so scrubbing works after the first few pictures */
  function load(){
    if(begun) return; begun = true;
    const mine = set, order = [N-1]; for(const s of [8,4,2,1]) for(let i=0;i<N;i+=s) if(!order.includes(i)) order.push(i);
    const one = () => { const i = order.shift(); if(i===undefined || mine!==set) return; const m = new Image(); m.decoding = "async";
      const done = ok => { if(mine!==set) return; if(ok){ pics[i] = m; if(drawn<0 || Math.abs(i-now)<8){ drawn = -1; kick(); } } one(); };
      m.onload = () => (m.decode ? m.decode().then(() => done(true), () => done(true)) : done(true)); m.onerror = () => done(false);
      m.src = DIR+String(i).padStart(2,"0")+".webp"; };
    for(let k=0;k<6;k++) one();
  }
  function nearest(i){ for(let d=0; d<N; d++){ if(pics[i-d]) return i-d; if(pics[i+d]) return i+d; } return -1; }
  function measure(){ size = [art.offsetWidth, art.offsetHeight]; }
  /* a short rest on the first and the last picture */
  function read(){ const r = track.getBoundingClientRect(), way = r.height - pin.offsetHeight; want = clamp((-r.top/way - .03)/.89, 0, 1)*(N-1); }

  function paint(){
    const i = nearest(Math.round(now));
    if(i>=0 && i!==drawn){ ctx.drawImage(pics[i],0,0,W,HH); if(cv.hidden) cv.hidden = false; drawn = i; }
    const t = now/(N-1); let k = 0; while(k<4 && t >= STEP[k+1]) k++;
    $("buildSteps").style.setProperty("--p", t.toFixed(4));
    lis.forEach((li,j) => { li.classList.toggle("on", j===k); li.classList.toggle("done", j<k); li.style.setProperty("--f", j<k ? 1 : j>k ? 0 : ((t-STEP[k])/(STEP[k+1]-STEP[k])).toFixed(3)); });
    const a = t*12, s = Math.min(11, Math.floor(a)), u = a-s;
    dots.forEach((d,j) => { const q = c => (AT[s*10+j*2+c]*(1-u) + AT[(s+1)*10+j*2+c]*u)/1000, y = q(1);
      d.style.transform = "translate3d("+(q(0)*size[0]).toFixed(1)+"px,"+(y*size[1]).toFixed(1)+"px,0)"; d.classList.toggle("show", t>=SHOW[j] && y<.95); });
  }
  function tick(ms){ raf = 0; const dt = Math.min(64, ms-last || 16); last = ms;
    now += (want-now)*(1-Math.exp(-dt/85)); if(Math.abs(want-now) < .03) now = want;
    paint(); if(now!==want) kick(); }
  function kick(){ if(!raf) raf = requestAnimationFrame(tick); }

  /* each step is also a button that scrolls to it (home.css hides it on phones, where one step shows at a time) */
  lis.forEach((li,j) => { const b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", "Show step "+(j+1)); li.append(b);
    b.addEventListener("click", () => { const r = track.getBoundingClientRect(), way = r.height - pin.offsetHeight, t = j<4 ? STEP[j+1]-.012 : 1; glide(scrollY + r.top + (t*.89+.03)*way); }); });

  const near = new IntersectionObserver(es => { if(es.some(e => e.isIntersecting)){ near.disconnect(); load(); } }, {rootMargin:"150% 0px"}); near.observe(track);
  let on = false;
  new IntersectionObserver(es => { on = es[es.length-1].isIntersecting; if(on){ measure(); read(); kick(); } }, {rootMargin:"20% 0px"}).observe(track);
  addEventListener("scroll", () => { if(on){ read(); kick(); } }, {passive:true});
  addEventListener("resize", () => { measure(); read(); drawn = -1; kick(); });
  small.addEventListener("change", () => { choose(); measure(); read(); now = want; paint(); if(begun){ begun = false; load(); } });
  measure(); read(); now = want; paint();
}

/* ---------- smooth jumps ---------- */
let lenis = null;
function glide(y){ if(lenis) lenis.scrollTo(y, {duration:1.1}); else scrollTo({top:y, behavior:"smooth"}); }

/* ---------- effects that use the libraries ---------- */
const lib = f => new Promise((yes,no) => { const s = document.createElement("script"); s.src = ROOT+"assets/vendor/"+f; s.onload = yes; s.onerror = no; document.head.append(s); });
const below = el => el.getBoundingClientRect().top > innerHeight*.95;

async function effects(){
  await lib("gsap.min.js"); await Promise.all([lib("ScrollTrigger.min.js"), lib("SplitText.min.js"), document.fonts ? document.fonts.ready : 0]);
  const g = window.gsap; g.registerPlugin(ScrollTrigger, SplitText); ScrollTrigger.config({ignoreMobileResize:true});
  /* the photo eases in a little and the headline lags while the page slides over them */
  if(hero){
    const tl = g.timeline({defaults:{ease:"none"}, scrollTrigger:{trigger:hero, start:"top top", end:() => "+="+hero.offsetHeight*.9, scrub:true}});
    tl.fromTo(".hero-media img", {scale:1}, {scale:1.1}, 0);
    if(!phone) tl.to(".hero-in", {yPercent:-9, autoAlpha:.25}, 0);
  }
  /* headings rise line by line. A heading is only hidden while it is still below the screen, and its text is put back whole. */
  document.querySelectorAll("main .head h2, #load h2, #visit h2, #faq h2, .final h2, .bulk h2").forEach(h => {
    if(!below(h)) return; h.style.opacity = 0;
    ScrollTrigger.create({trigger:h, start:"top 90%", once:true, onEnter(){ h.style.opacity = "";
      const s = new SplitText(h, {type:"lines", mask:"lines", linesClass:"ln", aria:"none"});
      g.from(s.lines, {yPercent:125, duration:.9, stagger:.09, ease:"power3.out", onComplete(){ if(h.contains(s.lines[0])) s.revert(); }}); }});
  });
  /* the big sentence lights up word by word */
  const say = $("buildH");
  if(say && below(say)){ const s = new SplitText(say, {type:"words", aria:"none"});
    g.fromTo(s.words, {color:"#7A7368"}, {color:"#F1EDE5", stagger:.12, ease:"none", scrollTrigger:{trigger:say, start:"top 82%", end:"bottom 46%", scrub:.4}}); }
  /* pictures drift slightly inside their frames */
  document.querySelectorAll(".app img, .bulk-pic img, .final-bg").forEach(im => {
    g.fromTo(im, {yPercent:-5, scale:1.12}, {yPercent:5, scale:1.12, ease:"none", scrollTrigger:{trigger:im.parentElement, start:"top bottom", end:"bottom top", scrub:true}}); });
  /* the first cards of each row slide in once. What is inside a card moves, never the card: a moved card would shift the row's snap points. */
  document.querySelectorAll(".reel").forEach(r => { if(!below(r)) return; const c = [...r.children].slice(0, phone ? 2 : 5).map(x => x.children.length ? [...x.children] : [x]);
    g.set(c.flat(), {x:70, autoAlpha:0}); ScrollTrigger.create({trigger:r, start:"top 88%", once:true, onEnter(){ c.forEach((x,i) => g.to(x, {x:0, autoAlpha:1, duration:.8, delay:i*.07, ease:"power3.out", clearProps:"transform,opacity,visibility"})); }}); });
  /* 14 ranges, counted */
  document.querySelectorAll("[data-count]").forEach(el => { if(!below(el)) return; const n = +el.dataset.count, o = {v:0};
    ScrollTrigger.create({trigger:el, start:"top 92%", once:true, onEnter(){ g.to(o, {v:n, duration:1.1, ease:"power2.out", onUpdate(){ el.textContent = Math.round(o.v); }}); }}); });
  addEventListener("load", () => ScrollTrigger.refresh());
}
/* Lenis evens out the jumps of a wheel mouse. Trackpads and touch screens are smooth already, so it starts only when a wheel mouse is used. */
function wheel(e){
  if(e.ctrlKey || e.deltaX || (e.deltaMode===0 && Math.abs(e.deltaY) < 90)) return;
  removeEventListener("wheel", wheel);
  lib("lenis.min.js").then(() => {
    lenis = new Lenis({lerp:.12, anchors:{offset:-76}, prevent: n => !!n.closest("dialog,.menu-pop"), virtualScroll: d => Math.abs(d.deltaX) <= Math.abs(d.deltaY)});
    if(window.ScrollTrigger) lenis.on("scroll", ScrollTrigger.update);
    const loop = t => { lenis.raf(t); requestAnimationFrame(loop); }; requestAnimationFrame(loop);
    document.querySelectorAll("dialog").forEach(d => new MutationObserver(() => { document.querySelector("dialog[open]") ? lenis.stop() : lenis.start(); }).observe(d, {attributes:true, attributeFilter:["open"]}));
  }, () => {});
}
if(!phone) addEventListener("wheel", wheel, {passive:true});
const later = () => (window.requestIdleCallback ? requestIdleCallback(() => effects().catch(() => {}), {timeout:2500}) : setTimeout(() => effects().catch(() => {}), 600));
if(document.readyState === "complete") later(); else addEventListener("load", later);
window.SP_MOTION = true;   /* got this far: without this mark the head shows the page as it is without motion */
})();
