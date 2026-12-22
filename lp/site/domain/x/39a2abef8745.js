(() => {
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const isTouch = matchMedia('(pointer: coarse)').matches;
gsap.registerPlugin(ScrollTrigger);

/* ---------- smooth scroll (Lenis only) ---------- */
let lenis = null;
if (!RM && !location.hash.includes('test')) {
  lenis = new Lenis({ duration: 1.15, smoothWheel: true, wheelMultiplier: 0.95 });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.lagSmoothing(0);
}
// one clock for the scroller and the 3D: it renders in the same tick, right after Lenis + ScrollTrigger have moved.
// It leaves the ticker when neither has anything to move, then the ticker falls asleep by itself; the next movement starts with one ordinary frame
let clockOn = false, lenisOn = !!lenis, idle = 0, fresh = false, step = 1000 / 60;
const clock = (s, d, f, manual) => {
  if (manual === 2) return;
  if (lenisOn) {
    const t = s * 1000;
    if (fresh) { lenis.time = t - step; fresh = false; } else if (lenis.time) step = Math.min(50, Math.max(4, t - lenis.time));
    lenis.raf(t);
    if (lenis.animate.isRunning) idle = 0; else if (++idle > 60) lenisOn = false;
  }
  const busy = window.DM3D_tick && window.DM3D_tick();
  if (!busy && !lenisOn) { gsap.ticker.remove(clock); clockOn = false; }
};
const wake = window.DM3D_wake = () => { if (!clockOn) { clockOn = true; gsap.ticker.add(clock); } };
if (lenis) {
  const anim = lenis.animate, go = anim.fromTo;
  anim.fromTo = function (...a) { go.apply(anim, a); idle = 0; if (!lenisOn) lenisOn = fresh = true; wake(); };
}
wake();
// calls back when an element comes on screen and when it leaves
const onView = (el, f, margin) => el && new IntersectionObserver(es => f(es[es.length - 1].isIntersecting), { rootMargin: margin || '0px' }).observe(el);
// all seven fonts, or three seconds: only what measures text waits for them
const faces = []; if (document.fonts) document.fonts.forEach(f => faces.push(f));
const fontsIn = faces.every(f => f.status === 'loaded') ? null : Promise.race([Promise.all(faces.map(f => f.load())).catch(() => {}), new Promise(r => setTimeout(r, 3000))]);

/* ---------- header: hide on scroll down, show on up ---------- */
const hdr = document.getElementById('hdr');
let lastY = 0;
const onScrollHdr = () => {
  const y = window.scrollY;
  hdr.classList.toggle('solid', y > 40);
  if (y > 160 && y > lastY + 4) hdr.classList.add('hide');
  else if (y < lastY - 4 || y < 160) hdr.classList.remove('hide');
  lastY = y;
};
addEventListener('scroll', onScrollHdr, { passive: true });

/* ---------- split headings into words (accessible) ---------- */
document.querySelectorAll('.split').forEach(el => {
  const label = el.textContent.replace(/\s+/g, ' ').trim();
  el.setAttribute('aria-label', label);
  const walk = node => {
    const out = document.createDocumentFragment();
    node.childNodes.forEach(n => {
      if (n.nodeType === 3) {
        n.textContent.split(/(\s+)/).forEach(part => {
          if (!part) return;
          if (/^\s+$/.test(part)) { out.appendChild(document.createTextNode(' ')); return; }
          const s = document.createElement('span'); s.className = 'w'; s.textContent = part; s.setAttribute('aria-hidden', 'true');
          s.style.display = 'inline-block'; out.appendChild(s);
        });
      } else if (n.nodeType === 1) {
        const c = n.cloneNode(false); c.setAttribute('aria-hidden', 'true'); c.appendChild(walk(n)); out.appendChild(c);
      }
    });
    return out;
  };
  const frag = walk(el); el.textContent = ''; el.appendChild(frag);
});


/* ---------- HERO (real-time WebGL scene, driven by scroll) ---------- */
const heroCv = document.getElementById('heroCv');
let hero = null;
const A3D = (() => { try { return JSON.parse(document.getElementById('assets3d').textContent); } catch (e) { return null; } })();
try { if (window.DM3D && A3D) hero = DM3D.hero(heroCv, A3D); } catch (e) { hero = null; }
if (hero) {
  document.getElementById('heroPoster').style.visibility = 'hidden';
  // papers start gliding on load; scroll adds on top of that — one monotonic value, always live
  const INTRO = RM ? 0 : 0.14, st = { intro: 0, prog: 0 };
  const apply = () => hero.set(st.intro + (1 - INTRO) * st.prog);
  if (!RM) hero.ready.then(() => gsap.to(st, { intro: INTRO, duration: 2.4, ease: 'power2.out', onUpdate: apply }));
  const heroBar = document.getElementById('heroBar'), hint = document.getElementById('heroHint');
  let hintT = 0;
  // the arrow stops bobbing once it has faded out
  const setHint = on => { if (on === hint.classList.contains('on')) return; hint.classList.toggle('on', on); clearTimeout(hintT); if (on) hint.classList.remove('still'); else hintT = setTimeout(() => hint.classList.add('still'), 700); };
  ScrollTrigger.create({
    trigger: '#hero', start: 'top top', end: 'bottom bottom',
    onUpdate: s => {
      st.prog = s.progress; apply();
      heroBar.style.transform = `scaleX(${s.progress})`;
      setHint(s.progress < 0.04);
    }
  });
  setTimeout(() => setHint(true), 2400);
  if (RM) hero.set(1);
} else { heroCv.style.display = 'none'; }

// hero intro text
if (!RM) {
  const tl = gsap.timeline({ paused: true });
  gsap.set('#heroH1 .w', { opacity: 0 });
  (hero ? hero.ready : Promise.resolve()).then(() => tl.play());
  tl.fromTo('#heroH1 .w', { y: 60, opacity: 0, rotate: 2 }, { y: 0, opacity: 1, rotate: 0, duration: 1.2, ease: 'expo.out', stagger: 0.07 })
    .to('.hero .rv', { y: 0, opacity: 1, duration: 1, ease: 'expo.out', stagger: 0.1 }, '-=0.8');
  // copy drifts up and softens as papers settle, so the stack gets the stage at the end
  gsap.to('.hero-copy .inner', { y: -40, scrollTrigger: { trigger: '#hero', start: 'top top', end: 'bottom bottom', scrub: true } });
} else document.querySelectorAll('.hero .rv').forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; });

