// the projector: puts a moment of a take on the page. in between pictures it follows the motion, speed leaves a trail, the emulsion is alive
import { THREE, fsq, clamp, comp } from './stage.js'; import { sm } from './gl.js';
/* the emulsion: silver on two scales, a new piece of film twenty-four times a second. strongest in the middle greys, a breath of it in the black */
export const GRAIN = /* glsl */`
vec3 stock(vec3 c, vec2 f){ vec2 o = floor(512.*vec2(fract(uGo.x*.7548777), fract(uGo.x*.5698403))), s = mod(uGo.x, 2.) < 1. ? vec2(1.) : vec2(-1., 1.); vec3 n = texture2D(tG, (f*s+o)/512.).rgb*2.-1., m = texture2D(tG, (f.yx+o.yx+157.)/512.).rgb*2.-1.; n = (n+m)*.72; n = mix(vec3(dot(n, vec3(.33,.5,.17))*1.62), n, .22); float l = clamp(dot(c, vec3(.3,.6,.1)), 0., 1.); return c+n*uGr*(.20+2.3*sqrt(l)*pow(1.-l, .85)); }`;
export const CINE = /* glsl */`precision highp float; uniform sampler2D tA, tB, tM, tG; uniform vec4 uO, uFit; uniform float uD, uF, uFm, uHas, uBl, uEx, uGr, uPw, uNear; uniform vec2 uGo, uRes, uTile, uPar;
vec2 mv(vec2 q, float row){ vec2 e = .5/uTile, c = clamp(q, e, 1.-e); vec2 v = vec2(texture2D(tM, (c+vec2(0.,row))*vec2(.5,.333333)).r, texture2D(tM, (c+vec2(1.,row))*vec2(.5,.333333)).r)*2.-1.; return sign(v)*pow(abs(v), vec2(uPw))*uFm/uRes; }
float dz(vec2 q, float col){ vec2 e = .5/uTile, c = clamp(q, e, 1.-e); return texture2D(tM, (c+vec2(col,2.))*vec2(.5,.333333)).r; }
vec3 up(vec3 c){ c *= c; return c/(1.06-.94*c); } vec3 dn(vec3 y){ return sqrt(1.06*y/(1.+.94*y)); }
/* a sharp enlargement: nine taps folded into five */
vec3 cr(sampler2D t, vec2 uv){ vec2 s = uv*uRes, c = floor(s-.5)+.5, f = s-c; vec2 w0 = f*(-.5+f*(1.-.5*f)), w1 = 1.+f*f*(-2.5+1.5*f), w2 = f*(.5+f*(2.-1.5*f)), w3 = f*f*(-.5+.5*f); vec2 w12 = w1+w2, a = (c-1.)/uRes, b = (c+w2/w12)/uRes, d = (c+2.)/uRes;
  vec3 r = texture2D(t, vec2(b.x,a.y)).rgb*w12.x*w0.y+texture2D(t, vec2(a.x,b.y)).rgb*w0.x*w12.y+texture2D(t, b).rgb*w12.x*w12.y+texture2D(t, vec2(d.x,b.y)).rgb*w3.x*w12.y+texture2D(t, vec2(b.x,d.y)).rgb*w12.x*w3.y; float k = w12.x*w0.y+w0.x*w12.y+w12.x*w12.y+w3.x*w12.y+w12.x*w3.y; return clamp(r/k, 0., 1.); }
vec2 gA, gB; float gW;
/* an even spread of moments inside one exposure, another one for each picture: a trail stays a trail and never falls apart into copies */
float ign(vec2 f){ return fract(52.9829189*fract(dot(f+5.588238*mod(uGo.x, 64.), vec2(.06711056, .00583715)))); }
/* where the place q of this moment was in the picture before and is in the one after. s: whose motion is tried first */
vec2 back(vec2 q, vec2 s){ vec2 a = q-uF*mv(s,0.)-uPar*(dz(s,0.)-uNear); for(int i=0;i<3;i++) a = q-uF*mv(a,0.)-uPar*(dz(a,0.)-uNear); return a; }
vec2 fore(vec2 q, vec2 s){ float g = 1.-uF; vec2 b = q-g*mv(s,1.)-uPar*(dz(s,1.)-uNear); for(int i=0;i<3;i++) b = q-g*mv(b,1.)-uPar*(dz(b,1.)-uNear); return b; }
float missA(vec2 a, vec2 q){ return length((a+uF*mv(a,0.)+uPar*(dz(a,0.)-uNear)-q)*uRes); }
float missB(vec2 b, vec2 q){ return length((b+(1.-uF)*mv(b,1.)+uPar*(dz(b,1.)-uNear)-q)*uRes); }
vec3 film(vec2 q, float dith){
  gA = gB = q; gW = 0.; if(uHas<.5) return up(cr(tA, q)); float g = 1.-uF; vec2 a = back(q, q), b = fore(q, q); float ra = missA(a, q), rb = missB(b, q);
  /* at the edge of something near two motions meet: the ones around are tried as well, and the nearest thing that really arrives here wins */
  if(max(ra, rb) > .7 || length((a+mv(a,0.)-b)*uRes) > 2.2){ float za = ra < 1.6 ? dz(a,0.) : -1., zb = rb < 1.6 ? dz(b,1.) : -1.;
    for(float k=0.;k<8.;k++){ float t = k*.7853982; vec2 s = q+vec2(cos(t), sin(t))*(mod(k, 2.) < .5 ? 13. : 34.)/uRes, x = back(q, s), y = fore(q, s); float rx = missA(x, q), ry = missB(y, q), zx = dz(x,0.), zy = dz(y,1.); if(rx < 1.6 && zx > za+.004){ za = zx; a = x; ra = rx; } if(ry < 1.6 && zy > zb+.004){ zb = zy; b = y; rb = ry; } } }
  /* the eye moves a little with the hand: what is near slides more than what is far */
  vec2 fa = mv(a,0.), fb = mv(b,1.); float za = dz(a,0.), zb = dz(b,1.), d = length((a+fa-b)*uRes), df = smoothstep(2.5, 7., d), n = clamp((za-zb)*22., -6., 6.);
  float wa = g*exp(-ra*ra*.35)*mix(1., 1./(1.+exp(-n)), df)+1e-4*g, wb = uF*exp(-rb*rb*.35)*mix(1., 1./(1.+exp(n)), df)+1e-4*uF; vec2 oa = max(-a, a-1.), ob = max(-b, b-1.); wa *= 1.-smoothstep(-.001, .004, max(oa.x, oa.y))+1e-6; wb *= 1.-smoothstep(-.001, .004, max(ob.x, ob.y))+1e-6; float s = wa+wb; wa /= s; wb /= s; gA = a; gB = b; gW = wb;
  /* where the motion cannot be followed at all the two pictures simply give way to each other: soft, but nothing breaks */
  float sure = smoothstep(.02, .35, max(exp(-ra*ra*.35), exp(-rb*rb*.35))); vec3 fade = sure < 1. ? (1.-sure)*(g*up(texture2D(tA, q).rgb)+uF*up(texture2D(tB, q).rgb)) : vec3(0.);
  if(uBl<.02) return fade+sure*(wa*up(cr(tA, a))+wb*up(cr(tB, b))); vec3 c = vec3(0.); vec2 m = wa*fa-wb*fb; for(int j=0;j<9;j++){ float t = ((float(j)+dith)/9.-.5)*uBl; c += wa*up(texture2D(tA, a+m*t).rgb)+wb*up(texture2D(tB, b+m*t).rgb); } return fade+sure*c/9.; }
${GRAIN}
vec3 grain(vec3 c, vec2 f){ return stock(c, f); }`;
const FRAG = CINE + /* glsl */`
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uFit.xy)/uFit.zw; float h = ign(f); vec3 c = dn(film(q, h)*uEx); if(q.x<0.||q.x>1.||q.y<0.||q.y>1.) c = vec3(0.); gl_FragColor = vec4(clamp(grain(c, f), 0., 1.), 1.); }`;
let GR = null;
/* the grain of the stock: drawn once. noise with its slow part taken out, so that nothing blotchy is left and the tile cannot be seen */
export function stock() {
  if (GR) return GR; const N = 512, C = 3, L = N * N, b = new Uint8Array(L * 4); let a = 0x9e3779b9; const rnd = () => { a = a + 0x6d2b79f5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 }; const M = N - 1;
  const blur = (s, w, o) => { const t = new Float32Array(L), r = (w.length - 1) / 2; for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { let v = 0; for (let i = -r; i <= r; i++) v += s[y * N + (x + i & M)] * w[i + r]; t[y * N + x] = v } for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { let v = 0; for (let i = -r; i <= r; i++) v += t[(y + i & M) * N + x] * w[i + r]; o[y * N + x] = v } return o };
  for (let c = 0; c < C; c++) { const n = new Float32Array(L); for (let i = 0; i < L; i += 2) { const u = Math.sqrt(-2 * Math.log(rnd() + 1e-9)), v = 6.283185 * rnd(); n[i] = u * Math.cos(v); n[i + 1] = u * Math.sin(v) } const G = (r, s) => { const w = Array.from({ length: 2 * r + 1 }, (_, i) => Math.exp(-((i - r) ** 2) / (2 * s * s))), t = w.reduce((a, b) => a + b); return blur(n, w.map(v => v / t), new Float32Array(L)) }, f = G(2, .72), h = G(4, 1.35), g = G(8, 3); let q = 0; for (let i = 0; i < L; i++) { f[i] += h[i] * .8 - g[i] * 1.5; q += f[i] * f[i] } q = .25 / Math.sqrt(q / L); for (let i = 0; i < L; i++) b[i * 4 + c] = clamp(f[i] * q * .5 + .5, 0, 1) * 255 } for (let i = 0; i < L; i++) b[i * 4 + 3] = 255;
  const t = new THREE.DataTexture(b, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return GR = t;
}
export const uniforms = T => ({ tA: { value: null }, tB: { value: null }, tM: { value: null }, tG: { value: stock() }, uO: { value: new THREE.Vector4() }, uFit: { value: new THREE.Vector4(0, 0, 1, 1) }, uD: { value: 1 }, uF: { value: 0 }, uFm: { value: 1 }, uHas: { value: 0 }, uBl: { value: 0 }, uEx: { value: 1 }, uGr: { value: .078 }, uPw: { value: T.h.pw || 1.5 }, uNear: { value: .5 }, uGo: { value: new THREE.Vector2(0, 1.4) }, uRes: { value: new THREE.Vector2(T.h.w, T.h.h) }, uTile: { value: new THREE.Vector2(T.h.tw || 640, T.h.th || 360) }, uPar: { value: new THREE.Vector2() } });
export class Projector {
  constructor(st, take, frag, extra) { this.st = st; this.T = take; this.q = comp(frag || FRAG, { ...uniforms(take), ...extra }); this.u = this.q.u; this.x = 0; this.bl = 0; this.tick = 0; this.got = null; this.pos = 0 }
  /* picture fills w x h; cx, cy: the point of the picture that has to stay in sight; z: closer */
  fit(w, h, cx = .5, cy = .5, z = 1, ox = 0, oy = 0) { const k = Math.max(w / 1920, h / 1080) * z, W = 1920 * k, H = 1080 * k; this.u.uFit.value.set(clamp(w / 2 - W * cx, w - W, 0) + ox, clamp(h / 2 - H * cy, h - H, 0) + oy, W, H); return k }
  /* the pointer leans the camera: px, py are the most it can shift, in pixels of the picture; near: the depth that stays where it is */
  lean(S, px, py, near) { const on = S.over && !S.touch && !S.calm, tx = on ? (S.mx / S.W - .5) * -2 * px : 0, ty = on ? (S.my / S.H - .5) * -2 * py : 0, e = 1 - Math.exp(-S.dt * 4.2), L = this.ln ??= [0, 0], a = L[0], b = L[1]; L[0] += (tx - a) * e; L[1] += (ty - b) * e; const u = this.u; u.uPar.value.set(L[0] / 1920, L[1] / 1080); u.uNear.value = near; return Math.abs(L[0] - a) + Math.abs(L[1] - b) > .01 }
  /* x: the moment, in units of the shot. true when the picture has changed */
  /* a film stands still on a picture, never between two: when the hand stops, the last bit of the way is run out by itself */
  go(x, dt, calm, free) {
    const T = this.T, u = this.u, q0 = T.find(x), p0 = q0 < (T.h.snap || 0) ? Math.round(q0) : q0, v0 = p0 - (this.p0 ?? p0); this.p0 = p0; this.lull = Math.abs(v0) < .0035 ? (this.lull || 0) + dt : 0; const rest = this.lull > .07 && !free, to = rest ? Math.round(p0) - p0 : 0, o = this.off || 0; this.off = o + (to - o) * (1 - Math.exp(-dt * (rest ? 6.5 : 12))); if (Math.abs(this.off - to) < .0015) this.off = to;
    const p = clamp(p0 + this.off, 0, T.n - 1), v = p - this.pos; this.pos = p; const b = calm ? 0 : clamp(Math.abs(v) * .85, 0, 2.6); this.bl += (b - this.bl) * (b > this.bl ? .55 : .35); if (this.bl < .015) this.bl = 0; if (Math.abs(v) > 1e-5) this.dir = v;
    const g = T.seek(p, this.dir || 1); this.tick += dt; let d = false; const beat = Math.floor(this.tick * 24); if (beat !== this.beat) { this.beat = beat; u.uGo.value.x = beat % 997; d = true }
    if (g) { const k = `${g.i}|${g.f.toFixed(4)}|${g.m || g.two ? 1 : 0}`; if (k !== this.key || this.bl > 0) { this.key = k; d = true } u.tA.value = g.a; u.tB.value = g.b; u.tM.value = g.m || g.a; u.uHas.value = g.m || g.two ? 1 : 0; u.uF.value = g.f; u.uFm.value = g.fm; this.got = g } u.uBl.value = this.bl; T.fresh = false; return d;
  }
  draw(st, c, w) { if (!this.got) { const b = st.blk ??= st.sheet(); b.u.uA.value = 1; b.draw(st.r, 0); return false } const u = this.u; u.uD.value = st.S.D; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); u.uGo.value.y = Math.max(1, st.S.D * .72); this.T.settle(); this.q.draw(st.r, 0); return true }
}
export { sm };
