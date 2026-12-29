// time in the hand: metal falls and lies down as a sentence, then the lens goes in. she is in the glass before she is on the page, and she moves
import { THREE, clamp } from './stage.js'; import { lerp, sm } from './gl.js'; import { Projector, CINE, PLACE, KEEP } from './cine.js'; import { Lamp } from './gate.js';
const FRAG = CINE + /* glsl */`uniform sampler2D tS, tS2, tH; uniform vec4 uHf; uniform vec2 uAt; uniform float uSh, uUn, uZm, uHg, uCa[20], uCb[20];
vec2 pol(float c[20], vec2 q){ q = clamp(q, -.12, 1.12)*2.-1.; float X = q.x, Y = q.y; vec4 a = vec4(1., Y, Y*Y, Y*Y*Y), b = vec4(X, X*Y, X*Y*Y, X*X); vec2 d = vec2(X*X*Y, X*X*X); return vec2(dot(vec4(c[0],c[1],c[2],c[3]), a)+dot(vec4(c[4],c[5],c[6],c[7]), b)+dot(vec2(c[8],c[9]), d), dot(vec4(c[10],c[11],c[12],c[13]), a)+dot(vec4(c[14],c[15],c[16],c[17]), b)+dot(vec2(c[18],c[19]), d)); }
vec3 her(vec2 m){ vec3 c = m.x>0.&&m.x<1.&&m.y>0.&&m.y<1. ? texture2D(tH, vec2(m.x, min(m.y*(2./3.), .6661))).rgb : vec3(0.); c *= smoothstep(0., .02, min(min(m.x, 1.-m.x), m.y))*smoothstep(0., .16, 1.-m.y); return max(c-vec3(.012,.014,.016), 0.)*1.014; }
/* the glass shows her by its own curve, then the curve lets go and she stands there in full */
void main(){ ${PLACE} q = uAt+(q-uAt)/uZm; film(q, ign(f)); float ins = step(0., q.x)*step(q.x, 1.)*step(0., q.y)*step(q.y, 1.); gX *= ins; gY *= ins;
  if(uSh>.5){ float un = uUn*uUn*(3.-2.*uUn), al = mix(texture2D(tS, clamp(gA,.001,.999)).r, texture2D(tS2, clamp(gB,.001,.999)).r, uF); vec2 g = mix(pol(uCa, gA), pol(uCb, gB), uF), d = (p-uHf.xy)/uHf.zw, m = mix(g, d, un), o = max(-q, q-1.); float vis = step(max(o.x, o.y), un*un*1.1); vec3 hr = up(her(m))*mix(al*uHg, 1., un)*vis; gX = gX*(1.-un)+hr; gY = gY*(1.-un)+hr; }
  gX = dn(gX); gY = dn(gY); if(uUn>0.){ vec3 bl = vec3(.0196,.0196,.0235)*uUn*uUn; gX += bl*(1.-gX); gY += bl*(1.-gY); } ${KEEP} }`;