// endless css motion rests while it is off screen
document.querySelectorAll('.marq, .hero-pin').forEach(el => onView(el, on => el.classList.toggle('away', !on), '100px'));

/* ---------- FEE: card expands to the screen edges, towers grow ---------- */
const feeCard = document.getElementById('feeCard');
let fee = null;
if (!RM) {
  // card opens to the screen edges with a clip (no layout/resize per frame)
  gsap.fromTo(feeCard, { clipPath: 'inset(60px 16px 60px 16px round 44px)' }, { clipPath: 'inset(0px 0px 0px 0px round 0px)', ease: 'none',
    scrollTrigger: { trigger: '#fee', start: 'top bottom', end: 'top top', scrub: true } });
} else feeCard.style.clipPath = 'none';
try { if (window.DM3D) fee = DM3D.towers(document.getElementById('feeCv')); } catch (e) { fee = null; }
if (fee) {
  document.getElementById('feePoster').style.visibility = 'hidden';
  // value labels sit right above each tower's final top, wherever the camera puts it
  const vA = document.getElementById('valA'), vB = document.getElementById('valB'), gap = document.getElementById('feeGap');
  const placeVals = () => {
    const cv = document.getElementById('feeCv'), r = cv.getBoundingClientRect(), pr = vA.offsetParent.getBoundingClientRect();
    for (const [el, k] of [[vA, 'a'], [vB, 'b']]) { const q = fee.project(k); el.style.left = (r.left - pr.left + q.x - el.offsetWidth / 2) + 'px'; el.style.top = (r.top - pr.top + q.y - el.offsetHeight - 16) + 'px'; }
  };
  const yr = document.getElementById('feeYr'), bar = document.getElementById('feeBar'), dot = document.getElementById('feeDot');
  let was = -1, wasYear = 0, wasEnd = false;
  const upd = p => {
    if (p === was) return; was = p;
    fee.set(p);
    const year = Math.min(30, Math.round(p * 30));
    bar.style.transform = `scaleX(${p})`; dot.style.left = (p * 100) + '%';
    if (year !== wasYear) { wasYear = year; yr.textContent = year === 0 ? 'Today' : `Year ${year}`; }
    const end = p > 0.985;
    if (end) requestAnimationFrame(placeVals);
    if (end !== wasEnd) { wasEnd = end; vA.classList.toggle('on', end); vB.classList.toggle('on', end); gap.classList.toggle('on', end); }
  };
  addEventListener('resize', () => vA.classList.contains('on') && requestAnimationFrame(placeVals));
  if (RM) upd(1);
  else ScrollTrigger.create({ trigger: '#fee', start: 'top top', end: 'bottom bottom', onUpdate: s => upd(gsap.utils.clamp(0, 1, s.progress / 0.86)) });
} else {
  ['valA', 'valB', 'feeGap'].forEach(id => document.getElementById(id).classList.add('on'));
}
// fee heading words
if (!RM) gsap.from('#fee h2 .w', { y: 50, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: 0.06, scrollTrigger: { trigger: '#fee', start: innerWidth <= 640 ? 'top 80%' : 'top 35%' } });
if (!RM) gsap.to('#fee .rv', { y: 0, opacity: 1, duration: 1, ease: 'expo.out', stagger: 0.12, scrollTrigger: { trigger: '#fee', start: innerWidth <= 640 ? 'top 75%' : 'top 30%' } });

