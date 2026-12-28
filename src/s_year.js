// A year of interest as a ring of 365 coins. Every day another one comes up out of the table.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp, smooth, ease, outC, deg } from './engine.js'; import { Coin } from './coin.js'; import { Turn } from './hand.js'; import { $, $$, money } from './util.js'; import { RATES } from './s_open.js';
const N = 365, RR = 19, DIST = 36.3, LIFT = .141; const SYM = { usd: '$', eur: '€', gbp: '£', chf: 'CHF ' }, IDX = { usd: 0, eur: 1, gbp: 2, chf: 3 }, BENCH = { usd: 'SOFR', eur: '€STR', gbp: 'SONIA', chf: 'SARON' }; const FIRST = new Set([0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]); /* the first day of every month stands taller */ const TICK = [1, 1e5, 1e6, 1e7, 1e9], TT = ['1', '100K', '1M', '10M', '1B'];
const GROUND = `precision highp float; uniform float uDay; uniform float uRot; uniform float uHole; in vec2 q; out vec4 o; const float R=${RR}.;
float dayAt(vec2 p){ return fract((-1.5707963-atan(p.y,p.x)+uRot)/6.2831853)*365.; }
float box(float x,float h,float w){ return clamp((h-abs(x))/w+.5,0.,1.)*min(1.,2.*h/w); }
void main(){ float s=0.; for(int k=0;k<9;k++){ float hz=(float(k)+.5)/9.*1.95; vec2 p=q-vec2(.62,.50)*hz; float hw=sqrt(max(0.,1.-(hz-1.)*(hz-1.))); float b=.10+.34*hz; s+=smoothstep(hw+b,hw-b,abs(length(p)-R))*smoothstep(0.,5.,uDay-dayAt(p)); } s/=9.;
  float r=length(q), d=dayAt(q), up=smoothstep(1.,4.,uDay-d); vec2 er=q/max(r,.01), w=vec2(length(vec2(dFdx(q.x),dFdy(q.x))),length(vec2(dFdx(q.y),dFdy(q.y)))); float wa=abs(er.y)*w.x+abs(er.x)*w.y, wr=abs(er.x)*w.x+abs(er.y)*w.y;
  float a=.40*s+.34*smoothstep(.80,.05,abs(r-R))*up; float arc=(fract(d)-.5)*6.2831853*R/365.; float sl=box(arc,.118,max(wa,.01))*box(r-R,1.02,max(wr,.02))*(1.-smoothstep(-1.,1.5,uDay-d)); float lip=smoothstep(-.12,.12,arc)*.35+.65; a=max(a,sl*.27*lip);
  float c=box(q.x,4.36,max(w.x,.02))*box(q.y,.50,max(w.y,.02))*uHole; a=max(a,c*.40);
  o=vec4(vec3(.012,.045,.17)*a,a); }`;
