// the belt has stopped. one tray is left and the lamps go out over it, each lamp is its own exposure
import { THREE, clamp, comp } from './stage.js'; import { DITHER } from './cine.js'; import { Lamp } from './gate.js'; import { Wall } from './type.js';
const FRAG = /* glsl */`precision highp float; uniform sampler2D t0, t1, t2; uniform vec4 uO, uFit, uTop; uniform float uD, uSplit; uniform vec3 uL, uTo;${DITHER}
vec3 l(sampler2D t, vec2 q, float pk){ vec3 c = textureLod(t, q, 0.).rgb;   /* two crops meet on a narrow screen: no smaller copy is picked at the joint. pk: how bright full white is in this picture */ return pow(c, vec3(2.2))*pk; }
vec3 print(vec3 y){ y = max(vec3(dot(y, vec3(.93,.055,.015)), dot(y, vec3(.03,.935,.035)), dot(y, vec3(.01,.07,.92))), 0.); float L = dot(y, vec3(.25,.65,.10)); y = max(vec3(L)+(y-L)*1.06, 1e-6); vec3 z = 1./(1.+exp(-4.*log2(y/.18)*.1984)); z = clamp((z-.004)/.981, 0., 1.); float k = dot(z, vec3(.3,.6,.1)); return clamp(z+clamp(1.-k*2.2,0.,1.)*k*vec3(-.10,.012,.055)+clamp(k*1.6-.6,0.,1.)*vec3(.010,.004,-.016), 0., 1.); }
vec3 shot(vec2 p, vec4 F, float torch, float ed){ vec2 q = (p-F.xy)/F.zw; if(q.x > ed) q.x = ed-(q.x-ed)*.2; if(q.y > 1.) q.y = .93+abs(mod(q.y-1., .14)-.07); if(q.y < 0.) q.y = .07-abs(mod(-q.y, .14)-.07); if(q.x > 1.) q.x = 2.-q.x; q.x = abs(q.x);   /* past its edge the belt simply goes on */
  return l(t0,q,1.)*(uL.x+torch*vec3(1.,.985,.94))+l(t1,q,1.9)*uL.y+l(t2,q,1.9)*uL.z; }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); /* when the lamps are out the hand holds a torch: a hot middle, a ring, a soft edge */
  float d = length((p-uTo.xy)*vec2(1.,1.06))/uTo.z, torch = uTo.z > 1. ? 1.5*exp(-d*d*2.6)+.30*exp(-pow((d-.92)*5.2, 2.))+.10*exp(-d*1.15) : 0.; torch *= 1.-uL.x; vec3 y;
  if(uSplit < 0. || p.y > uSplit+9.) y = shot(p, uFit, torch, 9.); else if(p.y < uSplit-7.) y = shot(p, uTop, torch, .4835); else y = vec3(0.);
  /* a narrow screen shows two parts of the picture one over the other: the light falls evenly across the joint */
  if(uSplit > 0.){ float a = 1.-.16*smoothstep(uSplit-110., uSplit, p.y), b = 1.+.6*(1.-smoothstep(uSplit, uSplit+44., p.y)); if(p.y > uSplit+9.) y *= b; else if(p.y < uSplit-7.) y *= a; else y = mix(shot(p, uTop, torch, .4835)*a, shot(p, uFit, torch, 9.)*b, smoothstep(uSplit-7., uSplit+9., p.y)); }
  vec3 c = print(y);
  c = dith(c, f); gl_FragColor = vec4(clamp(c, 0., 1.), 1.); }`;
