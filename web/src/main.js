import { GL } from './gl.js';
import { Scroll } from './scroll.js';
import { Print } from './print.js';
import { World, EYE, FOV, VH, lerp, clamp, sm, seg, quat, CHIP_R, CHIP_H, T } from './world.js';
import { bitmap, tex, lumachroma, maps } from './tex.js';
import { skins, spare } from './skins.js';
import { Flow } from './flow.js';
import { Pins } from './pins.js';
import { unpack } from './yank.js';
import { unrig } from './rig.js';
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)], root = document.documentElement, RP = T.RepeatWrapping;
const get = window.__asset || (n => fetch('/data/' + n)), J = n => get(n).then(r => r.json()), BM = n => get(n).then(r => r.blob()).then(bitmap);
const TX = { aux: ['tex/wood_lean.webp', { wrap: RP, an: 8, fmt: T.RedFormat }], Econe: ['tex/E_cone.png', { mip: false, ws: RP }], Eapron: ['tex/E_apron.png', { mip: false, ws: RP }], Erim: ['tex/E_rimwood.png', { mip: false, ws: RP }], Enum: ['tex/E_num.png', { mip: false, ws: RP }], Efl: ['tex/E_floors.png', { mip: false }], Ecloth: ['tex/E_cloth.png', { mip: false }], env: ['tex/env.webp', { ws: RP }], envb: ['tex/envb.png', { ws: RP }], back: ['tex/back.webp', { ws: RP }], turret: ['tex/turret.png', { mip: false }], top: ['tex/top.webp', {}], stat: ['tex/stat.webp', { mip: false }], ground: ['tex/ground.webp', {}], ground2: ['tex/ground2.webp', {}], ground1b: ['tex/ground1b.webp', {}], Erig: ['tex/E_rig.webp', {}] };
const app = window.app = { t: 0, busy: 0, q: 1, calm: matchMedia('(prefers-reduced-motion: reduce)').matches };
async function boot() {
  // small screens get the same page laid out flat, the table itself needs room
  if (matchMedia('(max-width:820px)').matches || matchMedia('(pointer:coarse) and (max-width:1100px)').matches) return plain();
  mark('start');
  const G = app.G = new GL($('#gl')); const A = { t: {}, s: {} }; const ph = ['cec16de3fed1', '80c78c4dcc5e', '9f614dbac8e7', 'd858da561f13', '85ec28e0a427', '37a80bd0d28c', '69d3be65eac6', '85c8f2ee95ed', '91dc2fc5002b'];
  const [li, wj, wb, photos, yk, cj, rj, rb] = await Promise.all([J('lights.json'), J('wheel.json'), get('wheel.bin').then(r => r.arrayBuffer()), Promise.all(ph.map(n => BM('photo/' + n + '.webp'))), get('yank.bin').then(r => r.arrayBuffer()).then(unpack), J('chase.json'), J('rig.json'), get('rig.bin').then(r => r.arrayBuffer()), document.fonts.load('600 40px Jost'), document.fonts.load('700 40px Jost'), document.fonts.load('400 40px Jost'), document.fonts.load('600 40px Caveat'), ...Object.entries(TX).map(async ([k, [n, o]]) => { A.t[k] = tex(await BM(n), o); }), BM('tex/wood_alb.webp').then(b => { A.t.wood = lumachroma(G, b); }), get('tex/maps.bin').then(r => r.arrayBuffer()).then(b => maps(G, b)).then(m => { A.t.noise = m.noise; A.s.tWarp = m.warp; }), skins(G, BM, A.s, spare(...finest()))]);
  // the graphics chip can be taken away from a sleeping tab: open the page again at the same place, or lay it out flat if it happens at once
  $('#gl').addEventListener('webglcontextlost', e => { e.preventDefault(); app.gone = true; if (performance.now() > 9000) location.reload(); else plain(); });
  mark('files'); A.lights = li; A.yank = yk; A.chase = cj; A.rig = rj; A.rigGeo = await unrig(rj, rb); A.wheel = wj; A.bin = wb; A.photos = [photos[0], photos[1], photos[2], photos[3], [photos[4], photos[5]]]; A.news = photos.slice(6); root.classList.add('gl');
  const W = app.W = new World(G, A); G.before = () => W.cells(); const S = app.S = new Scroll(app.calm); app.flow = new Flow(app); app.pins = new Pins(app); photos.forEach(b => b.close()); mark('scene'); await layout(true); S.where = where; S.land = y => { app.hs = y; if (y > app.L.vh * .5) head(true); };
  addEventListener('resize', () => { clearTimeout(app.rz); app.rz = setTimeout(() => layout(), 120); size(); app.wake(); }); addEventListener('pointermove', e => { app.mx = e.clientX / innerWidth * 2 - 1; app.my = 1 - e.clientY / innerHeight * 2; }, { passive: true }); app.mx = app.my = 0;
  size(); app.flow.first(); app.pins.still(); mark('built'); await warm(); app.frame(0); await sync(); root.classList.add('live'); mark('live'); let last = performance.now(), idle = 0; if (!app.todo) app.pins.start(); const loop = t => { if (app.gone) return; const dt = Math.min(.05, (t - last) / 1000); last = t; tick(dt); idle = app.rest >= 20 && !app.todo && !S.own && !app.dirty ? idle + 1 : 0; if (idle > 40) { app.asleep = true; return; } requestAnimationFrame(loop); };
  // a finished picture needs nothing at all: the page sleeps until somebody touches it
  app.up = () => { if (!app.asleep) return; app.asleep = false; idle = 0; last = performance.now(); requestAnimationFrame(loop); }; for (const e of ['scroll', 'wheel', 'pointermove', 'pointerdown', 'pointerup', 'pointercancel', 'touchstart', 'touchmove', 'keydown', 'keyup', 'input', 'click', 'focusin', 'focusout', 'resize', 'visibilitychange', 'hashchange']) addEventListener(e, app.up, { passive: true, capture: true });
  if (!window.__still) requestAnimationFrame(loop); app.ready = true;
}
// how close the page can get to anything on this screen
const finest = () => { const d = Math.min(devicePixelRatio || 1, 2), h = Math.max(innerHeight, screen.height || 0), w = Math.max(innerWidth, screen.width || 0); return [Math.min(w / 94.5, h / 50) * d / 5.2236, h * d, app.phone]; };
const mark = n => { (app.marks ||= {})[n] = Math.round(performance.now()); }, px1 = new Uint8Array(4), sync = async () => { const g = app.G.gl; g.bindFramebuffer(g.FRAMEBUFFER, null); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px1); await new Promise(r => setTimeout(r)); };
// everything the page will ever draw is drawn once behind the first picture, so no scene stumbles when it is reached
async function plain() {
  root.classList.remove('gl'); root.classList.add('nogl'); const put = async (e, n) => { if (!e || e.querySelector('img')) return; const i = new Image(); i.alt = ''; i.src = URL.createObjectURL(await get('photo/' + n + '.webp').then(r => r.blob())); e.prepend(i); }; const P = ['cec16de3fed1', '80c78c4dcc5e', '9f614dbac8e7', 'd858da561f13', '85ec28e0a427'], N = ['69d3be65eac6', '85c8f2ee95ed', '91dc2fc5002b'];
  $$('[data-card]').forEach((e, i) => put(e, P[i])); $$('[data-shot]').forEach((e, i) => put(e, N[i])); addEventListener('scroll', () => $('header').classList.toggle('solid', scrollY > innerHeight * .3), { passive: true }); app.ready = true;
}
async function warm() {
  if (window.__still) return; const { W, G, L } = app, r = G.r, mats = new Set(), seen = new Set(); for (const sc of [W.flat, W.solid, W.rig.scene]) sc.traverse(o => { if (o.material) mats.add(o.material); }); for (const m of mats) for (const k in m.uniforms) { const v = m.uniforms[k].value; if (v && v.isTexture && !v.isExternalTexture && v.image && !seen.has(v)) { seen.add(v); r.initTexture(v); } } mark('textures'); await new Promise(q => setTimeout(q));
  r.setRenderTarget(G.base); try { await Promise.all([W.flat, W.solid, W.rig.scene].map(sc => r.compileAsync(sc, W.cam))); } catch (e) { } mark('programs'); const [f1, f2, f3] = L.f.map(f => f[0]), [, p2, p3] = L.p.map(p => p[0]), vh = L.vh; app.q = .25; for (const y of [f1 * .1, f1 * .5, f1 * .95]) { app.pins.frame(y, 0, 0, 0); await sync(); } app.q = 1; app.pins.frame(0, 1, 0, 0); await sync(); mark('warm'); app.todo = [f1 + vh, p2 + (f2 - p2) * .55, f2 + vh * .5, p3 + (f3 - p3) * .5, f3 + vh * 2, f3 + L.f[2][1] - vh];
}
function size() { const d = Math.min(devicePixelRatio || 1, 2); app.w = innerWidth; app.h = innerHeight; app.G.size(Math.round(app.w * d), Math.round(app.h * d)); app.d = d; }
// where everything stands on the table for this window
const marksOf = L => [0, L.f[0][0], L.p[1][0], L.f[1][0], L.p[2][0], L.f[2][0], L.f[2][0] + L.f[2][1] - L.vh];
async function layout(first) {
  let kept = null; if (!first && app.L && (app.L.vw !== innerWidth || app.L.vh !== innerHeight)) { const s = app.ls ?? scrollY, B = marksOf(app.L); let i = 0; while (i < 5 && s >= B[i + 1]) i++; kept = [i, (s - B[i]) / Math.max(1, B[i + 1] - B[i])]; } // a resized window stays at the same place of the table
  size(); const rem = parseFloat(getComputedStyle(root).fontSize), pxm = VH / 827 / (rem / 16), top = e => e.getBoundingClientRect().top + scrollY, vh = innerHeight, S = vh * pxm, L = app.L = { rem, pxm, S, vh, vw: innerWidth, fov: FOV }; L.H = S / 2 / Math.tan(FOV / 2 * Math.PI / 180); const f = ['#f1', '#f2', '#f3'].map(s => $(s)), p = ['#hero', '#cloth', '#week'].map(s => $(s)); L.f = f.map(e => [top(e), e.offsetHeight]); L.p = p.map(e => [top(e), e.offsetHeight]);
  if (kept) { const B = marksOf(L), y = B[kept[0]] + kept[1] * (B[kept[0] + 1] - B[kept[0]]); app.S.own = app.S.jump = false; scrollTo(0, y); app.S.y = app.S.to = app.hs = scrollY; }
  L.y1 = -.755; L.y1b = L.y1 - L.f[0][1] * pxm; L.y2 = L.y1b + S; L.y2b = L.y2 - L.f[1][1] * pxm; L.yW2 = L.y2b - .585; L.y3 = L.yW2 - .44; L.y3b = L.y3 - L.f[2][1] * pxm; L.yLea = L.y3b + 34 * rem * pxm; L.yEnd = L.y3b - .5;
  const need = first || app.lw !== innerWidth || app.lr !== rem; app.lw = innerWidth; app.lr = rem; if (need) { const P = app.prints || (app.prints = {}); const k = Math.min(devicePixelRatio || 1, 2); let i = 0; for (const n of ['live', 'connect', 'house']) { const e = f[i++], q = P[n] || (P[n] = new Print(app.G, e, k)); q.k = k; await q.make(); } } L.prints = app.prints; app.W.layout(L); app.flow.layout(L); app.pins.layout(L); app.dirty = true; app.up?.();
}
function where(t) { const L = app.L, r = t.getBoundingClientRect(), y = r.top + scrollY; if (t.id === 'week') return L.p[2][0] + (L.f[2][0] - L.p[2][0]) * .108; if (t.id === 'hero') return 0; if (t.id === 'studio') return app.pins.t1 * .42; return Math.max(0, y); }
app.wake = () => { app.rest = 0; app.up?.(); };
// the menu leaves on the way down and comes back on its own plate, so it never lies over words
const head = off => { const c = $('header').classList; if (off === c.contains('off')) return; c.toggle('off', off); clearTimeout(app.ht); if (off) app.ht = setTimeout(() => c.add('solid'), 460); else c.add('solid'); };
// keeps the refresh rate: the picture in motion gets as many pixels as the graphics chip can deliver right now. At rest it is always full size
const tune = { q: 1, cost: [], ref: 8.33, seen: [], qs: [], ex: null, dt: 8.33 };
function budget(dt) {
  if (app.lockq) return; const g = app.G.gl; if (tune.ex === null) tune.ex = g.getExtension('EXT_disjoint_timer_query_webgl2') || false; const ms = dt * 1000; if (ms > 2 && ms < 40) { tune.seen.push(ms); if (tune.seen.length > 90) { const a = tune.seen.slice().sort((x, y) => x - y); tune.ref = Math.max(6.9, Math.min(16.7, a[18])); tune.seen.length = 0; } tune.dt += (ms - tune.dt) * .12; }
  const z = app.pins.zone || 1; while (tune.qs.length && g.getQueryParameter(tune.qs[0][0], g.QUERY_RESULT_AVAILABLE)) { const [k, zz, q] = tune.qs.shift(), v = g.getQueryParameter(k, g.QUERY_RESULT) / 1e6 / (.12 + .88 * q * q); g.deleteQuery(k); if (v > .1 && v < 400) tune.cost[zz] = tune.cost[zz] ? tune.cost[zz] + (v - tune.cost[zz]) * (v > tune.cost[zz] ? .30 : .08) : v; }
  let want = 1; if (tune.ex) { const c = tune.cost[z]; if (c) want = Math.sqrt(Math.max(.05, (tune.ref * .74 / c - .12) / .88)); } else want = tune.dt > tune.ref * 1.35 ? tune.q * .93 : tune.q + .004; want = clamp(want, .5, 1); tune.q += want < tune.q ? (want - tune.q) * .5 : Math.min(.02, want - tune.q); app.q = tune.q > .97 ? 1 : Math.round(tune.q * 50) / 50;
}
app.tune = tune;
function tick(dt) {
  const moved = app.S.step(dt); app.t += dt; const k = 1 - Math.exp(-dt * 7); app.smx = lerp(app.smx || 0, app.mx, k); app.smy = lerp(app.smy || 0, app.my, k); const mm = Math.abs(app.smx - (app.lmx ?? 9)) + Math.abs(app.smy - (app.lmy ?? 9)) > .0015; if (mm) { app.lmx = app.smx; app.lmy = app.smy; }
  const s = scrollY, L = app.L; const act = app.pins.live(dt, s) | app.flow.live(dt, s, app.S.v); if (moved || s !== app.ls || mm || act || app.dirty) { app.ls = s; app.dirty = false; app.rest = 0; budget(dt); const g = app.G.gl, k = tune.ex && !app.lockq && tune.qs.length < 6 ? g.createQuery() : null; if (k) g.beginQuery(tune.ex.TIME_ELAPSED_EXT, k); app.frame(0); if (k) { g.endQuery(tune.ex.TIME_ELAPSED_EXT); tune.qs.push([k, app.pins.zone || 1, app.q]); } } else if (app.rest < (app.todo ? 3 : 20)) { app.rest++; app.frame(app.rest); } else if (app.todo) { if (app.todo.length) { const q = app.q; app.q = .25; app.pins.frame(app.todo.shift(), 0, 0, 0); app.q = q; app.frame(1); app.rest = 1; } else { app.todo = null; mark('ready'); if (s < L.vh) app.pins.start(); } }
  const v = s - (app.hs ??= s), up = s <= L.vh * .1; if (Math.abs(v) > 6) { head(v > 0 && !up); app.hs = s; } if (up) $('header').classList.remove('off', 'solid');
}
// n = 0: a frame in motion; n > 0: one more sample while the picture stands still
const HX = i => { let f = 1, r = 0, b = 2; while (i) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; }, HY = i => { let f = 1, r = 0, b = 3; while (i) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
app.frame = n => { const s = scrollY, L = app.L, G = app.G, W = app.W, jx = n > 1 ? HX(n) - .5 : 0, jy = n > 1 ? HY(n) - .5 : 0; W.mouse[0] = app.smx || 0; W.mouse[1] = app.smy || 0; G.r.info.reset(); app.pins.frame(s, n, jx, jy); };
app.tick = tick;
app.end = (n, glow, fade) => { const G = app.G; if (n) { G.accumulate(G.base.texture, G.obj.out.texture, n); if (n === 1 || n === 20) G.glow(G.acc.texture, app.none || (app.none = blank()), 1); G.present(G.acc.texture, app.none || (app.none = blank()), 1, glow, fade); } else { G.glow(G.base.texture, G.obj.out.texture, app.q); G.present(G.base.texture, G.obj.out.texture, app.q, glow, fade); } };
function blank() { const t = new T.DataTexture(new Uint8Array(4), 1, 1); t.needsUpdate = true; return t; }
// workshop only: lit cloth seen from above, for what the wheel mirrors
if (window.__still) app.groundMap = async (names, st) => { const { W, G } = app; G.cov.uCov.value.z = 0; W.at(st); W.V.uCN.value = 0; W.light(0, -.6); const keep = []; for (const n in W.sheets) { const o = W.sheets[n]; keep.push([o, o.material, o.visible]); o.visible = names.includes(n); const m = new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: o.material.uniforms, defines: { ...o.material.defines, MODE: 3 }, vertexShader: o.material.vertexShader, fragmentShader: o.material.fragmentShader, depthTest: false, depthWrite: false }); o.material = m; } W.sky.visible = false; const c = new T.OrthographicCamera(-.66, .66, .62, -1.2, .01, 3); c.position.set(0, 0, 1); c.updateMatrixWorld(); { const k = W.cam; W.cam = c; W.cells(); W.cam = k; } const w = 1024, h = 1412, rt = new T.WebGLRenderTarget(w, h, { samples: 4 }); G.r.setRenderTarget(rt); G.r.setClearColor(0, 0); G.r.clear(); G.r.render(W.flat, c); const a = new Uint8Array(w * h * 4); G.r.readRenderTargetPixels(rt, 0, 0, w, h, a); keep.forEach(([o, m, v]) => { o.material = m; o.visible = v; }); const cv = new OffscreenCanvas(w, h), g = cv.getContext('2d'), im = g.createImageData(w, h); im.data.set(a); g.putImageData(im, 0, 0); const b = await cv.convertToBlob({ type: 'image/png' }); return new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); }); };
Object.assign(app, { $, $$ }); app.boot = boot().catch(e => { console.error(e); return plain(); });
