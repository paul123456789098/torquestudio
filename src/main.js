import * as THREE from 'three'; import Lenis from 'lenis';
import { Engine, Sprite, Spring, clamp, lerp, smooth, ease, deg } from './engine.js'; import { initMetal, TONE } from './metal.js'; import { Studio, ENV_ROT } from './env.js'; import { materialsFor } from './mats.js'; import { readPack } from './pack.js'; import { CoinKit, runMovement } from './coin3d.js'; import { TableShadow, coinProxy } from './shadow.js'; import { asset } from './assets.js';
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const T0 = performance.now(); window.__log = []; const log = (...a) => { __log.push(a.join(' ') + ' @' + Math.round(performance.now() - T0)); };
const E = window.E = new Engine($('#gl'));
const lenis = window.lenis = new Lenis({ lerp: .115, wheelMultiplier: 1, autoRaf: false, anchors: true });
const texture = async (buf, type, rep) => { const b = await createImageBitmap(new Blob([buf], { type }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); const t = new THREE.Texture(b); t.flipY = false; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 8; t.needsUpdate = true; return t; };
// ---- one loop, asleep unless something asks for a frame ----
let raf = 0, last = 0; const ticks = []; export function wake() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(loop); } }
let idle = 0; const stats = window.__stats = { n: 0, long: 0, max: 0, cpu: 0 };
function loop(t) { const dt = Math.min(.05, (t - last) / 1000); if (dt > 0) { stats.n++; stats.max = Math.max(stats.max, t - last); if (t - last > 12.5) stats.long++; } last = t; const c0 = performance.now(); raf = 0; lenis.raf(t); let busy = lenis.isScrolling ? true : false; for (const f of ticks) if (f(dt, t / 1000)) busy = true; if (E.frame()) busy = true; stats.cpu += performance.now() - c0; idle = busy ? 0 : idle + 1; if (idle < 3) raf = requestAnimationFrame(loop); }
lenis.on('scroll', wake); addEventListener('wheel', wake, { passive: true }); addEventListener('scroll', wake, { passive: true }); addEventListener('resize', () => { E.resize(); layout(); wake(); });
// ---- layout cache (document coordinates) ----
const L = {}; function layout() { const y = scrollY; for (const id of ['hero', 'week']) { const r = $('#' + id).getBoundingClientRect(); L[id] = { top: r.top + y, h: r.height, bottom: r.bottom + y }; } L.days = $$('#days li').map(e => { const r = e.getBoundingClientRect(); return r.top + y + r.height / 2; }); L.vh = innerHeight; L.vw = innerWidth; }
addEventListener('load', layout); document.fonts?.ready.then(() => { layout(); wake(); });
async function start() {
  layout(); const studio = new Studio(E.r, 512); const env = studio.render(); log('env');
  const [micro, eur, usd, chf, coinP, mvP] = await Promise.all([texture(await asset('micro7.webp'), 'image/webp', true), texture(await asset('fm_eur.webp'), 'image/webp'), texture(await asset('fm_usd.webp'), 'image/webp'), texture(await asset('fm_chf.webp'), 'image/webp'), readPack(await asset('coin.spk')), readPack(await asset('movement.spk'))]); log('assets');
  const sh = initMetal(env, studio.lod, micro); sh.uEnvRot.value.copy(ENV_ROT); const mat = materialsFor({ eur, usd, gbp: usd, chf }); const kit = new CoinKit(coinP, mvP, mat, sh, TONE); const proxy = coinProxy();
  hero(kit, proxy); log('built'); await E.r.compileAsync(main.scene, main.cam); log('compiled'); main.visible = true; wake(); document.documentElement.classList.add('ready');
}
let main;
function hero(kit, proxy) {
  const c = kit.make('eur'); const stand = new THREE.Group(), yaw = new THREE.Group(), tilt = new THREE.Group(), face = new THREE.Group(); face.rotation.x = Math.PI / 2; face.add(c.group); tilt.add(face); yaw.add(tilt); stand.add(yaw);
  const sp = main = E.add(new Sprite({ margin: 1.62, ax: 1.0, ay: .80, dist: 7.6, lift: .065, visible: false, z: 5, maxAcc: 24, sizeStep: 32 })); sp.scene.add(stand);
  const sd = new TableShadow({ zp: -1, half: 2.4 }); sp.scene.add(sd.plane); const px = new THREE.Mesh(proxy); px.visible = true; const holder = new THREE.Group(); holder.rotation.x = Math.PI / 2; tilt.add(holder); holder.add(px); px.layers.set(5); sd.caster(proxy, px);
  const S = window.S = { yaw: new Spring(-20 * deg, 60, 1), px: new Spring(0, 40, 1), py: new Spring(0, 40, 1), u: 0, uv: 0, drag: false, day: new Spring(0, 420, .62), t: 0, rotor: 0, rv: 0, last: null, wind: 0 };
  let key = ''; sp.pre = (r, n) => { if (n === 0) sd.update(r); };
  const li = $$('#days li');
  ticks.push((dt, t) => {
    const y = lenis.animatedScroll ?? scrollY; const vh = L.vh, W = L.week; // hero -> week -> leaves with the week
    const a = clamp((y - 0) / (W.top + 240 - vh * .42)); const R0 = Math.min(vh * .305, L.vw * .175), R1 = Math.min(vh * .43, L.vw * .235); const k = ease(a, .04, .96);
    const heroY = L.hero.top + L.hero.h - R0 - 26; const x0 = L.vw / 2, x1 = L.vw * .735; const yPin = vh * .515; const endY = W.bottom - vh * .5; 
    const flow = heroY - y; const pinned = lerp(flow, yPin, smooth(a, 0, .8)); const out = Math.max(0, y + yPin - endY); sp.x = lerp(x0, x1, k); sp.y = pinned - out; sp.R = lerp(R0, R1, k); 
    // turning: scroll sets the pose, the hand adds to it and it settles on a side
    const base = lerp(-20, 194, ease(a, .02, .9)) * deg; if (!S.drag) { S.u += S.uv * dt; S.uv *= Math.exp(-dt * 1.5); if (Math.abs(S.uv) < 2.2) { const goal = Math.round(S.u / Math.PI) * Math.PI; S.uv += ((goal - S.u) * 26 - S.uv * 7.5) * dt; if (Math.abs(goal - S.u) < 1e-4 && Math.abs(S.uv) < 1e-3) { S.u = goal; S.uv = 0; } } }
    if (S.lastY !== undefined && Math.abs(y - S.lastY) > .5 && !S.drag && Math.abs(S.u) > .01) { S.u = ((S.u + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; S.u *= Math.exp(-dt * 5); } S.lastY = y;
    const m1 = S.px.step(dt), m2 = S.py.step(dt); yaw.rotation.z = base + S.u + S.px.x; tilt.rotation.x = S.py.x; 
    // which side do we see
    const c0 = Math.cos(yaw.rotation.z); const back = c0 < .16; c.rear.visible = back; c.front.visible = c0 > -.16; const on = sp.on !== false; const run = back && on && !document.hidden;
    // the day under the index follows the row in the middle of the screen
    const mid = y + vh * .56; let d = 0; for (let i = 0; i < 7; i++) if (mid > L.days[i] - 75) d = i; if (d !== S.d) { S.d = d; S.day.t = d; li.forEach((e, i) => { e.className = i === d ? 'on' : i < d ? 'was' : ''; }); } const md = S.day.step(dt);
    if (run) { S.t += dt; const w = yaw.rotation.z; const acc = S.last === null ? 0 : (w - S.last); S.last = w; S.rv += (-Math.sin(S.rotor) * 34 - S.rv * 1.1) * dt + acc * 7.5; S.rv = clamp(S.rv, -16, 16); S.rotor += S.rv * dt; S.wind += Math.abs(S.rv) * dt * .035 + dt * .012; runMovement(c, { t: S.t, day: S.day.x, rotor: S.rotor, wind: S.wind }); } else S.last = null;
    const kk = [yaw.rotation.z.toFixed(4), tilt.rotation.x.toFixed(4), sp.R.toFixed(2)].join(); if (kk !== key || run) { key = kk; sp.touch(); } sp.live = run;
    return S.drag || m1 || m2 || md || Math.abs(S.uv) > 1e-3 || run;
  });
  // hands
  const hit = e => Math.hypot(e.clientX - sp.x, e.clientY - sp.y) < sp.R * 1.02 && sp.on; let px0 = 0, pt = 0;
  addEventListener('pointerdown', e => { if (e.button || !hit(e) || e.target.closest('a,button,input')) return; S.drag = true; px0 = e.clientX; pt = performance.now(); S.uv = 0; e.preventDefault(); document.documentElement.classList.add('drag'); wake(); });
  addEventListener('pointermove', e => { if (S.drag) { const dx = e.clientX - px0, n = performance.now(); const da = dx / sp.R * 1.0; S.u += da; S.uv = lerp(S.uv, da / Math.max(.004, (n - pt) / 1000), .35); px0 = e.clientX; pt = n; } else { S.px.t = clamp((e.clientX - sp.x) / L.vw, -.6, .6) * .22; S.py.t = clamp((e.clientY - sp.y) / L.vh, -.6, .6) * .10; const h = hit(e) && !e.target.closest('a,button,input'); if (h !== S.h) { S.h = h; document.documentElement.classList.toggle('grab', !!h); } } wake(); }, { passive: true });
  const up = () => { if (!S.drag) return; S.drag = false; if (performance.now() - pt > 90) S.uv = 0; S.uv = clamp(S.uv, -22, 22); document.documentElement.classList.remove('drag'); wake(); }; addEventListener('pointerup', up); addEventListener('pointercancel', up); addEventListener('blur', up);
}
// earned by our clients: the same clock drives the figure
{ const el = $('#earned'); let v = 62343041; const rate = 3.89e9 * .0365 / 31536000; let acc = 0, l = performance.now(); setInterval(() => { const n = performance.now(); acc += (n - l) / 1000 * rate; l = n; el.textContent = '$' + Math.floor(v + acc).toLocaleString('en-US'); }, 620); }
// menus and the header that steps aside
{ const M = $$('.menu>div'); M.forEach(m => { const b = m.querySelector('button'); let tm; m.addEventListener('pointerenter', () => { clearTimeout(tm); M.forEach(o => o.classList.toggle('open', o === m)); }); m.addEventListener('pointerleave', () => { tm = setTimeout(() => m.classList.remove('open'), 160); }); b.addEventListener('click', () => m.classList.toggle('open', true)); }); const nav = $('#nav'); let py = 0; lenis.on('scroll', ({ scroll }) => { if (Math.abs(scroll - py) < 4) return; nav.classList.toggle('off', scroll > py && scroll > 90); if (scroll > py) M.forEach(m => m.classList.remove('open')); py = scroll; }); }
start().catch(e => { console.error(e); log('ERR ' + e.message); });
