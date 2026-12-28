import { GL } from './gl.js';
import { Scroll } from './scroll.js';
import { Print } from './print.js';
import { World, EYE, FOV, VH, lerp, clamp, sm, seg, quat, CHIP_R, CHIP_H, T } from './world.js';
import { bitmap, tex } from './tex.js';
import { Flow } from './flow.js';
import { Pins } from './pins.js';
import { unpack } from './yank.js';
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)], root = document.documentElement, RP = T.RepeatWrapping;
const get = window.__asset || (n => fetch('/data/' + n)), J = n => get(n).then(r => r.json()), BM = n => get(n).then(r => r.blob()).then(bitmap);
const TX = { wood: ['tex/wood_alb.webp', { wrap: RP, an: 8 }], aux: ['tex/wood_aux.webp', { wrap: RP, an: 8 }], Econe: ['tex/E_cone.png', { mip: false, ws: RP }], Eapron: ['tex/E_apron.png', { mip: false, ws: RP }], Erim: ['tex/E_rimwood.png', { mip: false, ws: RP }], Enum: ['tex/E_num.png', { mip: false, ws: RP }], Efl: ['tex/E_floors.png', { mip: false }], Ecloth: ['tex/E_cloth.png', { mip: false }], weave: ['tex/weave.webp', { wrap: RP, an: 8 }], env: ['tex/env.webp', { ws: RP }], envb: ['tex/envb.png', { ws: RP }], back: ['tex/back.webp', { ws: RP, mip: false }], turret: ['tex/turret.png', { mip: false }], top: ['tex/top.webp', {}], stat: ['tex/stat.webp', { mip: false }], ground: ['tex/ground.webp', {}], ground2: ['tex/ground2.webp', {}], ground1b: ['tex/ground1b.webp', {}] };
const app = window.app = { t: 0, busy: 0, q: 1 };
async function boot() {
  const G = app.G = new GL($('#gl')); const A = { t: {} }; const ph = ['cec16de3fed1', '80c78c4dcc5e', '9f614dbac8e7', 'd858da561f13', '85ec28e0a427', '37a80bd0d28c'];
  const [li, wj, wb, photos, yk, cj] = await Promise.all([J('lights.json'), J('wheel.json'), get('wheel.bin').then(r => r.arrayBuffer()), Promise.all(ph.map(n => BM('photo/' + n + '.webp'))), get('yank.bin').then(r => r.arrayBuffer()).then(unpack), J('chase.json'), document.fonts.load('600 40px Jost'), document.fonts.load('700 40px Jost'), document.fonts.load('400 40px Jost'), document.fonts.load('600 40px Caveat'), ...Object.entries(TX).map(async ([k, [n, o]]) => { A.t[k] = tex(await BM(n), o); })]);
  A.lights = li; A.yank = yk; A.chase = cj; A.wheel = wj; A.bin = wb; A.photos = [photos[0], photos[1], photos[2], photos[3], [photos[4], photos[5]]]; root.classList.add('gl');
  const W = app.W = new World(G, A), S = app.S = new Scroll(); app.flow = new Flow(app); app.pins = new Pins(app); await layout(true); S.where = where;
  addEventListener('resize', () => { clearTimeout(app.rz); app.rz = setTimeout(() => layout(), 120); size(); app.wake(); }); addEventListener('pointermove', e => { app.mx = e.clientX / innerWidth * 2 - 1; app.my = 1 - e.clientY / innerHeight * 2; }, { passive: true }); app.mx = app.my = 0;
  size(); app.flow.first(); app.frame(0); root.classList.add('live'); let last = performance.now(); app.pins.start(); const loop = t => { const dt = Math.min(.05, (t - last) / 1000); last = t; tick(dt); requestAnimationFrame(loop); }; if (!window.__still) requestAnimationFrame(loop); app.ready = true;
}
function size() { const d = Math.min(devicePixelRatio || 1, 2); app.w = innerWidth; app.h = innerHeight; app.G.size(Math.round(app.w * d), Math.round(app.h * d)); app.d = d; }
// where everything stands on the table for this window
async function layout(first) {
  size(); const rem = parseFloat(getComputedStyle(root).fontSize), pxm = VH / 827 / (rem / 16), top = e => e.getBoundingClientRect().top + scrollY, vh = innerHeight, S = vh * pxm, L = app.L = { rem, pxm, S, vh, vw: innerWidth, fov: FOV }; L.H = S / 2 / Math.tan(FOV / 2 * Math.PI / 180); const f = ['#f1', '#f2', '#f3'].map(s => $(s)), p = ['#hero', '#cloth', '#week'].map(s => $(s)); L.f = f.map(e => [top(e), e.offsetHeight]); L.p = p.map(e => [top(e), e.offsetHeight]);
  L.y1 = -.755; L.y1b = L.y1 - L.f[0][1] * pxm; L.y2 = L.y1b + S; L.y2b = L.y2 - L.f[1][1] * pxm; L.yW2 = L.y2b - .585; L.y3 = L.yW2 - .44; L.y3b = L.y3 - L.f[2][1] * pxm; L.yEnd = L.y3b + 40 * rem * pxm;
  const need = first || app.lw !== innerWidth || app.lr !== rem; app.lw = innerWidth; app.lr = rem; if (need) { const P = app.prints || (app.prints = {}); const k = Math.min(devicePixelRatio || 1, 2); let i = 0; for (const n of ['live', 'connect', 'house']) { const e = f[i++], q = P[n] || (P[n] = new Print(app.G, e, k)); q.k = k; await q.make(); } } L.prints = app.prints; app.W.layout(L); app.flow.layout(L); app.pins.layout(L); app.dirty = true;
}
function where(t) { const L = app.L, r = t.getBoundingClientRect(), y = r.top + scrollY; if (t.id === 'week') return L.p[2][0] + L.vh * .55; if (t.id === 'hero') return 0; return Math.max(0, y); }
app.wake = () => { app.rest = 0; };
function tick(dt) {
  const moved = app.S.step(dt); app.t += dt; const k = 1 - Math.exp(-dt * 7); app.smx = lerp(app.smx || 0, app.mx, k); app.smy = lerp(app.smy || 0, app.my, k); const mm = Math.abs(app.smx - (app.lmx ?? 9)) + Math.abs(app.smy - (app.lmy ?? 9)) > .0015; if (mm) { app.lmx = app.smx; app.lmy = app.smy; }
  const s = scrollY, L = app.L; const act = app.pins.live(dt, s) | app.flow.live(dt, s, app.S.v); if (moved || s !== app.ls || mm || act || app.dirty) { app.ls = s; app.dirty = false; app.rest = 0; app.frame(0); } else if (app.rest < 20) { app.rest++; app.frame(app.rest); }
  const h = $('header'), v = s - (app.hs ?? s); if (Math.abs(v) > 6) { h.classList.toggle('off', v > 0 && s > L.vh * .4); app.hs = s; } h.classList.toggle('solid', s > L.vh * .5);
}
// n = 0: a frame in motion; n > 0: one more sample while the picture stands still
const HX = i => { let f = 1, r = 0, b = 2; while (i) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; }, HY = i => { let f = 1, r = 0, b = 3; while (i) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
app.frame = n => { const s = scrollY, L = app.L, G = app.G, W = app.W, jx = n > 1 ? HX(n) - .5 : 0, jy = n > 1 ? HY(n) - .5 : 0; W.mouse[0] = app.smx || 0; W.mouse[1] = app.smy || 0; G.r.info.reset(); app.pins.frame(s, n, jx, jy); };
app.end = (n, glow, fade) => { const G = app.G; if (n) { G.accumulate(G.base.texture, G.obj.out.texture, n); if (n === 1 || n === 20) G.glow(G.acc.texture, app.none || (app.none = blank()), 1); G.present(G.acc.texture, app.none || (app.none = blank()), 1, glow, fade); } else { G.glow(G.base.texture, G.obj.out.texture, app.q); G.present(G.base.texture, G.obj.out.texture, app.q, glow, fade); } };
function blank() { const t = new T.DataTexture(new Uint8Array(4), 1, 1); t.needsUpdate = true; return t; }
// workshop only: lit cloth seen from above, for what the wheel mirrors
if (window.__still) app.groundMap = async (names, st) => { const { W, G } = app; W.at(st); W.V.uCN.value = 0; W.light(0, -.6); const keep = []; for (const n in W.sheets) { const o = W.sheets[n]; keep.push([o, o.material, o.visible]); o.visible = names.includes(n); const m = new T.ShaderMaterial({ glslVersion: T.GLSL3, uniforms: o.material.uniforms, defines: { ...o.material.defines, MODE: 3 }, vertexShader: o.material.vertexShader, fragmentShader: o.material.fragmentShader, depthTest: false, depthWrite: false }); o.material = m; } W.sky.visible = false; const c = new T.OrthographicCamera(-.66, .66, .62, -1.2, .01, 3); c.position.set(0, 0, 1); c.updateMatrixWorld(); const w = 1024, h = 1412, rt = new T.WebGLRenderTarget(w, h, { samples: 4 }); G.r.setRenderTarget(rt); G.r.setClearColor(0, 0); G.r.clear(); G.r.render(W.flat, c); const a = new Uint8Array(w * h * 4); G.r.readRenderTargetPixels(rt, 0, 0, w, h, a); keep.forEach(([o, m, v]) => { o.material = m; o.visible = v; }); const cv = new OffscreenCanvas(w, h), g = cv.getContext('2d'), im = g.createImageData(w, h); im.data.set(a); g.putImageData(im, 0, 0); const b = await cv.convertToBlob({ type: 'image/png' }); return new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); }); };
Object.assign(app, { $, $$ }); app.boot = boot().catch(e => { console.error(e); root.classList.remove('gl'); root.classList.add('nogl'); });