export class Drop {
  constructor(st, take, her) { this.st = st; this.her = her; this.el = document.querySelector('#hand'); this.pj = new Projector(st, take, FRAG, { tS: { value: null }, tS2: { value: null }, tH: { value: null }, uHf: { value: new THREE.Vector4(0, 0, 1, 1) }, uAt: { value: new THREE.Vector2(.5, .5) }, uCa: { value: Array(20).fill(0) }, uCb: { value: Array(20).fill(0) }, uSh: { value: 0 }, uUn: { value: 0 }, uZm: { value: 1 }, uHg: { value: 0 } }); this.lamp = new Lamp(0); this.f = 0; this.subs = [...this.el.querySelectorAll('.sub')].map(e => ({ e, r: e.dataset.f.split(',').map(Number) })) }
  layout(S) {
    const { W, H } = S, V = this.V = S.P; this.T = { r: V ? 900 : 1150, h: V ? 955 : 1215, i: V ? 1845 : 2305, e: V ? 2245 : 2785 }; this.len = this.T.e; this.el.style.height = H + this.len + 'px'; this.el.style.marginTop = -H + 'px'; this.y0 = this.el.getBoundingClientRect().top + scrollY; this.s = -1;
  }
  rect(S) { return S.y < this.y0 - .5 || S.y > this.y0 + this.len + .5 ? null : { x: 0, y: S.y, w: S.W, h: S.H } }
  /* page to pictures: the rain, a rest on the sentence, the way in */
  time(s) { const T = this.T; if (s < T.r) { const u = clamp(s / T.r); return 96 * (u * (1.12 - .12 * u) * .86 + .14 * (1 - Math.pow(1 - u, 2.2))) } if (s < T.h) return 96; const u = clamp((s - T.h) / (T.i - T.h)); return 96 + 58 * u }
  update(S, vis) {
    if (!vis) { for (const q of this.subs) if (q.on) { q.on = false; q.e.classList.remove('on') } return false } const s = clamp(S.y - this.y0, 0, this.len), T = this.T, { W, H } = S, u = this.pj.u; let d = s !== this.s; this.s = s; this.live = true; const f = this.f = this.time(s), V = this.V;
    // on a narrow screen the picture is a window that follows what matters: first the words, then the glass
    if (V) { const a = Math.min(H * .72, W * 1.45), k = sm(98, 120, f), h = lerp(W / .478 * 9 / 16, a, sm(97, 112, f)); this.pj.fit(W, h, lerp(.268, lerp(.70, .47, sm(118, 150, f)), k), .5, 1); this.fy = (H - h) * lerp(.36, .42, k); u.uFit.value.y += this.fy } else this.pj.fit(W, H, .5, .5);
    if (this.lamp.go(s > 2 ? 1 : 0, S.dt, S.calm)) d = true; u.uEx.value = this.lamp.v; if (this.pj.lean(S, 26 * (1 - sm(118, 150, f)), 15 * (1 - sm(118, 150, f)), .55)) d = true; if (this.pj.go(f, S.dt, S.calm)) d = true; this.dark = true;
    // her place in the glass, from the two pictures next to this moment
    // a quick hand is ahead of the film: then she stays in the picture that is on the screen, with the nearest outline of the glass there is
    const g = this.pj.T, h = g.h, i0 = h.s0 || 0, G = this.pj.got, i = (G ? G.i : Math.floor(this.pj.pos)) - i0, n = (h.sn || 0) - 1, ia = clamp(i, 0, n), ib = clamp(i + (G?.m ? 1 : 0), 0, n), M = g.s?.has, near = k => { let s = M?.get(k), d = 9; if (!s && M) for (const [j, v] of M) { const e = Math.abs(j - k); if (e < d) { d = e; s = v } } return s }, a = near(ia), b = near(ib); const on = a && b && i >= -1; u.uSh.value = on ? 1 : 0; if (on) { u.tS.value = i < 0 ? this.st.gl.black : a.t; u.tS2.value = b.t; u.uCa.value = h.hc[ia]; u.uCb.value = h.hc[ib]; u.uHg.value = lerp(.10, .42, sm(114, 150, f)) }
    const F = this.her.q.u.uF.value; u.uHf.value.set(F.x, F.y, F.z, F.w); u.tH.value = this.her.reel.tex; const un = clamp((s - T.i) / (T.e - T.i)); if (un !== u.uUn.value) d = true; u.uUn.value = un; u.uAt.value.set(V ? .47 : .47, .5); u.uZm.value = 1 + 1.5 * un * un; if (this.her.turn(S, f)) d = true; for (const q of this.subs) { const on = f > q.r[0] && f < q.r[1] || q.r[1] > 153 && f >= 153.6 && un < .16; if (q.on !== on) { q.on = on; q.e.classList.toggle('on', on) } } return d;
  }
  real(st, c) { const u = this.pj.u, F = u.uHf.value, a = u.uSh.value; this.pj.work(st, c, { sig: [u.uUn.value.toFixed(4), a, a && u.tS.value.id, a && u.tS2.value.id, u.uHg.value.toFixed(3), this.her.reel.cur, F.x | 0, F.y | 0, F.z | 0].join() }) }
  comp(st, c) { this.pj.draw(st, c) }
}
