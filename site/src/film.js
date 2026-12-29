// two films without a player: any moment opens at once and time runs at the pace of a hand
import { THREE, clamp, comp } from './stage.js'; import { sm } from './gl.js'; import { Take } from './take.js'; import { DITHER } from './cine.js'; import { tex } from './assets.js'; import { Wall } from './type.js';
export class Reel {
  constructor(gl, buf, o, still) { this.T = new Take(gl, buf, { ...o, fail: () => this.fail() }); this.n = this.T.n; this.still = still; this.tex = gl.black; this.cur = -1; this.p = 0; if (this.T.dead) this.fail() }
  async fail() { if (this.lost) return; this.lost = true; try { this.tex = tex(await this.still(), { mip: false }); this.fresh = true } catch (e) { console.warn(e) } }
  go(x) { if (this.lost) return; const i = clamp(Math.round(x), 0, this.n - 1), d = this.d = i < this.p ? -1 : i > this.p ? 1 : this.d || 1; this.p = i; const g = this.T.seek(i, d), k = g ? g.i : -1; if (g && (k !== this.cur || g.a !== this.tex)) { this.cur = k; this.tex = g.a; this.fresh = true } }
}
const F = /* glsl */`precision highp float; uniform sampler2D tV; uniform vec4 uO, uF; uniform float uD, uHas, uEnd;
${DITHER}
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uF.xy)/uF.zw; vec3 bg = vec3(.0196,.0196,.0235), c = vec3(0.);
  if(uHas>.5 && q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){ c = texture2D(tV, vec2(q.x, min(q.y*(2./3.), .6661))).rgb; float a = texture2D(tV, vec2(q.x*.5, max(2./3.+q.y/3., .6672))).g; a = clamp((a-.04)/.92, 0., 1.); vec2 e = min(q, 1.-q); float lo = min(1.-q.y, (uEnd-p.y)/uF.w); c *= smoothstep(0., .02, min(e.x, q.y))*smoothstep(0., .16, lo); a *= smoothstep(0., .05, lo); c = max(c-vec3(.012,.014,.016), 0.)*1.014; c *= mix(smoothstep(.004, .06, dot(c, vec3(.34))), 1., a); }
  gl_FragColor = vec4(clamp(dith(bg+c, f), 0., 1.), 1.); }`;
