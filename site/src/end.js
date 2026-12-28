// the belt has stopped. one tray is left and the lamps go out over it, each lamp is its own exposure
import { THREE, clamp, comp } from './stage.js'; import { GRAIN, stock } from './cine.js'; import { Lamp } from './gate.js';
const FRAG = /* glsl */`precision highp float; uniform sampler2D t0, t1, t2, tG; uniform vec4 uO, uFit, uTop; uniform float uD, uSplit, uGr; uniform vec3 uL, uTo; uniform vec2 uGo;${GRAIN}
vec3 l(sampler2D t, vec2 q){ vec3 c = texture2D(t, q).rgb; return pow(c, vec3(2.2))*6.; }
vec3 print(vec3 y){ y = max(vec3(dot(y, vec3(.93,.055,.015)), dot(y, vec3(.03,.935,.035)), dot(y, vec3(.01,.07,.92))), 0.); float L = dot(y, vec3(.25,.65,.10)); y = max(vec3(L)+(y-L)*1.06, 1e-6); vec3 z = 1./(1.+exp(-4.*log2(y/.18)*.1984)); z = clamp((z-.004)/.981, 0., 1.); float k = dot(z, vec3(.3,.6,.1)); return clamp(z+clamp(1.-k*2.2,0.,1.)*k*vec3(-.10,.012,.055)+clamp(k*1.6-.6,0.,1.)*vec3(.010,.004,-.016), 0., 1.); }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); vec4 F = p.y < uSplit ? uTop : uFit; vec2 q = (p-F.xy)/F.zw; /* when the lamps are out the hand holds a torch: a hot middle, a ring, a soft edge */
  float d = length((p-uTo.xy)*vec2(1.,1.06))/uTo.z, torch = uTo.z > 1. ? 1.5*exp(-d*d*2.6)+.30*exp(-pow((d-.92)*5.2, 2.))+.10*exp(-d*1.15) : 0.; torch *= 1.-uL.x; vec3 c = print(l(t0,q)*(uL.x+torch*vec3(1.,.985,.94))+l(t1,q)*uL.y+l(t2,q)*uL.z);
  c = stock(c, f); gl_FragColor = vec4(clamp(c, 0., 1.), 1.); }`;
/* where things lie in the picture, as shares of it: the tray, the card in the tray */
const TR = { x: .7176, y: .486, w: .430 }, CD = { x: .5545, y: .2845, w: .3264, h: .4010 };
export class End {
  constructor(st, A) { this.st = st; this.el = document.querySelector('#end'); this.a = new Lamp(0); this.b = new Lamp(0); this.tick = 0; this.q = comp(FRAG, { t0: { value: A.end0 }, t1: { value: A.end1 }, t2: { value: A.end2 }, tG: { value: stock() }, uO: { value: new THREE.Vector4() }, uFit: { value: new THREE.Vector4() }, uTop: { value: new THREE.Vector4() }, uD: { value: 1 }, uSplit: { value: -1 }, uGr: { value: .078 }, uL: { value: new THREE.Vector3() }, uTo: { value: new THREE.Vector3(0, 0, 0) }, uGo: { value: new THREE.Vector2(0, 1.4) } }) }
  layout(S) {
    const r = this.el.getBoundingClientRect(), { W } = S, u = this.q.u; this.y0 = r.top + scrollY; this.h = r.height; const H = this.h, V = S.P; let w, h, x, y; if (V) { w = W * .97 / TR.w; h = w * 9 / 16; x = W / 2 - w * TR.x; y = H * .53 - h * TR.y; const w2 = W / .478, h2 = w2 * 9 / 16; u.uTop.value.set(-w2 * .012, this.h * .085 - h2 * .20, w2, h2); u.uSplit.value = this.h * .085 + h2 * .555 } else { const k = Math.max(W / 16, H / 9); w = k * 16; h = k * 9; x = (W - w) * .5; y = (H - h) * .5; u.uSplit.value = -1 }
    u.uFit.value.set(x, y, w, h); const e = this.el.style, P = (k, v) => e.setProperty(k, v.toFixed(1) + 'px'); P('--ex', x + CD.x * w); P('--ey', y + (CD.y + CD.h * .53) * h); P('--ew', CD.w * w); P('--eh', CD.h * .47 * h); e.setProperty('--em', (CD.w * w / 252).toFixed(3) + 'px'); this.s = null;
  }
  rect(S) { return { x: 0, y: this.y0, w: S.W, h: this.h } }
  update(S, vis) {
    if (!vis) return false; this.live = true; const y = S.y + S.H - this.y0, last = S.y > this.y0 + this.h - S.H - 30; let d = this.a.go(y > S.H * .30 && !(last && this.over) ? 1 : 0, S.dt, S.calm); if (this.b.go(y > S.H * .52 ? 1 : 0, S.dt, S.calm)) d = true; if (last) { this.stay = (this.stay || 0) + S.dt; this.over = this.stay > 1.1 } else { this.stay = 0; this.over = false }
    // the torch follows the hand with a little weight and is only lit in the dark
    const T = this.q.u.uTo.value, on = S.over && !S.touch && this.over && !S.P, k = 1 - Math.exp(-S.dt * 11), tx = S.mx, ty = S.my + S.y - this.y0; if (T.z < 2) { T.x = tx; T.y = ty } T.x += (tx - T.x) * k; T.y += (ty - T.y) * k; const z = on ? Math.min(S.W, 1700) * .135 : 0; T.z += (z - T.z) * (1 - Math.exp(-S.dt * (on ? 9 : 16))); if (T.z < 1) T.z = 0; else d = true;
    this.tick += S.dt; const beat = Math.floor(this.tick * 24); if (beat !== this.beat) { this.beat = beat; this.q.u.uGo.value.x = beat % 997; d = true } this.q.u.uL.value.set(this.a.v, this.b.v * (this.a.to ? .55 : 1), .75 + .25 * Math.sin(this.tick * 1.9)); return d;
  }
  comp(st, c) { const u = this.q.u; u.uD.value = st.S.D; u.uGo.value.y = Math.max(1, st.S.D * .72); u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.q.draw(st.r, 0) }
}
