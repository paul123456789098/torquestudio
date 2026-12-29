// first screen: the man, the scanner over his eyes. the slot opens at eye level and behind it runs the belt
import { THREE, clamp, comp, textTex, XRAY } from './stage.js'; import { lerp, sm } from './gl.js'; import { heroPlace, drawWord } from './hero.js'; import { Projector } from './cine.js'; import { Rays, monitor, PITCH } from './rays.js';
const COMP = /* glsl */`precision highp float; uniform sampler2D tFilm, tMan, tWord; uniform vec4 uO, uFilm; uniform float uD, uH, uW, uSlot, uYc, uVid; uniform vec2 uBand; uniform float uV, uAd;
${XRAY}
const vec3 INK = vec3(.039,.043,.047);
vec4 man(vec2 p){ vec2 q = (p-uFilm.xy)/uFilm.zw; if(q.x<=0.||q.x>=1.||q.y<=0.||q.y>=1.) return vec4(0.); if(uVid>.5){ vec3 c = texture2D(tFilm, vec2(q.x, min(q.y*.5,.4995))).rgb; float a = texture2D(tFilm, vec2(q.x, max(.5+q.y*.5,.5005))).g; a = clamp((a-.03)/.94,0.,1.); return vec4(c*a, a); } vec4 c = texture2D(tFilm, q); return vec4(c.rgb*c.a, c.a); }
vec3 real(vec2 p, vec2 w){ float t = texture2D(tWord, w).a; vec4 m = man(p); return mix(XBG, INK, t)*(1.-m.a)+m.rgb; }
vec3 scan(vec2 p, vec2 w){ float t = texture2D(tWord, w).a, b = texture2D(tWord, w, 4.5).a; vec2 q = (p-uFilm.xy)/uFilm.zw; vec3 m = q.x>0.&&q.x<1.&&q.y>0.&&q.y<1. ? texture2D(tMan, q).rgb : vec3(1.); vec3 tw = exp(-(t*.34+max(t-b,0.)*.75)*vec3(1.05,.52,.105)); return XBG*m*tw; }
void main(){ vec2 f = gl_FragCoord.xy; vec2 p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); float dy = p.y-uYc; if(abs(dy)<uSlot){ float g = uSlot-abs(dy); gl_FragColor = vec4(0.,0.,0., uAd*(.62*exp(-g/7.)+.34*exp(-g/34.))); return; }
  p.y -= sign(dy)*uSlot; vec2 w = vec2(p.x/uW, p.y/uH); bool in1 = uV>.5 ? abs(p.y-uBand.x)<uBand.y : abs(p.x-uBand.x)<uBand.y; gl_FragColor = vec4(in1 ? scan(p,w) : real(p,w), 1.); }`;