export class Film {
  /* face: she turns away from the pointer. twin: she leaves, twice */
  constructor(st, id, buf, still, o) { this.st = st; this.id = id; this.el = document.querySelector('#' + id); this.h2 = this.el.querySelector('.wl'); this.lines = [this.h2.dataset.lines.split('|'), (this.h2.dataset.m || this.h2.dataset.lines).split('|')]; this.reel = new Reel(st.gl, buf, o, still); this.t = 0; this.v = 0; this.w = null; this.q = comp(F, { tV: { value: this.reel.tex }, uO: { value: new THREE.Vector4() }, uF: { value: new THREE.Vector4() }, uD: { value: 1 }, uHas: { value: 0 }, uEnd: { value: 1e5 } }) }
  layout(S) {
    const { W, H, D } = S, P = S.P, pin = this.id === 'twin'; if (!this.wall || this.wp !== P) { this.wp = P; this.wall = new Wall(this.h2, this.lines[P ? 1 : 0]) }
    if (pin) this.wall.layout(P ? W - 40 : W - 48, { tall: P ? 1.45 : 1.06 }); else { const w = P ? W - 40 : W * .445; this.wall.layout(w, { tall: P ? 1 : Math.min(1.3, H * .60 / (w * .74)), max: 1.9 }); this.w = null }
    this.len = pin && !P ? Math.round(H * .78) : !pin ? Math.round(H * (P ? .37 : .84)) : 0; if (pin) this.el.style.height = H + this.len + 'px'; else { this.el.style.height = 'auto'; this.el.style.setProperty('--lf', this.len + 'px'); this.el.style.marginTop = -H + 'px' } const r = this.el.getBoundingClientRect(); this.y0 = r.top + scrollY; this.h = pin ? H : r.height - this.len; let k = P ? Math.max(W * .00138, H * .00074) * (pin ? .98 : 1.02) : Math.max(W / 1920, H / 1080) * (pin ? 1 : 1.04), y = P ? (pin ? 46 : 50) : 8; const u = this.q.u;
    if (pin && !P) { /* both faces stand clear above the words */ const t = H - 24 - this.wall.H; k = Math.min(k, (t - 40) / 601); y = t - 16 - 651 * k } this.k = k; const ox = pin ? W / 2 - 960 * k : P ? W * .5 - 905 * k : W * .005 - 400 * k; u.uF.value.set(ox, y, 1920 * k, 1080 * k); u.uEnd.value = pin ? H : this.h; u.uD.value = D; this.face = { x: ox + 470 * k * 2, y: y + 330 * k };
  }
  rect(S) { if (this.id === 'face' && S.y < this.y0 - .5) return null; return { x: 0, y: this.len ? clamp(S.y, this.y0, this.y0 + this.len) : this.y0, w: S.W, h: this.h } }
  /* she is already watched while she is only a reflection */
  turn(S, f) { const R = this.reel; if (f < 100) return false; const dx = S.mx - S.W * .5, T = S.over && !S.touch ? 1 - sm(S.W * .08, S.W * .46, Math.hypot(dx, (S.my - S.H * .5) * 1.1)) : sm(108, 150, f) * .9; const w = clamp((T * (R.n - 1) - this.t) * 5.5, -62, 62); this.v += (w - this.v) * (1 - Math.exp(-S.dt * 9)); this.t = clamp(this.t + this.v * S.dt, 0, R.n - 1); R.go(this.t); if (R.fresh) { R.fresh = false; this.q.u.tV.value = R.tex; this.q.u.uHas.value = 1; return true } return false }
  /* the line that is looked at opens like an eye, the others give it room */
  open(S) {
    if (this.id !== 'face') return; const W = this.wall, n = W.n, top = this.y0 + this.len + S.H * (S.P ? 0 : .10) - S.y, on = S.over && !S.touch && !S.calm && !S.P && S.mx > S.W * .5, y = on ? S.my - top : S.P ? W.H * (.5 + .5 * Math.cos(clamp((top + W.H) / (S.H + W.H)) * Math.PI)) : -1e4; if (S.P) return; this.w ??= W.L.map(() => 1); let mv = 0, a = 0; for (let i = 0; i < n; i++) { const h = W.y[i], d = (y - a - h / 2) / (W.H * .30), to = on ? .62 + 1.35 * Math.exp(-d * d) : 1, e = 1 - Math.exp(-S.dt * 9); a += h + W.gap; const o = this.w[i]; this.w[i] += (to - o) * e; mv = Math.max(mv, Math.abs(this.w[i] - o)) } if (mv > .0004) W.set(this.w);
  }
  update(S, vis) {
    if (this.id === 'face' && !vis) return false; const near = S.y + S.H * 1.8 > this.y0 && S.y < this.y0 + this.h + this.len + S.H * .8; if (!near) return false; const R = this.reel; let T;
    if (this.id === 'face') { const dx = S.mx - this.face.x, dy = S.my + S.y - this.y0 - this.face.y, d = Math.hypot(dx, dy * 1.15); T = S.over && !S.touch ? 1 - sm(S.W * .10, S.W * .50, d) : sm(.35, .8, clamp((S.y + S.H - this.y0) / (this.h + S.H))); T *= R.n - 1 } else T = S.P ? clamp((S.y - this.y0 + S.H * .66) / (S.H * .78)) * 46 : /* on a wide screen both of her stay whole: the film ends before the first one would reach its edge */ clamp((S.y - this.y0 + S.H * .16) / (this.len + S.H * .10)) * 82; this.open(S);
    // time has weight: it sets off softly and never jumps
    const mx = this.id === 'face' ? 62 : 74, w = clamp((T - this.t) * 5.5, -mx, mx); this.v += (w - this.v) * (1 - Math.exp(-S.dt * 9)); this.t = clamp(this.t + this.v * S.dt, 0, R.n - 1); R.go(this.t); this.live = true; if (R.fresh) { R.fresh = false; this.q.u.tV.value = R.tex; this.q.u.uHas.value = 1; return true } return false;
  }
  comp(st, c, w) { this.q.u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.q.draw(st.r, w) }
}
