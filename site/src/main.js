import * as T from 'three';
import { Stage, U, shadowMats, lin, MAXP } from './gl.js';
import { Scroller } from './scroll.js';
import { Painter } from './paint.js';
import { tex } from './obj.js';
import { Mood } from './mood.js';
import { Hero, Services, More, Fee, Pricing, How, Advisors, Homes, Press, Faq, End } from './sections.js';

const mk = k => window.__lg && __lg.push(['@' + k, Math.round(performance.now() - (window.__t0 || 0))]);
const A = window.__A || {}, q = new URLSearchParams(location.search), DEV = q.has('dev'), $ = s => document.querySelector(s);
const C = { st: null, W: 0, H: 0, s: 1, v: 0, y: 0, D: 1, A, $, DEV, q, dirty: true };
const SEC = [['hero', Hero, '#F8F6F2'], ['services', Services, '#F8F6F2'], ['more', More, '#FF6B1A'], ['fee', Fee, '#00303C'], ['pricing', Pricing, '#F8F6F2'], ['how', How, '#F8F6F2'], ['advisors', Advisors, '#F8F6F2'], ['homes', Homes, '#F8F6F2'], ['press', Press, '#F8F6F2'], ['faq', Faq, '#F8F6F2'], ['end', End, '#00303C']];