export function year(X) {
  const { E, L, hands } = X; const u = { uDay: { value: 0 }, uRot: { value: 0 }, uHole: { value: 1 } };
  const s = E.add(new Sprite({ margin: 24.7, ax: 1, ay: .285, dist: DIST, lift: LIFT, depth: 24, z: 3, visible: false, maxAcc: 20 }));
  const mask = new THREE.Mesh(new THREE.PlaneGeometry(90, 90), new THREE.MeshBasicMaterial({ colorWrite: false })); mask.renderOrder = -10; mask.position.z = -.002; s.scene.add(mask);
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(50, 50), new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, transparent: true, depthWrite: false, premultipliedAlpha: true, uniforms: u, vertexShader: 'out vec2 q; void main(){ q=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: GROUND })); s.scene.add(gr);
  const lod = ['rc0.lod', 'rc1.lod'].map(k => { const g0 = X.props[k].geometry; const g = new THREE.BufferGeometry(); g.index = g0.index; for (const a of ['position', 'normal', 'color']) g.setAttribute(a, g0.getAttribute(a)); const at = new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4); at.setUsage(THREE.DynamicDrawUsage); g.setAttribute('aInst', at); const m = new THREE.InstancedMesh(g, X.mat({ mat: 'lod' }), N); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.frustumCulled = false; s.scene.add(m); return { m, at }; });
  const rnd = Array.from({ length: N }, (_, i) => [((i * .754877) % 1), ((i * .56984) % 1), (((i * .381966) % 1) - .5) * 6.28]);
  const back = q => { const c = 1.35; q = clamp(q) - 1; return 1 + (c + 1) * q * q * q + c * q * q; };
  let key = ''; const place = (day, rot, hov, amp) => { let a = 0, b = 0; const M0 = lod[0].m.instanceMatrix.array, M1 = lod[1].m.instanceMatrix.array, A0 = lod[0].at.array, A1 = lod[1].at.array;
    for (let i = 0; i < N; i++) { let dh = Math.abs(((i - hov) % N + N * 1.5) % N - N / 2); const wv = amp * Math.exp(-dh * dh / 26); const h = back((day - i) / 7) ; const up = h + wv * (h > .5 ? .55 : .42) + (FIRST.has(i) ? .36 * clamp(h) : 0); if (up < .02) continue; const th = -Math.PI / 2 - 2 * Math.PI * (i + .5) / N + rot, c = Math.cos(th), n = Math.sin(th); const near = n < -.20; const M = near ? M0 : M1, A = near ? A0 : A1, k = near ? a++ : b++, o = k * 16, z = -1.07 + 2.07 * up; const f = rnd[i][2], cf = Math.cos(f), sf = Math.sin(f);
      // local x,y in the plane of the coin (radial and up), local z along the ring
      M[o] = c * cf; M[o + 1] = n * cf; M[o + 2] = sf; M[o + 3] = 0; M[o + 4] = -c * sf; M[o + 5] = -n * sf; M[o + 6] = cf; M[o + 7] = 0; M[o + 8] = n; M[o + 9] = -c; M[o + 10] = 0; M[o + 11] = 0; M[o + 12] = c * RR; M[o + 13] = n * RR; M[o + 14] = z; M[o + 15] = 1; A[k * 4] = rnd[i][0]; A[k * 4 + 1] = rnd[i][1]; A[k * 4 + 2] = 1; A[k * 4 + 3] = near ? 180 : 72; }
    lod[0].m.count = a; lod[1].m.count = b; for (const l of lod) { l.m.instanceMatrix.needsUpdate = true; l.at.needsUpdate = true; } };
  // the coin the year belongs to: one per currency, only the chosen one is out
  const coins = {}; for (const k of ['eur', 'usd', 'gbp', 'chf']) coins[k] = new Coin(X, k, { margin: 1.12, ax: 1, ay: 1, z: 4, shadow: false, lift: LIFT, dist: 9 }); const T = new Turn(); let cur = 'eur', shown = 'eur'; const swap = new Spring(0, 46, 1);
  hands.add({ hit: (x, y) => coins[shown].hit(x, y), down: () => T.down(), move: (dx, dy, dt) => T.move(dx / coins[shown].s.R, dt), up: q => T.up(q) });
  // hand on the ring: the whole table turns
  const ray = new THREE.Vector3(); const polar = (x, y) => { if (!s.on || !s.tw) return null; const k = E.dpr, c = s.cam; c.clearViewOffset(); c.updateMatrixWorld(); ray.set((x * k - s.dx) / s.pw * 2 - 1, 1 - (y * k - s.dy) / s.ph * 2, .5).unproject(c).sub(c.position); if (ray.z >= -1e-4) return null; const t = (.9 - c.position.z) / ray.z; const px = c.position.x + ray.x * t, py = c.position.y + ray.y * t; const r = Math.hypot(px, py); return Math.abs(r - RR) < 2.6 ? Math.atan2(py, px) : null; };
  let rot = 0, rv = 0, held = false, lastA = 0; hands.add({ hit: (x, y) => polar(x, y) !== null, down: (x, y) => { held = true; rv = 0; lastA = polar(x, y) ?? 0; }, move: (dx, dy, dt, x, y) => { const q = polar(x, y); let da = q === null ? dx / (s.R * RR) : q - lastA; da = ((da + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; if (q !== null) lastA = q; rot += da; rv = lerp(rv, da / dt, .35); }, up: q => { held = false; if (q) rv = 0; } });
  // figures
  let amount = 1e6; const el = { y: $('#rY'), m: $('#rM'), w: $('#rW'), d: $('#rD'), a: $('#amount'), r: $('#range'), s: $('#sym'), e: $('#est') }; let day = 0, txt = ''; const put = (e, v) => { if (e._v !== v) { e._v = v; e.textContent = v; } };
  const show = () => { const Y = amount * RATES[0][IDX[cur]] / 100, y = SYM[cur]; put(el.y, money(Y * clamp(day / N), y)); put(el.m, money(Y / 12, y)); put(el.w, money(Y / N * 7, y)); put(el.d, money(Y / N, y)); };
  const toR = v => { v = clamp(v, 1, 1e9); for (let i = 0; i < 4; i++) if (v <= TICK[i + 1]) return (i + Math.log(v / TICK[i]) / Math.log(TICK[i + 1] / TICK[i])) * 250; return 1000; }, toV = r => { const i = Math.min(3, Math.floor(r / 250)), v = TICK[i] * Math.pow(TICK[i + 1] / TICK[i], r / 250 - i); const p = Math.pow(10, Math.floor(Math.log10(v)) - 1); return Math.max(1, Math.round(v / p) * p); };
  const fill = () => el.r.style.setProperty('--p', el.r.value / 10 + '%'); const setA = (v, from) => { amount = v; if (from !== 'r') el.r.value = toR(v); if (from !== 'a') el.a.value = Math.round(v).toLocaleString('en-US'); fill(); show(); };
  el.r.addEventListener('input', () => setA(toV(+el.r.value), 'r')); el.a.addEventListener('input', () => { const v = +el.a.value.replace(/[^\d]/g, '') || 0; el.a.value = v ? v.toLocaleString('en-US') : ''; setA(clamp(v, 0, 1e9), 'a'); }); el.a.addEventListener('blur', () => setA(amount || 1e6)); $$('#sl .tk button').forEach(b => b.addEventListener('click', () => setA(+b.dataset.v)));
  $$('#calc .cur button').forEach(b => b.addEventListener('click', () => { const k = b.textContent.toLowerCase(); if (k === cur) return; $$('#calc .cur button').forEach(q => q.classList.toggle('on', q === b)); cur = k; swap.t = swap.t + 1; const y = SYM[k]; el.s.textContent = y.trim(); $$('#sl .tk button').forEach((q, i) => q.textContent = y + TT[i]); el.e.textContent = `Estimate based on the current annualised yield of Spiko Smart Cash ${k.toUpperCase()}: ${RATES[0][IDX[k]].toFixed(2)}%, net of fees. The yield varies with ${BENCH[k]}.`; show(); X.wake(); })); fill(); show();
  const dS = new Spring(0, 90, 1), hov = new Spring(0, 80, 1); let hi = 0, ly = 0;
  return {
    sprites: [s, ...Object.values(coins).map(c => c.s)],
    layout() { const r = $('#year').getBoundingClientRect(), y = scrollY; L.year = { top: r.top + y, bottom: r.bottom + y }; },
    tick(dt, t, y) {
      const { vh, vw } = L, S = L.year; const pin = y < S.top ? S.top - y : y > S.bottom - vh ? S.bottom - vh - y : 0; const vis = pin < vh && pin > -vh; s.visible = vis; if (!vis) { for (const k in coins) coins[k].s.visible = false; return false; }
      const px = Math.min(vw * .0191, vh * .0352); s.R = px; s.x = vw / 2; s.y = pin + vh * (L.m ? .585 : .60);
      const p = clamp((y - (S.top - vh * .30)) / (S.bottom - vh * 1.06 - (S.top - vh * .30))); dS.t = p >= 1 ? N + 8 : p * N; if (Math.abs(dS.t - dS.x) > 200) { dS.x = dS.t; dS.v = 0; } const b1 = dS.step(dt); if (!held) { rot += rv * dt; rv *= Math.exp(-dt * 1.7); if (Math.abs(rv) < .002) rv = 0; }
      const a = hands.a || Math.abs(y - ly) > 1 ? null : polar(hands.x, hands.y); if (a !== null && a !== undefined) { hi = ((-Math.PI / 2 - a + rot) / (2 * Math.PI) % 1 + 1) % 1 * N; hov.t = 1; } else hov.t = 0; const b2 = hov.step(dt); ly = y;
      const spin = rot + (p - .5) * .34; day = dS.x; const k = day.toFixed(2) + spin.toFixed(4) + (hov.x > .002 ? hi.toFixed(1) + hov.x.toFixed(3) : '') + px; if (k !== key) { key = k; u.uDay.value = day; u.uRot.value = spin; place(day, spin, hi, hov.x); s.touch(); show(); }
      // the coin itself comes up first, through its own slot
      const rise = outC(1 - pin / vh, .22, .72), R = Math.min(px * 4.3, vh * .165); const b3 = T.step(dt, false), b4 = swap.step(dt); if (Math.abs(swap.t - swap.x) < .5 && shown !== cur) shown = cur; let run = false; const base = s.y + 1; for (const q in coins) { const c = coins[q]; c.s.visible = q === shown; if (!c.s.visible) continue; c.s.clip = base; run = c.set({ x: s.x, y: base - R * .99 + (1 - rise) * 2.05 * R, R, yaw: -14 * deg + T.u + swap.x * 2 * Math.PI }, dt); }
      return held || !!rv || b1 || b2 || b3 || b4 || run;
    }
  };
}