/* ---------- generic reveals: each section enters its own way ---------- */
const reveal = (sel, from, opts = {}) => document.querySelectorAll(sel).forEach(el => {
  if (RM) return;
  gsap.fromTo(el, from, Object.assign({ y: 0, x: 0, opacity: 1, rotate: 0, duration: 1.1, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 86%' } }, opts));
});
// headings: words rise one by one
document.querySelectorAll('.split:not(#heroH1)').forEach(h => {
  if (RM || h.closest('#fee')) return;
  gsap.from(h.querySelectorAll('.w'), { y: 46, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: 0.055, scrollTrigger: { trigger: h, start: 'top 86%' } });
});
reveal('.sol .rv', { y: 26, opacity: 0 });
reveal('.advs .rv', { y: 26, opacity: 0 }, { stagger: 0.1 });
reveal('.tm .rv', { y: 26, opacity: 0 });

/* ---------- MODERN SOLUTION: the stack deals out into the grid ---------- */
const deck = document.getElementById('deck');
const cards = [...deck.querySelectorAll('.card')];
const wide = matchMedia('(min-width: 981px)');
function cardIntro(card) {
  if (card.classList.contains('on')) return;
  card.classList.add('on');
  const line = card.querySelector('.port .line'), area = card.querySelector('.port .area');
  if (line) { const L = line.getTotalLength(); gsap.fromTo(line, { strokeDasharray: L, strokeDashoffset: L }, { strokeDashoffset: 0, duration: 1.6, ease: 'power2.out' }); gsap.from(area, { opacity: 0, duration: 1.4, delay: .4 }); }
  const arc = card.querySelector('.donut .arc');
  if (arc) { gsap.to(arc, { strokeDashoffset: 301.6 * (1 - .64), duration: 1.6, ease: 'power3.out' }); const c = card.querySelector('[data-count]'); const o = { v: 0 }; gsap.to(o, { v: 64, duration: 1.6, ease: 'power3.out', onUpdate: () => c.textContent = Math.round(o.v) }); }
  const chks = card.querySelectorAll('.chk'); if (chks.length) gsap.from(chks, { x: -14, opacity: 0, duration: .7, stagger: .12, ease: 'power3.out' });
  const rows = card.querySelectorAll('.row'); if (rows.length && !card.querySelector('.port')) gsap.from(rows, { y: 10, opacity: 0, duration: .6, stagger: .1, ease: 'power3.out' });
  const tags = card.querySelectorAll('.tags span'); if (tags.length) gsap.from(tags, { scale: .6, opacity: 0, duration: .5, stagger: .06, ease: 'back.out(2)' });
}
function dealDeck() {
if (!RM && wide.matches) {
  const tl = gsap.timeline({ scrollTrigger: { trigger: deck, start: 'top 72%', end: 'top 12%', scrub: 0.6,
    onLeave: () => cards.forEach(cardIntro) } });
  const d = deck.getBoundingClientRect(), rects = cards.map(c => c.getBoundingClientRect());
  cards.forEach((c, i) => {
    const r = rects[i];
    const cx = d.left + d.width / 2 - (r.left + r.width / 2), cy = d.top + d.height / 2 - (r.top + r.height / 2);
    gsap.set(c, { x: cx, y: cy + 40 - i * 4, rotate: [-7, 5, -3, 6, -5, 2][i], zIndex: 10 - i });
    tl.to(c, { x: 0, y: 0, rotate: 0, duration: 1, ease: 'power3.inOut' }, i * 0.12);
  });
  ScrollTrigger.create({ trigger: deck, start: 'top 20%', onEnter: () => cards.forEach((c, i) => setTimeout(() => cardIntro(c), i * 120)) });
} else {
  cards.forEach(c => ScrollTrigger.create({ trigger: c, start: 'top 80%', onEnter: () => cardIntro(c) }));
  if (!RM) cards.forEach(c => gsap.from(c, { y: 50, opacity: 0, duration: 1, ease: 'expo.out', scrollTrigger: { trigger: c, start: 'top 90%' } }));
}
}
// the cards are gathered into the deck by their measured places, so the text has to be in its own font first
if (fontsIn) fontsIn.then(() => { dealDeck(); ScrollTrigger.refresh(); }); else dealDeck();

/* ---------- DOZENS MORE: physics jar ---------- */
const PILLS = ['Cash flow', 'Education savings', 'Social Security timing', 'Insurance review', 'Drawdown strategy', 'High-yield savings', 'Retirement planning', 'Real estate decisions', 'Concentrated stock', 'Tax-loss harvesting', 'HSA strategy', 'Refinance analysis', 'Mega-backdoor Roth', '529 plans', 'Charitable giving', 'Debt payoff'];
const jar = document.getElementById('jar');
const pillEls = PILLS.map((t, i) => { const s = document.createElement('div'); s.className = 'pill' + (i % 7 === 3 ? ' t' : i % 9 === 5 ? ' o' : ''); s.textContent = t; jar.appendChild(s); return s; });
let physicsStarted = false, engine = null;
// the physics library loads in a quiet moment, or when the jar is two screens away
const loadEngine = () => engine || (engine = new Promise(r => { const s = document.createElement('script'); s.src = 'x/16937dabe977.js'; s.onload = r; s.onerror = () => { engine = null; }; document.head.appendChild(s); }));
if (!RM) {
  const quiet = () => window.requestIdleCallback ? requestIdleCallback(loadEngine, { timeout: 4000 }) : loadEngine();
  (hero ? hero.ready : Promise.resolve()).then(() => setTimeout(quiet, 3500));
  onView(jar, on => on && loadEngine(), '200% 0px');
}
function startPhysics() {
  if (physicsStarted) return; physicsStarted = true;
  if (window.Matter) runPhysics(); else loadEngine().then(runPhysics);
}
function runPhysics() {
  const { Engine, Bodies, Composite, Mouse, MouseConstraint, Body, Runner } = Matter;
  const W = jar.clientWidth, H = jar.clientHeight;
  const eng = Engine.create({ gravity: { y: 1.05 } });
  const wallT = 200;
  Composite.add(eng.world, [
    Bodies.rectangle(W / 2, H + wallT / 2, W * 3, wallT, { isStatic: true }),
    Bodies.rectangle(-wallT / 2, H / 2, wallT, H * 4, { isStatic: true }),
    Bodies.rectangle(W + wallT / 2, H / 2, wallT, H * 4, { isStatic: true })
  ]);
  const sizes = pillEls.map(el => [el.offsetWidth, el.offsetHeight]);
  const bodies = pillEls.map((el, i) => {
    const [w, h] = sizes[i];
    const b = Bodies.rectangle(W * (0.15 + 0.7 * ((i * 0.618) % 1)), -80 - i * 70, w, h, { chamfer: { radius: h / 2 }, restitution: 0.25, friction: 0.25, frictionAir: 0.012, density: 0.0016 });
    Body.setAngle(b, (Math.random() - .5) * 0.9);
    el.style.visibility = 'visible';
    return { b, el, w, h };
  });
  Composite.add(eng.world, bodies.map(o => o.b));
  let grip = null;
  if (!isTouch) {
    const mouse = Mouse.create(jar);
    mouse.element.removeEventListener('wheel', mouse.mousewheel);
    mouse.element.removeEventListener('mousewheel', mouse.mousewheel);
    mouse.element.removeEventListener('DOMMouseScroll', mouse.mousewheel);
    grip = MouseConstraint.create(eng, { mouse, constraint: { stiffness: 0.18, render: { visible: false } } });
    Composite.add(eng.world, grip);
  } else {
    jar.addEventListener('touchstart', e => { const r = jar.getBoundingClientRect(); const t = e.touches[0]; bodies.forEach(o => { const dx = o.b.position.x - (t.clientX - r.left), dy = o.b.position.y - (t.clientY - r.top); const d = Math.hypot(dx, dy); if (d < 160) Body.applyForce(o.b, o.b.position, { x: dx / d * 0.04, y: -0.06 }); }); }, { passive: true });
  }
  // one frame, one step; a frame longer than the engine's longest good step (1/60 s) is taken in two.
  // When no pill has moved by a sixth of a pixel in two seconds the loop stops until somebody touches the jar
  const MAX = 1000 / 60;
  let visible = true, resting = false, queued = 0, resumed = false, last = performance.now(), since = last;
  const mark = () => bodies.forEach(o => { o.mx = o.b.position.x; o.my = o.b.position.y; o.ma = o.b.angle; });
  const loop = now => {
    queued = 0;
    if (!visible || resting) return;
    const dt = resumed ? MAX : Math.min(32, now - last), parts = dt > 17.5 ? 2 : 1;
    resumed = false; last = now;
    for (let k = 0; k < parts; k++) Engine.update(eng, Math.min(MAX, dt / parts));
    let moved = false;
    for (const o of bodies) {
      const b = o.b, x = b.position.x, y = b.position.y, a = b.angle;
      if (x !== o.x || y !== o.y || a !== o.a) { o.x = x; o.y = y; o.a = a; o.el.style.transform = `translate(${x - o.w / 2}px,${y - o.h / 2}px) rotate(${a}rad)`; }
      if (!(Math.abs(x - o.mx) < .17 && Math.abs(y - o.my) < .17 && Math.abs(a - o.ma) * o.w < .34)) moved = true;
    }
    if (moved || (grip && (grip.body || grip.mouse.button === 0))) { mark(); since = now; }
    else if (now - since > 2000) { resting = true; return; }
    queued = requestAnimationFrame(loop);
  };
  const rouse = () => { resting = false; since = performance.now(); mark(); if (visible && !queued) { resumed = true; queued = requestAnimationFrame(loop); } };
  ['pointerdown', 'mousedown', 'touchstart'].forEach(e => jar.addEventListener(e, () => { if (resting) rouse(); }, { capture: true, passive: true }));
  onView(jar, on => { visible = on; if (on && !queued && !resting) { resumed = true; queued = requestAnimationFrame(loop); } });
  mark(); queued = requestAnimationFrame(loop);
}
if (RM) {
  jar.style.height = 'auto'; jar.style.display = 'flex'; jar.style.flexWrap = 'wrap'; jar.style.gap = '10px'; jar.style.padding = '30px';
  pillEls.forEach(p => { p.style.position = 'static'; p.style.visibility = 'visible'; });
} else ScrollTrigger.create({ trigger: jar, start: 'top 75%', once: true, onEnter: startPhysics });

/* ---------- PRESS: cards stand up one after another, scores count ---------- */
if (!RM) gsap.from('.pc', { y: 90, rotate: (i) => [-3, 0, 3][i], opacity: 0, duration: 1.3, ease: 'expo.out', stagger: 0.14, transformOrigin: '50% 100%', scrollTrigger: { trigger: '.pgrid', start: 'top 82%' } });
document.querySelectorAll('.pc [data-count]').forEach(el => {
  const to = parseFloat(el.dataset.count), o = { v: 0 };
  if (RM) { el.textContent = to.toFixed(1); return; }
  ScrollTrigger.create({ trigger: el, start: 'top 85%', once: true, onEnter: () => gsap.to(o, { v: to, duration: 1.6, ease: 'power3.out', onUpdate: () => el.textContent = o.v.toFixed(1) }) });
});

/* ---------- ADVISORS: drifting, draggable rail ---------- */
const rail = document.getElementById('rail'), track = document.getElementById('railTrack');
(() => {
  let x = 0, v = -0.35, drag = false, sx = 0, sxv = 0, lastX = 0, half = 0;
  const measure = () => { half = track.scrollWidth / 2; };
  measure(); addEventListener('resize', measure);
  let inView = false, queued = false, shown = null;
  const tick = () => {
    queued = false;
    if (!inView) return;
    if (!drag) { x += RM ? 0 : v; v += (-0.35 - v) * 0.02; }
    if (x < -half) x += half; if (x > 0) x -= half;
    if (x !== shown) { shown = x; track.style.transform = `translate3d(${x}px,0,0)`; }
    queued = true; requestAnimationFrame(tick);
  };
  onView(rail, on => { inView = on; if (on && !queued) { queued = true; requestAnimationFrame(tick); } });
  rail.addEventListener('pointerdown', e => { drag = true; sx = e.clientX; lastX = e.clientX; rail.setPointerCapture(e.pointerId); });
  rail.addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - lastX; x += dx; v = dx; lastX = e.clientX; });
  const up = () => { drag = false; };
  rail.addEventListener('pointerup', up); rail.addEventListener('pointercancel', up);
  rail.addEventListener('click', e => { if (Math.abs(lastX - sx) > 6) { e.preventDefault(); e.stopPropagation(); } }, true);
  if (!RM) gsap.from(track.children, { y: 120, opacity: 0, rotate: 4, duration: 1.3, ease: 'expo.out', stagger: 0.05, scrollTrigger: { trigger: rail, start: 'top 85%' } });
})();

/* ---------- HOW IT WORKS: pinned, frames shift sideways ---------- */
const steps = [...document.querySelectorAll('.step')];
const slides = [...document.querySelectorAll('.stage .slide')];
const fio = document.getElementById('fio');
let curStep = -1;
function setStep(i) {
  if (i === curStep) return;
  const dir = i > curStep ? 1 : -1; const prev = curStep; curStep = i;
  steps.forEach((s, k) => s.classList.toggle('on', k === i));
  slides.forEach((s, k) => {
    if (k === i) gsap.fromTo(s, { xPercent: 100 * dir }, { xPercent: 0, duration: 0.9, ease: 'expo.inOut' });
    else if (k === prev) gsap.to(s, { xPercent: -100 * dir, duration: 0.9, ease: 'expo.inOut' });
    else gsap.set(s, { xPercent: 100 });
  });
  fio.style.visibility = i === 0 ? 'hidden' : 'visible';
}
if (wide.matches && !RM) {
  slides.forEach((s, k) => gsap.set(s, { xPercent: k ? 100 : 0 }));
  setStep(0);
  ScrollTrigger.create({ trigger: '#how', start: 'top top', end: 'bottom bottom', onUpdate: s => setStep(Math.min(2, Math.floor(s.progress * 3))) });
} else { steps.forEach(s => s.classList.add('on')); }

/* ---------- TESTIMONIALS: horizontal shift slider ---------- */
const tslides = [...document.querySelectorAll('.tslide')];
let ti = 0;
tslides.forEach((s, k) => gsap.set(s, { xPercent: k ? 100 : 0 }));
const tGo = d => {
  const n = (ti + d + tslides.length) % tslides.length;
  gsap.fromTo(tslides[n], { xPercent: 100 * d }, { xPercent: 0, duration: 1, ease: 'expo.inOut' });
  gsap.to(tslides[ti], { xPercent: -100 * d, duration: 1, ease: 'expo.inOut' });
  gsap.fromTo(tslides[n].querySelectorAll('h4,p,.who'), { x: 60 * d }, { x: 0, duration: 1.2, ease: 'expo.out', stagger: .06, delay: .15 });
  ti = n; document.getElementById('tCount').textContent = `${ti + 1} / ${tslides.length}`;
};
document.getElementById('tNext').addEventListener('click', () => tGo(1));
document.getElementById('tPrev').addEventListener('click', () => tGo(-1));
// off screen the slides change places at once, nobody sees them travel
let tSeen = false; onView(document.getElementById('tslider'), on => { tSeen = on; }, '100px');
const tSkip = () => { const n = (ti + 1) % tslides.length; gsap.killTweensOf(tslides); tslides.forEach((s, k) => gsap.set(s, { xPercent: k === n ? 0 : k === ti ? -100 : 100 })); ti = n; document.getElementById('tCount').textContent = `${ti + 1} / ${tslides.length}`; };
let tAuto = setInterval(() => { if (!document.hidden) tSeen ? tGo(1) : tSkip(); }, 7000);
document.getElementById('tslider').addEventListener('pointerenter', () => clearInterval(tAuto));
if (!RM) gsap.from('#tslider', { clipPath: 'inset(12% 8% 12% 8% round 44px)', duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: '#tslider', start: 'top 85%' } });

