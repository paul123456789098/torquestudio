// two films without a player. every picture is a key frame, so any moment opens at once and time can run at the pace of a hand
import { THREE, fsq, clamp, comp, setLines } from './stage.js'; import { sm } from './gl.js';
export class Reel {
  constructor(buf, w, h) {
    this.d = new Uint8Array(buf); this.w = w; this.h = h; this.at = []; const d = this.d, n = d.length - 5; for (let i = 0; i < n; i++) if (d[i] === 0 && d[i + 1] === 0 && d[i + 2] === 0 && d[i + 3] === 1 && d[i + 4] === 9) { this.at.push(i); i += 5 } this.n = this.at.length; this.at.push(d.length);
    this.tex = new THREE.Texture(); this.tex.flipY = false; this.tex.generateMipmaps = false; this.tex.minFilter = this.tex.magFilter = THREE.LinearFilter; this.tex.colorSpace = THREE.NoColorSpace; this.cur = -1; this.want = 0; this.wait = 0; this.on = false; this.fresh = false;
    if (window.VideoDecoder) { this.dec = new VideoDecoder({ output: f => { this.wait--; this.show(f) }, error: e => { console.warn('film', e.message); this.dead = true } }); this.cfg = { codec: 'avc1.640032', codedWidth: w, codedHeight: h, optimizeForLatency: true }; this.dec.configure(this.cfg) } else this.dead = true;
  }
  show(f) { this.last?.close?.(); this.last = f; this.tex.image = f; this.tex.needsUpdate = true; this.cur = Math.round(f.timestamp / 1000); this.fresh = true; if (this.cur !== this.want) this.go(this.want) }
  go(i) { this.want = clamp(Math.round(i), 0, this.n - 1); if (this.dead || this.wait > 0 || this.want === this.cur) return; this.wait++; try { this.dec.decode(new EncodedVideoChunk({ type: 'key', timestamp: this.want * 1000, duration: 41666, data: this.d.subarray(this.at[this.want], this.at[this.want + 1]) })); this.dec.flush().catch(() => { }) } catch (e) { this.dead = true; console.warn(e) } }
}
const F = /* glsl */`precision highp float; uniform sampler2D tV, tT, tT2; uniform vec4 uO, uBox, uBox2, uF; uniform float uD, uHas, uEnd; 
float al(sampler2D t, vec4 b, vec2 p){ vec2 q = (p-b.xy)/b.zw; return q.x>0.&&q.x<1.&&q.y>0.&&q.y<1. ? texture2D(t, q).a : 0.; }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); vec3 bg = vec3(.0196,.0196,.0235); float t = al(tT, uBox, p); vec2 q = (p-uF.xy)/uF.zw; vec3 c = vec3(0.); float a = 0.;
  if(uHas>.5 && q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){ c = texture2D(tV, vec2(q.x, min(q.y*(2./3.), .6661))).rgb; a = texture2D(tV, vec2(q.x*.5, max(2./3.+q.y/3., .6672))).g; a = clamp((a-.04)/.92, 0., 1.); vec2 e = min(q, 1.-q); float lo = min(1.-q.y, (uEnd-p.y)/uF.w); c *= smoothstep(0., .02, min(e.x, q.y))*smoothstep(0., .16, lo); a *= smoothstep(0., .05, lo); c = max(c-vec3(.012,.014,.016), 0.)*1.014; c *= mix(smoothstep(.004, .06, dot(c, vec3(.34))), 1., a); }
  vec3 ink = vec3(.957,.965,.969); vec3 o = mix(bg, ink, t*(1.-a)); o += c*(1.-t*(1.-a)); gl_FragColor = vec4(o, 1.); }`;
export class Film {
  /* face: she turns away from the pointer. twin: she leaves, twice */
  constructor(st, id, buf) { this.st = st; this.id = id; this.el = document.querySelector('#' + id); this.h2 = this.el.querySelector('.gh'); this.reel = new Reel(buf, 1920, 1620); this.t = 0; this.v = 0; this.q = comp(F, { tV: { value: this.reel.tex }, tT: { value: null }, uO: { value: new THREE.Vector4() }, uBox: { value: new THREE.Vector4() }, uF: { value: new THREE.Vector4() }, uD: { value: 1 }, uHas: { value: 0 }, uEnd: { value: 1e5 } }) }
  layout(S) {
    const { W, H, D } = S, pin = this.id === 'twin'; this.len = pin ? Math.round(H * 1.05) : 0; if (pin) this.el.style.height = H + this.len + 'px'; const r = this.el.getBoundingClientRect(); this.y0 = r.top + scrollY; this.h = pin ? H : r.height; const k = Math.max(W / 1920, H / 1080) * (pin ? 1 : 1.04), u = this.q.u; this.k = k; const P = W < 820, ox = pin ? W / 2 - 960 * k : P ? W * .5 - 860 * k : W * .02 - 400 * k; u.uF.value.set(ox, P ? H - 1080 * k + (pin ? 30 : H * .20) : pin ? 42 : 8, 1920 * k, 1080 * k); u.uEnd.value = pin ? H : this.h; u.uD.value = D; this.face = { x: ox + 470 * k * 2, y: u.uF.value.y + 330 * k };
    const top = pin ? this.h2.closest('.pin').getBoundingClientRect().top + scrollY : this.y0; const t = setLines(this.st.gl, this.h2, { x: 0, y: top }, D, u.tT.value); u.tT.value = t.t; u.uBox.value.set(...t.box);
  }
  rect(S) { return { x: 0, y: this.len ? clamp(S.y, this.y0, this.y0 + this.len) : this.y0, w: S.W, h: this.h } }
  update(S, vis) {
    const near = S.y + S.H * 1.8 > this.y0 && S.y < this.y0 + this.h + this.len + S.H * .8; if (!near) return false; const R = this.reel; let T;
    if (this.id === 'face') { const dx = S.mx - this.face.x, dy = S.my + S.y - this.y0 - this.face.y, d = Math.hypot(dx, dy * 1.15); T = S.over && !S.touch ? 1 - sm(S.W * .10, S.W * .50, d) : sm(.35, .8, clamp((S.y + S.H - this.y0) / (this.h + S.H))); T *= R.n - 1 } else T = clamp((S.y - this.y0 + S.H * .16) / (this.len - S.H * .02)) * (R.n - 1);
    // time has weight: it sets off softly and never jumps
    const mx = this.id === 'face' ? 62 : 74, w = clamp((T - this.t) * 5.5, -mx, mx); this.v += (w - this.v) * (1 - Math.exp(-S.dt * 9)); this.t = clamp(this.t + this.v * S.dt, 0, R.n - 1); R.go(this.t); if (R.fresh) { R.fresh = false; this.q.u.uHas.value = 1; return true } return false;
  }
  comp(st, c, w) { this.q.u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.q.draw(st.r, w) }
}