/* where things lie in the picture, as shares of it: the tray, the card in the tray */
const TR = { x: .7176, y: .486, w: .430 }, CD = { x: .5545, y: .2845, w: .3264, h: .4010 };
export class End {
  constructor(st, A) { this.st = st; this.el = document.querySelector('#end'); this.h3 = this.el.querySelector('.wl'); this.wall = new Wall(this.h3, this.h3.dataset.lines.split('|')); this.a = new Lamp(0); this.b = new Lamp(0); this.tick = 0; this.q = comp(FRAG, { t0: { value: A.end0 }, t1: { value: A.end1 }, t2: { value: A.end2 }, uO: { value: new THREE.Vector4() }, uFit: { value: new THREE.Vector4() }, uTop: { value: new THREE.Vector4() }, uD: { value: 1 }, uSplit: { value: -1 }, uL: { value: new THREE.Vector3() }, uTo: { value: new THREE.Vector3(0, 0, 0) } }) }
  layout(S) {
    const r = this.el.getBoundingClientRect(), { W } = S, u = this.q.u; this.y0 = r.top + scrollY; this.h = r.height; const H = this.h, V = S.P; let w, h, x, y; if (V) { w = W * .97 / TR.w; h = w * 9 / 16; x = W / 2 - w * TR.x; /* the words fill the width between the margins and end a finger above the tray */ const w2 = (W - 40) / .4615, h2 = w2 * 9 / 16, b = 64 + Math.max(0, H - W * 1.527 - 316) * .4 + h2 * .5795; y = b + W * .047 - h * .180; u.uTop.value.set(20 - w2 * .0165, b - h2 * .7815, w2, h2); u.uSplit.value = b + 9 } else { const k = Math.max(W / 16, H / 9); w = k * 16; h = k * 9; x = (W - w) * .5; y = (H - h) * .5; u.uSplit.value = -1 }
    u.uFit.value.set(x, y, w, h); const e = this.el.style, P = (k, v) => e.setProperty(k, v.toFixed(1) + 'px'); P('--ex', x + CD.x * w); P('--ey', y + CD.y * h); P('--ew', CD.w * w); P('--eh', CD.h * h); const m = CD.w * w / 252; e.setProperty('--em', m.toFixed(3) + 'px'); this.wall.layout((252 - 28) * m, { fill: (V ? 118 : 84) * m, gap: 3.4 * m }); this.s = null;
  }
  rect(S) { return { x: 0, y: this.y0, w: S.W, h: this.h } }
  update(S, vis) {
    if (!vis) return false; this.live = true; const y = S.y + S.H - this.y0, last = S.y > this.y0 + this.h - S.H - 30; let d = this.a.go(y > S.H * .30 && !(last && this.over) ? 1 : 0, S.dt, S.calm); if (this.b.go(y > S.H * .52 ? 1 : 0, S.dt, S.calm)) d = true; if (last) { this.stay = (this.stay || 0) + S.dt; this.over = this.stay > 1.1 } else { this.stay = 0; this.over = false }
    // the torch follows the hand with a little weight and is only lit in the dark
    const T = this.q.u.uTo.value, own = S.P || S.touch || !S.over, hand = S.over && (!S.touch || S.t - (S.tt || -9) < 1.4), on = this.over && (hand || own) && !S.calm, k = 1 - Math.exp(-S.dt * (hand ? 11 : 2.2)), w = this.tick * .62, tx = hand ? S.mx : S.W * (.5 + .33 * Math.sin(w)), ty = hand ? S.my + S.y - this.y0 : this.h * (S.P ? .30 + .17 * Math.sin(w * .71 + .6) : .5 + .16 * Math.sin(w * 1.37)); if (T.z < 2) { T.x = tx; T.y = ty } T.x += (tx - T.x) * k; T.y += (ty - T.y) * k; const z = on ? S.P ? S.W * .40 : Math.min(S.W, 1700) * .135 : 0; T.z += (z - T.z) * (1 - Math.exp(-S.dt * (on ? 9 : 16))); if (T.z < 1) T.z = 0; else d = true;
    this.tick += S.dt; const beat = Math.floor(this.tick * 30); if (beat !== this.beat) { this.beat = beat; d = true } this.q.u.uL.value.set(Math.max(this.a.v, this.a.to || !S.P || !this.over ? 0 : .16), this.b.v * (this.a.to ? .55 : 1), .75 + .25 * Math.sin(this.tick * 1.9)); return d;
  }
  comp(st, c) { const u = this.q.u; u.uD.value = st.S.D; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.q.draw(st.r, 0) }
}