(async () => {
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; if (!DEV) window.scrollTo(0, 0);
  if (q.has('bench')) window.__lg = []; let st; try { st = C.st = new Stage($('#gl')); } catch (e) { document.documentElement.classList.add('no-gl'); return; }
  const root = document.documentElement; st.r.domElement.addEventListener('webglcontextlost', e => { e.preventDefault(); root.classList.remove('ready', 'painted'); root.classList.add('no-gl'); }); st.r.domElement.addEventListener('webglcontextrestored', () => location.reload()); // the page stays readable if the graphics card is taken away
  mk('stage'); window.C = C; window.U = U; const P = C.painter = new Painter(st), sc = C.sc = new Scroller();
  const bar = $('#hdr'); let ly = 0;
  const [pl] = await Promise.all([tex(A.plaster, false, true), document.fonts.load('300 40px Ivy'), document.fonts.load('italic 400 40px Ivy'), document.fonts.load('400 20px Proxima'), document.fonts.load('600 20px Proxima'), document.fonts.load('700 20px Proxima')]); U.uPl.value = pl; mk('fonts');
  const sm = shadowMats(); st.depthMat = st.idepthMat = sm.depthMat; st.maskMat = st.imaskMat = sm.maskMat; await st.env(A.env); mk('room');
  const mood = C.mood = new Mood(C), S = C.S = SEC.map(([id, K, col]) => { const x = new K(C, $('#' + id)); x.col = col; x.id = id; return x; }); let pins = [];
  const virt = y => { let v = y; for (const p of pins) v -= Math.min(Math.max(y - p.top, 0), p.len); return v; }; C.real = (id) => { const e = $('#' + id); return e ? e.offsetTop : 0; };
  // a phone's address bar comes and goes: the wall is built once for the tallest view
  const coarse = matchMedia('(pointer:coarse)').matches, tall = () => { const e = document.createElement('i'); e.style.cssText = 'position:fixed;top:0;height:100lvh;width:1px;visibility:hidden'; document.body.appendChild(e); const h = e.offsetHeight; e.remove(); return h; };
  const layout = () => {
    const W = C.W = document.documentElement.clientWidth, H = C.H = coarse ? Math.max(innerHeight, tall()) : innerHeight; const s = C.s = (DEV && +q.get('s')) || Math.max(.5, Math.min(W / 1512, H / 827)); document.documentElement.style.fontSize = 10 * s + 'px'; U.uS.value = s;
    const dr = devicePixelRatio || 1, dpr = DEV ? +(q.get('dpr') || 1) : Math.min(2, dr, dr * Math.min(1, screen.width / W)); st.resize(W, H, dpr * (C.q_ || 1)); C.D = st.D; pins = []; let cut = 0; C.tall = 0;
    for (const x of S) { const e = x.el, top = e.offsetTop, h = e.offsetHeight; x.rtop = top; x.top = top - cut; x.off0 = cut; x.hs = 0; if (e.classList.contains('pin')) { const k = e.firstElementChild, sh = k.offsetHeight, up = parseFloat(getComputedStyle(k).top) || 0, len = h - sh; x.rtop = top - up; pins.push({ top: x.rtop, len }); x.len = len; cut += len; x.h = x.hs = sh; if (sh < H - 1) C.tall = 1; } else { x.h = h; x.len = 0; } }
    C.v = virt(C.y = window.scrollY); let k = 0; C.bk = {}; U.uPc.value.forEach(p => p.set(1, 1, 1, 1e9)); for (const x of S) { if (k && x.col === S[S.indexOf(x) - 1].col) continue; C.bk[x.id] = k; U.uPc.value[k].set(...lin(x.col).toArray(), k ? x.top : -1e6); U.uPg.value[k].set(x.id === 'end' ? 2 : x.col === '#00303C' ? .74 : x.col === '#FF6B1A' ? .62 : .56, 0, .30, 0); k++; }
    mood.layout(); mood.set(C.v); for (const x of S) x.layout(); P.build(box => { const x = S.find(x => x.el === (box.closest('section'))); return x.top; }); C.dirty = true;
  };
  await document.fonts.ready; layout(); mk('layout'); const pg = st.prepPage(); let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { // stay at the same place of the same scene
    if (coarse && document.documentElement.clientWidth === C.W) return; const y = C.y, x = S.filter(x => x.rtop <= y + 1).at(-1) || S[0], f = (y - x.rtop) / (x.len || x.h); layout(); const t = Math.round(x.rtop + f * (x.len || x.h)); window.scrollTo(0, t); sc.y = sc.t = C.y = window.scrollY; sc.own = false; layout.done && layout.done(); C.v = virt(C.y); C.dirty = true; }, 60); });
  // in a window taller than a pinned scene its neighbours are in view as well: their text waits together with the wall
  const hold = () => { if (!C.tall && !C.held) return; C.held = C.tall; for (const x of S) { const q = x.len ? Math.min(Math.max(C.y - x.rtop, 0), x.len) : 0, d = C.tall ? Math.round(C.y - C.v - x.off0 - q) : 0; if (d !== (x.sh_ || 0)) { x.sh_ = d; x.el.style.transform = d ? `translateY(${d}px)` : ''; } } };
  C.relayout = layout; C.kick = () => { C.dirty = true; };
  await Promise.all(S.slice(0, DEV ? 99 : 1).map(x => x.init())); mk('hero init'); for (const x of S.slice(0, DEV ? 99 : 1)) { x.ready = true; x.layout(); } mk('settle');
  const prog = x => { x.p = x.len ? Math.min(1, Math.max(0, (C.y - x.rtop) / x.len)) : Math.min(1, Math.max(0, (C.v + C.H - x.top) / (C.H + x.h))); };
  const frame = dt => { // returns true when something moved
    let m = false; mood.set(C.v); for (const x of S) { const on = !!x.ready && x.near(C.v); x.g.visible = on; if (!on) continue; prog(x); x.gust(sc.v); if (x.update(dt)) m = true; } P.cull(C.v, C.H); return m; };
  if (DEV) { window.__go = (y, n = 60, dt = 1 / 60) => { const y0 = C.y; for (let i = 1; i <= n; i++) { C.y = y0 + (y - y0) * Math.min(1, i / Math.max(1, n * .4)); C.v = virt(C.y); frame(dt); } window.scrollTo(0, y); C.y = y; C.v = virt(y); hold(); frame(dt); for (const x of S) if (x.g.visible) { x.pose(); x.sync(); x.after && x.after(); } st.render(C.v); if (window.__acc) for (let i = 0; i < (window.__acc > 1 ? window.__acc : 48); i++) { st.still(C.v); const gl = st.r.getContext(), px = new Uint8Array(4); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } hdr(); return document.documentElement.scrollHeight; }; window.__step = (y, dt = 1 / 60) => { C.y = y; C.v = virt(y); frame(dt); }; C.y = 0; C.v = 0; if (+(q.get('y') || 0) < 2000) for (let i = 0; i < 130; i++) frame(1 / 60); __go(+(q.get('y') || 0), +(q.get('n') || 60)); document.documentElement.classList.add('ready'); window.__ready = 1; document.documentElement.classList.add('painted'); return; }
  // pointer: pass a hand through things, take hold of one, let it go
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, eye = { x: 0, y: 0, vx: 0, vy: 0 }, look = dt => { const h = Math.min(dt, .02), n = Math.max(1, Math.ceil(dt / h)); let on = false; for (let i = 0; i < n; i++) for (const [k, q, v] of [['ex', 'x', 'vx'], ['ey', 'y', 'vy']]) { const d = eye[q] * C.s - st[k]; if (Math.abs(d) < .12 && Math.abs(eye[v]) < .8) { eye[v] = 0; continue; } eye[v] += (d * 52 - eye[v] * 14.4) * h; st[k] += eye[v] * h; on = true; } return on; };
  document.addEventListener('pointerleave', () => { eye.x = eye.y = 0; });
  const pt = { x: 0, y: 0, vx: 0, vy: 0, t: 0 }; let held = null, hs = null; const at = e => { pt.x = e.clientX; pt.y = e.clientY; };
  const find = () => { for (const x of S) if (x.g.visible) { const L = x.pick(pt.x, pt.y); if (L) return [x, L]; } return null; };
  addEventListener('pointermove', e => { const n = performance.now(), d = Math.max(8, n - pt.t) / 1000, vx = (e.clientX - pt.x) / d, vy = (e.clientY - pt.y) / d; pt.vx += (vx - pt.vx) * .5; pt.vy += (vy - pt.vy) * .5; pt.t = n; at(e); if (held) { hs.drag(held, pt, vx); return; } if (e.pointerType !== 'mouse') return; if (!calm) { eye.x = (e.clientX / C.W - .5) * 340; eye.y = (.5 - e.clientY / C.H) * 170; } let h = false; for (const x of S) if (x.g.visible) { x.breeze(pt.x, pt.y, pt.vx, pt.vy); x.hover && x.hover(pt.x, pt.y); } const f = !e.target.closest('a,button') && find(); h = !!f; document.body.classList.toggle('grab', h); }, { passive: true });
  addEventListener('pointerdown', e => { if (e.button || e.target.closest('a,button')) return; at(e); const f = find(); if (!f) return; [hs, held] = f; hs.take(held, pt); document.body.classList.add('grabbing'); if (e.pointerType === 'mouse') e.preventDefault(); });
  const drop = () => { if (held) { hs.release(held, pt); held = null; document.body.classList.remove('grabbing'); } }; addEventListener('pointerup', drop); addEventListener('pointercancel', drop); addEventListener('blur', drop);
  document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => { const id = a.getAttribute('href').slice(1); e.preventDefault(); sc.to(id === 'top' ? 0 : C.real(id)); }));
  let last = performance.now(), idle = 0;
  function hdr() { const y = C.y; if (y < 40) { bar.className = ''; ly = y; } else if (y > ly + 6) { bar.className = 'hide'; ly = y; } else if (y < ly - 6) { bar.className = 'solid'; ly = y; } } C.hdr = hdr;
  let drew = false; const loop = t => { requestAnimationFrame(loop); const c0 = performance.now(); st.pace(t - last, drew); const dt = Math.min(.04, (t - last) / 1000); last = t; drew = false; const mv = sc.step(dt) || sc.y !== C.y; if (mv || C.dirty) { C.y = sc.y; C.v = virt(C.y); hold(); hdr(); } const lk = look(dt), m = frame(dt); if (mv || m || lk || C.dirty) { for (const x of S) if (x.g.visible) { x.pose(); x.sync(); x.after && x.after(); } st.render(C.v); drew = true; if (!C.f1) { C.f1 = 1; mk('frame 1'); } idle = 0; C.dirty = false; C.cpu = performance.now() - c0; } else if (++idle > 3 && C.st.nAcc < 48) st.still(C.v); };
  // the first screen is a still picture until the things behind it are ready; the rest of the page loads under it, and goes on in the gaps between frames once somebody starts to scroll
  let open; const gate = new Promise(r => { open = r; }), ch = new MessageChannel(), hush = () => new Promise(r => { ch.port1.onmessage = () => r(); ch.port2.postMessage(0); });
  const rest = () => C.open ? new Promise(r => (window.requestIdleCallback ? requestIdleCallback(() => r(), { timeout: 60 }) : setTimeout(r, 12))) : hush();
  const early = () => { if (!C.open) root.classList.add('quick'); open(); }; for (const k of ['wheel', 'pointerdown', 'keydown', 'touchstart']) addEventListener(k, early, { once: true, passive: true }); addEventListener('scroll', () => { if (window.scrollY > 1) early(); }, { passive: true }); if (sc.t > 1 || window.scrollY > 1) early(); setTimeout(() => open(), Math.max(0, 2600 - performance.now() + (window.__t0 || 0)));
  frame(1 / 60); for (const x of S) if (x.g.visible) { x.pose(); x.sync(); x.after && x.after(); } await st.warm(S[0].g, rest); st.render(C.v); mk('hero frame');
  gate.then(() => { mk('open'); C.open = true; C.dirty = true; last = performance.now(); requestAnimationFrame(loop); requestAnimationFrame(() => { document.documentElement.classList.add('ready'); setTimeout(() => { document.documentElement.classList.add('painted'); S[0].go = true; }, root.classList.contains('quick') ? 170 : 520); }); });
  for (const x of S.slice(1)) { try { const q0 = performance.now(); await x.init(); window.__lg && __lg.push(['INIT ' + x.id, Math.round(performance.now() - q0)]); x.layout(); await st.warm(x.g, rest); x.ready = true; C.dirty = true; } catch (e) { console.error(x.id, e); } }
  await st.warmText(rest); mk('all'); open();
  window.__loaded = Math.round(performance.now());
  if (q.has('bench')) { // drive the page at a steady pace and note the frame times, section by section
    window.__runBench = async (pps = 1800) => { const R = {}, max = document.documentElement.scrollHeight - innerHeight; let y = 0, lt = performance.now(); window.scrollTo(0, 0); sc.y = sc.t = 0; await new Promise(r => setTimeout(r, 600)); lt = performance.now(); return new Promise(res => { const tick = t => { const d = t - lt; lt = t; y += pps * Math.min(d, 50) / 1000; const x = S.filter(x => x.rtop <= y + innerHeight / 2).at(-1); (R[x.id] = R[x.id] || []).push([d, C.cpu || 0]); if (y >= max) { const o = {}; for (const k in R) { const a = R[k].map(v => v[0]).sort((p, q) => p - q), c = R[k].map(v => v[1]).sort((p, q) => p - q); o[k] = { n: a.length, avg: +(a.reduce((p, v) => p + v, 0) / a.length).toFixed(1), p50: +a[a.length >> 1].toFixed(1), p95: +a[Math.floor(a.length * .95)].toFixed(1), max: +a.at(-1).toFixed(0), cpu: +c[c.length >> 1].toFixed(1), cpu95: +c[Math.floor(c.length * .95)].toFixed(1) }; } window.__bench = o; res(o); return; } window.scrollTo(0, y); requestAnimationFrame(tick); }; requestAnimationFrame(tick); }); }; }
})();