export const OFF = [[0, .30], [.05, .92], [.10, .10], [.17, .55], [.21, 0]], ON = [[0, .42], [.05, 0], [.13, .78], [.19, .10], [.28, 1]];
/* a tube that goes out or comes on: never evenly */
export class Lamp { constructor(v) { this.v = this.to = v; this.t = 9 } go(to, dt, calm) { if (to !== this.to) { this.to = to; this.t = 0; if (calm) { this.t = 9; this.v = to } } if (this.t > .5) return false; this.t += dt; let v = to ? 0 : 1; for (const [a, b] of to ? ON : OFF) if (this.t >= a) v = b; if (this.t > .5) v = to; const d = v !== this.v; this.v = v; return d } }
const HERO = 20, DW = .62;
export class Gate {
  constructor(st, A, data, take) {
    this.st = st; this.A = A; this.el = document.querySelector('#gate'); this.band = { x: 0, w: 0, tx: 0, tw: 0 }; this.sweep = -1; this.pj = new Projector(st, take); this.rays = new Rays(st.gl, data); this.mon = monitor(); this.win = { x: 0, y: 0, w: 0, h: 0, k: 0 }; this.lamp = new Lamp(1);
    this.items = data.map((d, i) => ({ d, i, lab: document.querySelector(`#frames [data-id=${d.id}]`) })); this.slot = 0; this.film = 'wait';
    this.c2 = comp(COMP, { tFilm: { value: A.eyes }, tMan: { value: A.xman }, tWord: { value: st.gl.black }, uO: { value: new THREE.Vector4() }, uFilm: { value: new THREE.Vector4() }, uD: { value: 1 }, uH: { value: 1 }, uW: { value: 1 }, uSlot: { value: 0 }, uYc: { value: 0 }, uVid: { value: 0 }, uBand: { value: new THREE.Vector2(0, 0) }, uV: { value: 0 }, uAd: { value: 1 } });
  }
  layout(S, top) {
    const u = this.c2.u, { W, H, D } = S, V = this.V = S.P; this.top = top; u.uV.value = V ? 1 : 0; const pl = heroPlace(W, H, top, S.Hs); this.eyeY = pl.eye; const step = V ? Math.min(400, H * .5) : 450; this.T = { a: 110, b: 170, c: V ? 620 : 720, first: V ? 700 : 830, step, last: (V ? 700 : 830) + 5 * step }; this.len = Math.round(this.T.last + 192); this.el.style.height = H + this.len + 'px'; this.y0 = this.el.getBoundingClientRect().top + scrollY;
    u.uFilm.value.set(...pl.film); u.uYc.value = this.eyeY; u.uW.value = W; u.uH.value = H; u.uD.value = D; u.tWord.value = textTex(this.st.gl, W, H, D, x => drawWord(x, W, H, D, pl, '#000'), u.tWord.value === this.st.gl.black ? null : u.tWord.value); this.s = -1; this.box = null;
  }
  rect(S) { return S.y > this.y0 + this.len + .5 ? null : { x: 0, y: clamp(S.y, this.y0, this.y0 + this.len), w: S.W, h: S.H } }
  play() { const v = this.A.film; if (this.film !== 'wait') return; this.film = 'on'; v.play().then(() => { if (this.film !== 'on') return; this.c2.u.tFilm.value = this.vt ??= new THREE.VideoTexture(v); this.vt.flipY = false; this.vt.colorSpace = THREE.NoColorSpace; this.vt.generateMipmaps = false }).catch(() => this.end()) }
  end() { if (this.film === 'end') return; this.film = 'end'; this.c2.u.tFilm.value = this.A.still; this.c2.u.uVid.value = 0; this.st.need = 2; this.sweep = 0; this.vt?.dispose() }
  /* page to belt: slow where a frame stands well, quick in between */
  travel(s) {
    const T = this.T, k = PITCH * (1 - DW) / T.step; if (s < T.first) { const h = T.first - 60, u = clamp((s - 60) / h), a = -345, b = HERO, m0 = .12 * h, m1 = k * h; return ((2 * u - 3) * u * u + 1) * a + ((u - 2) * u + 1) * u * m0 + (3 - 2 * u) * u * u * b + (u - 1) * u * u * m1 }
    const u = (s - T.first) / T.step; if (u > 5) return Math.min(PITCH * 5 + HERO + (s - T.last) * k, PITCH * 5 + 75); return HERO + PITCH * (u - DW / (2 * Math.PI) * Math.sin(2 * Math.PI * u));
  }
  update(S, vis) {
    const u = this.c2.u, s = clamp(S.y - this.y0, 0, this.len), T = this.T, { W, H } = S; let dirty = false; if (s !== this.s) { this.s = s; dirty = true } this.live = false; if (!vis) { if (S.y > this.y0 + this.len) this.slot = u.uSlot.value = Math.max(this.eyeY, H - this.eyeY) + 4; if (this.now?.on) for (const it of this.items) if (it.on) { it.on = false; it.lab.classList.remove('on') } return false } const V = this.V;
    const v = this.A.film; if (this.film === 'on') { this.live = true; if (v.readyState >= 2 && v.currentTime > 0) u.uVid.value = 1; dirty = true; if (v.ended || s > T.c) this.end() }
    const u1 = sm(0, 1, clamp(s / T.a)), u2 = sm(0, 1, clamp((s - T.b) / (T.c - T.b))), full = Math.max(this.eyeY, H - this.eyeY) + 4, h1 = V ? 46 : 74 * Math.min(1.15, H / 827); this.slot = u.uSlot.value = u1 * h1 + u2 * (full - h1); u.uAd.value = 1 - u2;
    // scanner over the portrait
    const B = this.band, bw = V ? Math.min(H * .082, 70) : Math.min(W * .135, 215); if (this.sweep >= 0) { this.sweep += S.dt / 2.3; const q = this.sweep; B.tx = V ? lerp(-bw, this.eyeY, sm(0, 1, clamp(q))) : lerp(W + bw, W * .5, sm(0, 1, clamp(q))); B.x = B.tx; B.tw = bw; if (q >= 1 || S.over && q > .1) { this.sweep = -1; this.rested = !S.over } dirty = true } else if (S.over && !S.touch) { B.tx = V ? S.my : S.mx; B.tw = bw; this.rested = false } else if (!this.rested) B.tw = 0;
    if (this.film !== 'end') B.tw = 0; if (this.slot > (V ? bw : 8)) B.tw = 0; const e = 1 - Math.exp(-S.dt * 15), x = B.x, w = B.w; if (B.w < 1) B.x = B.tx; B.x += (B.tx - B.x) * e; B.w += (B.tw - B.w) * (1 - Math.exp(-S.dt * 11)); if (Math.abs(B.x - x) + Math.abs(B.w - w) > .06) dirty = true; else { B.x = B.tx; B.w = B.tw } u.uBand.value.set(B.x, B.w < .5 ? -1 : B.w);
    // the belt
    if (this.slot > .5 || S.y < 4) {
      const P = this.pj; if (V) { const h = Math.min(H * .62, W * 1.12), z = h / Math.max(W / 1920, h / 1080) / 1080; P.fit(W, h, .478, .5, 1, 0, 0); this.fy = lerp(this.eyeY - h * .70, (H - h) * .40, u2); P.u.uFit.value.y += this.fy; this.fh = h } else { P.fit(W, H, .5, .62); this.fy = 0; P.u.uFit.value.y += (this.eyeY - H * .70) * (1 - u2); this.fh = H }
      this.z = this.travel(s); this.lamp.go(s < T.last + 146 ? 1 : 0, S.dt, S.calm) && (dirty = true); P.u.uEx.value = this.lamp.v; if (P.lean(S, 16, 9, .62)) dirty = true; if (P.go(this.z, S.dt, S.calm)) dirty = true; this.z = P.T.value(P.pos); this.live = true; this.dark = this.lamp.v < .3; if (this.watch(S, u2)) dirty = true; this.labels(S, u2);
    }
    return dirty;
  }
  /* the monitor hangs on the curtain, right above the way out: what slides through it as a shadow of itself comes out below as a thing. and it comes to the hand */
  watch(S, u2) {
    const W = S.W, H = S.H, V = this.V, M = this.win, w = V ? W * .52 : Math.min(420, W * .26), h = w * .66, F = this.pj.u.uFit.value; const over = S.over && !S.touch && !V && u2 > .98 && S.my > this.top - 40; const hx = F.x + F.z * (V ? .372 : .357), hy = F.y + F.w * .278, tx = over ? S.mx : hx, ty = over ? S.my : hy; const on = u2 > .985 && this.lamp.v > .5 && this.s < this.T.last + 140 && (over || this.z < PITCH * 5 - 190) ? 1 : 0; if (!M.k) { M.x = tx; M.y = ty } const e = 1 - Math.exp(-S.dt * (over ? 16 : 7)), x0 = M.x, y0 = M.y, k0 = M.k; M.x += (tx - M.x) * e; M.y += (ty - M.y) * e; M.k = on; M.w = w; M.h = h; M.bx = [clamp(M.x - w / 2, 0, W - w), clamp(M.y - h / 2, 0, H - h), w, h]; return Math.abs(M.x - x0) + Math.abs(M.y - y0) > .05 || k0 !== M.k;
  }
  labels(S, u2) { const z = this.z; for (const it of this.items) { const t = z - PITCH * it.i, on = u2 > .9 && t > -165 && t < 150 && this.lamp.v > .5; if (it.on !== on) { it.on = on; it.lab.classList.toggle('on', on) } if (on) this.now = it } }
  xray(st, c) { const M = this.win; if (!M.k || this.slot < 200) return; const D = Math.min(st.S.D * 1.5, 3), F = this.pj.u.uFit.value; M.sz = this.rays.draw(st, st.xr, this.z, F, M.bx, Math.min(D, st.w / M.w, st.h / M.h)) }
  real(st, c) { if (this.slot > .5) this.pj.work(st, c, { band: [this.eyeY - this.slot, this.eyeY + this.slot] }) }
  comp(st, c, w) {
    const r = st.r, D = st.S.D; if (this.slot > .5) { const a = Math.max(0, this.eyeY - this.slot), b = Math.min(st.S.H, this.eyeY + this.slot), y1 = c.y + c.h - (a - c.oy) * D, y0 = c.y + c.h - (b - c.oy) * D; r.setScissor(c.x, Math.max(c.y, Math.floor(y0)), c.w, Math.max(0, Math.min(c.y + c.h, Math.ceil(y1)) - Math.max(c.y, Math.floor(y0)))); this.pj.draw(st, c); const M = this.win; if (M.k && this.slot > 200) { const q = this.mon.u; q.tX.value = st.xr.texture; q.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); q.uW.value.set(...M.bx); q.uCv.value.set(st.w, st.h); q.uSz.value.set(...M.sz); q.uGo.value.copy(this.pj.u.uGo.value); q.uD.value = D; this.mon.draw(r, 0) } r.setScissor(c.x, c.y, c.w, c.h) }
    if (this.slot < Math.max(this.eyeY, st.S.H - this.eyeY) + 2) { this.c2.u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.c2.draw(r, 0) }
  }
  lift() { return Math.max(0, this.st.S.y - this.y0 - this.len) }
  hit(x, y) { if (this.slot < 300 || !this.now?.on) return null; const F = this.pj.u.uFit.value, a = (x - F.x) / F.z, b = (y - F.y) / F.w; return a > .16 && a < .9 && b > .36 && b < .98 ? this.now : null }
}