/* ---------- PILLARS ---------- */
if (!RM) gsap.utils.toArray('.p3 > div').forEach((d, i) => gsap.fromTo(d, { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 1.1, ease: 'expo.out', delay: i * 0.1, scrollTrigger: { trigger: '.p3', start: 'top 85%' } }));
else document.querySelectorAll('.p3 .rv').forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; });

/* ---------- FAQ ---------- */
document.querySelectorAll('.qa').forEach(qa => {
  const b = qa.querySelector('button'), a = qa.querySelector('.ans');
  b.addEventListener('click', () => {
    const open = !qa.classList.contains('open');
    document.querySelectorAll('.qa.open').forEach(o => { if (o !== qa) { o.classList.remove('open'); o.querySelector('.ans').style.height = 0; o.querySelector('button').setAttribute('aria-expanded', 'false'); } });
    qa.classList.toggle('open', open); b.setAttribute('aria-expanded', open);
    a.style.height = open ? a.scrollHeight + 'px' : 0;
    setTimeout(() => ScrollTrigger.refresh(), 650);
  });
});
if (!RM) gsap.from('.qa', { x: -40, opacity: 0, duration: 1, ease: 'expo.out', stagger: 0.07, scrollTrigger: { trigger: '.qas', start: 'top 85%' } });

/* ---------- misc ---------- */
document.querySelectorAll('a[href="#"]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); lenis ? lenis.scrollTo(0) : scrollTo(0, 0); }));
document.fonts && document.fonts.ready.then(() => ScrollTrigger.refresh());
document.documentElement.classList.remove('wf');
addEventListener('load', () => ScrollTrigger.refresh());
})();

/* slider height = tallest slide, so long quotes never run under the nav */
(function fitSlider() {
  const sl = document.getElementById('tslider'); if (!sl) return;
  const fit = () => { sl.style.minHeight = ''; const base = sl.getBoundingClientRect().height; let m = base; sl.querySelectorAll('.tslide .tx').forEach(t => { m = Math.max(m, t.scrollHeight); }); sl.style.minHeight = Math.ceil(m) + 'px'; };
  let width = innerWidth;
  fit(); (document.fonts && document.fonts.ready.then(fit)); addEventListener('resize', () => { if (innerWidth !== width) { width = innerWidth; fit(); } });
})();

/* mobile footer accordion */
document.querySelectorAll('.ftr-top h6').forEach(h => h.addEventListener('click', () => { if (innerWidth <= 640) h.classList.toggle('open'); }));

