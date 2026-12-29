// the projector: puts a moment of a take on the page. in between pictures it follows the motion, and speed leaves a trail
import { THREE, fsq, clamp, comp } from './stage.js'; import { sm } from './gl.js';
/* less than one step of noise under the eight bits: dark places stay smooth and have no bands. it cannot be seen */
export const DITHER = /* glsl */`vec3 dith(vec3 c, vec2 f){ vec3 p = fract(vec3(f.xyx)*vec3(.1031,.1030,.0973)); p += dot(p, p.yxz+33.33); return c+(fract((p.xxy+p.yzz)*p.zyx)-fract((p.yzx+p.xxz)*p.yxz))*.55/255.; }`;
/* an even spread of moments inside one exposure, another one for each picture: a trail stays a trail and never falls apart into copies */
const IGN = /* glsl */`float ign(vec2 f){ return fract(52.9829189*fract(dot(f+5.588238*mod(uGo.x, 64.), vec2(.06711056, .00583715)))); }`;
/* light behind the picture and back */
const LIGHT = /* glsl */`vec3 up(vec3 c){ c *= c; return c/(1.06-.94*c); } vec3 dn(vec3 y){ return sqrt(1.06*y/(1.+.94*y)); }`;
/* the first half of the work: the moment itself, at about the size it was shot in. tP: how every place moves and how near it is, in the picture before (lower half) and after */
export const CINE = /* glsl */`precision highp float; layout(location = 1) out highp vec4 second; uniform sampler2D tA, tB, tP; uniform vec4 uO, uFit; uniform float uD, uF, uHas, uBl, uNear; uniform vec2 uGo, uRes, uTs, uTile, uPar;
vec4 mz(vec2 q, float row){ vec2 e = .5/uTile, c = clamp(q, e, 1.-e); return texture2D(tP, vec2(c.x, (c.y+row)*.5)); }
${LIGHT}
/* a sharp enlargement: nine taps folded into five */
vec3 cr(sampler2D t, vec2 uv){ vec2 s = uv*uTs, c = floor(s-.5)+.5, f = s-c; vec2 w0 = f*(-.5+f*(1.-.5*f)), w1 = 1.+f*f*(-2.5+1.5*f), w2 = f*(.5+f*(2.-1.5*f)), w3 = f*f*(-.5+.5*f); vec2 w12 = w1+w2, a = (c-1.)/uTs, b = (c+w2/w12)/uTs, d = (c+2.)/uTs;
  vec3 r = texture2D(t, vec2(b.x,a.y)).rgb*w12.x*w0.y+texture2D(t, vec2(a.x,b.y)).rgb*w0.x*w12.y+texture2D(t, b).rgb*w12.x*w12.y+texture2D(t, vec2(d.x,b.y)).rgb*w3.x*w12.y+texture2D(t, vec2(b.x,d.y)).rgb*w12.x*w3.y; float k = w12.x*w0.y+w0.x*w12.y+w12.x*w12.y+w3.x*w12.y+w12.x*w3.y; return clamp(r/k, 0., 1.); }
/* what the moment looks like seen from the picture before and from the one after, the share of the second, and whether two motions meet here */
vec3 gX, gY; vec2 gA, gB; float gW, gE;
${IGN}
/* where the place q of this moment was in the picture before and is in the one after. s: whose motion is tried first */
vec2 back(vec2 q, vec2 s){ for(int i=0;i<4;i++){ vec4 m = mz(s,0.); s = q-uF*m.xy-uPar*(m.w-uNear); } return s; }
vec2 fore(vec2 q, vec2 s){ float g = 1.-uF; for(int i=0;i<4;i++){ vec4 m = mz(s,1.); s = q-g*m.xy-uPar*(m.w-uNear); } return s; }
/* motion, nearness, and by how much it misses the place */
vec4 atA(vec2 a, vec2 q){ vec4 m = mz(a,0.); return vec4(m.xyz, length((a+uF*m.xy+uPar*(m.w-uNear)-q)*uRes)); }
vec4 atB(vec2 b, vec2 q){ vec4 m = mz(b,1.); return vec4(m.xyz, length((b+(1.-uF)*m.xy+uPar*(m.w-uNear)-q)*uRes)); }
void film(vec2 q, float dith){
  gA = gB = q; gW = gE = 0.; gY = vec3(0.); if(uHas<.5){ gX = up(cr(tA, q)); return; } float g = 1.-uF; vec2 a = back(q, q), b = fore(q, q); vec4 A = atA(a, q), B = atB(b, q);
  /* at the edge of something near two motions meet: the ones around are tried as well, and the nearest thing that really arrives here wins */
  if(max(A.w, B.w) > .7 || length((a+A.xy-b)*uRes) > 2.2){ gE = 1.; float za = A.w < 1.6 ? A.z : -1., zb = B.w < 1.6 ? B.z : -1.;
    for(float k=0.;k<8.;k++){ float t = k*.7853982; vec2 s = q+vec2(cos(t), sin(t))*(mod(k, 2.) < .5 ? 13. : 34.)/uRes, x = back(q, s), y = fore(q, s); vec4 X = atA(x, q), Y = atB(y, q); if(X.w < 1.6 && X.z > za+.004){ za = X.z; a = x; A = X; } if(Y.w < 1.6 && Y.z > zb+.004){ zb = Y.z; b = y; B = Y; } } }
  /* the eye moves a little with the hand: what is near slides more than what is far */
  vec2 fa = A.xy, fb = B.xy; float ra = A.w, rb = B.w, d = length((a+fa-b)*uRes), df = smoothstep(2.5, 7., d), /* close to a picture the picture itself is right, whatever the motion says */ md = smoothstep(.03, .26, min(uF, g)), n = clamp((A.z-B.z)*22., -6., 6.)*md;
 
  float wa = g*mix(1., exp(-ra*ra*.35), md)*mix(1., 1./(1.+exp(-n)), df)+1e-4*g, wb = uF*mix(1., exp(-rb*rb*.35), md)*mix(1., 1./(1.+exp(n)), df)+1e-4*uF; vec2 oa = max(-a, a-1.), ob = max(-b, b-1.); wa *= 1.-smoothstep(-.001, .004, max(oa.x, oa.y))+1e-6; wb *= 1.-smoothstep(-.001, .004, max(ob.x, ob.y))+1e-6; float s = wa+wb; wa /= s; wb /= s; gA = a; gB = b;
  /* where the motion cannot be followed at all the two pictures simply give way to each other: soft, but nothing breaks */
  float sure = smoothstep(.02, .35, max(exp(-ra*ra*.35), exp(-rb*rb*.35)));
  if(uBl<.02){ gX = up(cr(tA, a)); gY = up(cr(tB, b)); } /* as many looks along the trail as it takes for it to be one trail, a look for every two or three pixels */ else { gX = gY = vec3(0.); vec2 m = wa*fa-wb*fb; float n = clamp(ceil(length(m*uRes)*uBl*.42), 3., 22.); for(float j=0.;j<22.;j++){ if(j >= n) break; float t = ((j+dith)/n-.5)*uBl; gX += up(texture2D(tA, a+m*t).rgb); gY += up(texture2D(tB, b+m*t).rgb); } gX /= n; gY /= n; }
  gW = wb; if(sure < 1.){ gX = mix(up(texture2D(tA, q).rgb), gX, sure); gY = mix(up(texture2D(tB, q).rgb), gY, sure); gW = mix(uF, wb, sure); } }`;
/* the start of every first half: f a pixel, q its place in the picture. and its end: both looks are kept, with half a step of noise, so that the eight bits in between leave no bands */
export const PLACE = /* glsl */`vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uFit.xy)/uFit.zw;`, KEEP = /* glsl */`vec3 di = vec3((ign(f)-.5)/255.); gl_FragColor = vec4(gX+di, gW); second = vec4(gY+di, gE);`, NONE = /* glsl */`{ gl_FragColor = second = vec4(0.); return; }`;
const FRAG = CINE + /* glsl */`
void main(){ ${PLACE} if(q.x<0.||q.x>1.||q.y<0.||q.y>1.) ${NONE} film(q, ign(f)); gX = dn(gX); gY = dn(gY); ${KEEP} }`;
/* the two looks become one picture. where a strip lifts off what lies behind it, point by point the choice between them would be ragged: there it is made by the neighbourhood, and the edge turns soft, as it does on film */
const MEND = /* glsl */`precision highp float; uniform sampler2D tX, tY; uniform vec4 uLm; uniform vec2 uFs, uGo; uniform float uF, uSc;
${LIGHT}
${IGN}
vec4 X(vec2 s){ return texelFetch(tX, ivec2(clamp(s, uLm.xy, uLm.zw)), 0); } vec4 Y(vec2 s){ return texelFetch(tY, ivec2(clamp(s, uLm.xy, uLm.zw)), 0); }
void main(){ vec2 f = gl_FragCoord.xy; vec4 x = X(f), y = Y(f); float mid = smoothstep(.0, .11, min(uF, 1.-uF)), e = y.a; if(x.a+y.a <= 0. && mid <= 0.){ gl_FragColor = vec4(x.rgb, 1.); return; }
  if(mid > 0.){ float r = 4.5*uSc; e = (e*2.+Y(f+vec2(r,r)).a+Y(f+vec2(-r,r)).a+Y(f+vec2(r,-r)).a+Y(f-vec2(r,r)).a)/6.; }
  float w = x.a, k = mid*smoothstep(.02, .5, e); vec3 c = mix(x.rgb, y.rgb, w);
  /* all of it is measured by eye, not by light: a glint of the lamps behind the curtain must not outweigh all its neighbours, and there is no border between the two ways */
  if(k > 0.){ float h = ign(f+17.)*6.2831853, R = 9.*uSc*k, s = 0., dd = 0.; for(float i=0.;i<14.;i++){ float t = i*2.3999632+h, q = R*sqrt((i+.5)/14.); vec2 o = f+vec2(cos(t), sin(t))*q; vec4 u = X(o); s += u.a; vec3 v = abs(u.rgb-Y(o).rgb); dd += max(v.r, max(v.g, v.b)); } s /= 14.;
    /* where the two looks say the same nothing is softened. the more they disagree, the wider the place where one gives way to the other */
    float rr = mix(2.6, 11., smoothstep(.03, .13, dd/14.))*uSc; vec3 p = x.rgb, q = y.rgb; for(float i=0.;i<18.;i++){ float t = i*2.3999632+h; vec2 o = f+vec2(cos(t), sin(t))*rr*sqrt((i+.5)/18.); vec4 u = X(o); vec3 v = Y(o).rgb; p += u.rgb; q += v; } c = mix(c, mix(p, q, s)/19., k); }
  gl_FragColor = vec4(c+(ign(f+31.)-.5)/255., 1.); }`;
/* the second half: enlarged to the page and brought to a clean edge. uC: the part of the canvas, uK: how much smaller the first half was, uLm: how far it may be read */
export const SHOW = /* glsl */`precision highp float; uniform sampler2D tF; uniform vec4 uC, uLm, uO, uFit; uniform vec2 uGo, uFs; uniform float uK, uD, uEx;
${LIGHT}
${IGN}
vec3 seen(vec2 f){ vec2 s = (f-uC.xy)*uK; if(uK > .999) return texelFetch(tF, ivec2(s), 0).rgb; vec2 c = floor(s-.5)+.5, t = s-c, w0 = t*(-.5+t*(1.-.5*t)), w1 = 1.+t*t*(-2.5+1.5*t), w2 = t*(.5+t*(2.-1.5*t)), w3 = t*t*(-.5+.5*t), w = w1+w2, a = clamp(c-1., uLm.xy, uLm.zw)/uFs, b = clamp(c+w2/w, uLm.xy, uLm.zw)/uFs, d = clamp(c+2., uLm.xy, uLm.zw)/uFs;
  vec3 r = texture2D(tF, vec2(b.x,a.y)).rgb*w.x*w0.y+texture2D(tF, vec2(a.x,b.y)).rgb*w0.x*w.y+texture2D(tF, b).rgb*w.x*w.y+texture2D(tF, vec2(d.x,b.y)).rgb*w3.x*w.y+texture2D(tF, vec2(b.x,d.y)).rgb*w.x*w3.y; return clamp(r/(w.x*w0.y+w0.x*w.y+w.x*w.y+w3.x*w.y+w.x*w3.y), 0., 1.); }
${DITHER}
/* an edge is made as clear as its surroundings allow and not a bit further: no halo, no grit */
vec3 clear(vec2 f){ vec3 c = seen(f); vec2 s = (f-uC.xy)*uK; float d = max(1.15*uFit.z*uD*uK/1920., .75); vec3 a = texture2D(tF, clamp(s+vec2(d,0.), uLm.xy, uLm.zw)/uFs).rgb, b = texture2D(tF, clamp(s-vec2(d,0.), uLm.xy, uLm.zw)/uFs).rgb, e = texture2D(tF, clamp(s+vec2(0.,d), uLm.xy, uLm.zw)/uFs).rgb, g = texture2D(tF, clamp(s-vec2(0.,d), uLm.xy, uLm.zw)/uFs).rgb; vec3 m = (a+b+e+g)*.25, lo = min(min(a,b),min(e,g)), hi = max(max(a,b),max(e,g)); vec3 w = smoothstep(vec3(.012), vec3(.06), hi-lo); return clamp(c+(c-m)*.62*w, min(lo, c), max(hi, c)); }`;
const PLAIN = SHOW + /* glsl */`
void main(){ vec2 f = gl_FragCoord.xy; vec3 c = clear(f); if(uEx < .999) c = dn(up(c)*uEx); gl_FragColor = vec4(clamp(dith(c, f), 0., 1.), 1.); }`;
/* motion comes as grey tiles: read once for each pair of pictures and kept as what it means */
const PACK = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uTile, uRes; uniform float uFm, uPw;
void main(){ vec2 f = gl_FragCoord.xy; float row = step(uTile.y, f.y); vec2 c = vec2(f.x, f.y-row*uTile.y)/uTile; vec2 v = vec2(texture2D(tM, (c+vec2(0.,row))*vec2(.5,.333333333)).r, texture2D(tM, (c+vec2(1.,row))*vec2(.5,.333333333)).r)*2.-1.; gl_FragColor = vec4(sign(v)*pow(abs(v), vec2(uPw))*uFm/uRes, texture2D(tM, (c+vec2(row,2.))*vec2(.5,.333333333)).r, 0.);
  /* how much a place leans with the hand: nearness with soft borders, so that nothing tears where near meets far */
  float z = 0., n = 0.; for(float i=0.;i<30.;i++){ float a = i*2.3999632, q = sqrt((i+.5)/30.), k = 1.-q*q*.8; vec2 o = clamp(c+vec2(cos(a), sin(a))*q*8./uTile, .5/uTile, 1.-.5/uTile); z += texture2D(tM, (o+vec2(row,2.))*vec2(.5,.333333333)).r*k; n += k; } gl_FragColor.a = z/n; }`;
export const uniforms = T => ({ tA: { value: null }, tB: { value: null }, tP: { value: null }, uFit: { value: new THREE.Vector4(0, 0, 1, 1) }, uF: { value: 0 }, uHas: { value: 0 }, uBl: { value: 0 }, uEx: { value: 1 }, uNear: { value: .5 }, uGo: { value: new THREE.Vector2(0, 1.4) }, uRes: { value: new THREE.Vector2(T.h.w, T.h.h) }, uTs: { value: new THREE.Vector2(T.c?.dw || T.h.w, T.c?.dh || T.h.h) }, uTile: { value: new THREE.Vector2(T.h.tw || 640, T.h.th || 360) }, uPar: { value: new THREE.Vector2() } });
const own = () => ({ uO: { value: new THREE.Vector4() }, uD: { value: 1 } }), FK = [1.15, 1, .86, .72, .58];   // how finely the first half is worked out while things move: pixels of the stock
const mender = () => fsq(MEND, { tX: { value: null }, tY: { value: null }, uLm: { value: new THREE.Vector4() }, uFs: { value: new THREE.Vector2(1, 1) }, uGo: { value: new THREE.Vector2() }, uF: { value: 0 }, uSc: { value: 1 } }, { blending: THREE.NoBlending });
export class Projector {
  /* film: the first half, show: the second. extra: what else they need, both see it */
  constructor(st, take, film, extra, show) {
    this.st = st; this.T = take; const U = this.u = { ...uniforms(take), ...extra }; this.f = fsq(film || FRAG, { ...U, ...own() }, { blending: THREE.NoBlending }); this.q = comp(show || PLAIN, { ...U, ...own(), tF: { value: null }, uC: { value: new THREE.Vector4() }, uLm: { value: new THREE.Vector4() }, uFs: { value: new THREE.Vector2(1, 1) }, uK: { value: 1 } });
    if (take.h.m) { this.pk = fsq(PACK, { tM: { value: null }, uTile: U.uTile, uRes: U.uRes, uFm: { value: 1 }, uPw: { value: take.h.pw || 1.5 } }, { blending: THREE.NoBlending }); this.pt = new THREE.WebGLRenderTarget(U.uTile.value.x, U.uTile.value.y * 2, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false }); U.tP.value = this.pt.texture } this.x = 0; this.bl = 0; this.got = null; this.pos = 0; this.quiet = 0;
  }
  /* picture fills w x h; cx, cy: the point of the picture that has to stay in sight; z: closer */
  fit(w, h, cx = .5, cy = .5, z = 1, ox = 0, oy = 0) { const k = Math.max(w / 1920, h / 1080) * z, W = 1920 * k, H = 1080 * k; this.u.uFit.value.set(clamp(w / 2 - W * cx, w - W, 0) + ox, clamp(h / 2 - H * cy, h - H, 0) + oy, W, H); return k }
  /* the pointer leans the camera: px, py are the most it can shift, in pixels of the picture; near: the depth that stays where it is */
  lean(S, px, py, near) { const on = S.over && !S.touch && !S.calm, tx = on ? (S.mx / S.W - .5) * -2 * px : 0, ty = on ? (S.my / S.H - .5) * -2 * py : 0, e = 1 - Math.exp(-S.dt * 4.2), L = this.ln ??= [0, 0], a = L[0], b = L[1]; L[0] += (tx - a) * e; L[1] += (ty - b) * e; const u = this.u; u.uPar.value.set(L[0] / 1920, L[1] / 1080); u.uNear.value = near; return Math.abs(L[0] - a) + Math.abs(L[1] - b) > .01 }
  /* x: the moment, in units of the shot. true when the picture has changed */
  /* a film stands still on a picture, never between two: when the hand stops, the last bit of the way is run out by itself */
  go(x, dt, calm, free) {
    const T = this.T, u = this.u, q0 = T.find(x), p0 = q0 < (T.h.snap || 0) ? Math.round(q0) : q0, v0 = p0 - (this.p0 ?? p0); this.p0 = p0; this.lull = Math.abs(v0) < .0035 ? (this.lull || 0) + dt : 0; const rest = this.lull > .07 && !free, to = rest ? Math.round(p0) - p0 : 0, o = this.off || 0; this.off = o + (to - o) * (1 - Math.exp(-dt * (rest ? 6.5 : 12))); if (Math.abs(this.off - to) < .0015) this.off = to;
    const p = clamp(p0 + this.off, 0, T.n - 1), v = p - this.pos; this.pos = p; const b = calm ? 0 : clamp(Math.abs(v) * .85, 0, 2.6); this.bl += (b - this.bl) * (b > this.bl ? .55 : .35); if (this.bl < .015) this.bl = 0; if (Math.abs(v) > 1e-5) this.dir = v;
    const g = T.seek(p, this.dir || 1); let d = false;
    if (g) { const k = `${g.i}|${g.f.toFixed(4)}|${g.m || g.two ? 1 : 0}`; if (k !== this.key || this.bl > 0) { this.key = k; d = true } u.tA.value = g.a; u.tB.value = g.b; u.uHas.value = g.m || g.two ? 1 : 0; u.uF.value = g.f; this.got = g } u.uBl.value = this.bl; T.fresh = false; if (!d && this.k !== 1 && this.at) d = true;   /* at rest it is worked out once more in full size */ if (d) u.uGo.value.x = (u.uGo.value.x + 1) % 64; return d;
  }
  /* both halves drawn once, a few pixels in size: the driver finishes a shader at its first use */
  warm(st, c) {
    const r = st.r, ft = st.film(this), A = this.f.u, b = st.gl.black, k = [A.tA.value, A.tB.value]; if (!this.got) A.tA.value = A.tB.value = b; if (this.pk && !this.got) { this.pk.u.tM.value = b; r.setRenderTarget(this.pt); r.render(this.pk.scene, this.pk.cam); this.pi = -1 }
    ft.owner = null; ft.viewport.set(0, 0, 4, 4); ft.scissor.set(0, 0, 4, 4); ft.scissorTest = true; const two = st.pair(), M = st.mend ??= mender(); two.viewport.set(0, 0, 4, 4); two.scissor.set(0, 0, 4, 4); two.scissorTest = true; r.setRenderTarget(two); r.render(this.f.scene, this.f.cam); M.u.tX.value = two.textures[0]; M.u.tY.value = two.textures[1]; r.setRenderTarget(ft); r.render(M.scene, M.cam); [A.tA.value, A.tB.value] = k; r.setRenderTarget(null); r.setViewport(0, 0, 8, 8); r.setScissor(0, 0, 8, 8); r.setScissorTest(true); this.draw(st, c, true);
  }
  /* the first half. done again only when something in it has changed; and once more in full size when the hand has come to rest. sig: what else it depends on, pre: what has to be drawn for it, band: the part of the height that can be seen */
  work(st, c, { sig = '', pre, band } = {}) {
    const g = this.got; if (!g) return; const S = st.S, r = st.r, u = this.u, F = u.uFit.value, L = u.uPar.value, ft = st.film(this), D = S.D; let y0 = 0, y1 = c.h; if (band) { y0 = clamp(Math.floor((band[0] - c.oy) * D) - 4, 0, c.h); y1 = clamp(Math.ceil((band[1] - c.oy) * D) + 4, 0, c.h) } if (y1 <= y0) return;
    const key = [g.i, g.f.toFixed(4), u.uHas.value, this.bl.toFixed(2), (L.x * 2e4).toFixed(0), (L.y * 2e4).toFixed(0), F.x.toFixed(1), F.y.toFixed(1), F.z.toFixed(1), F.w.toFixed(1), c.x, c.y, c.w, c.h, c.ox.toFixed(1), c.oy.toFixed(1), D, y0, y1, sig].join(); if (key === this.sig && ft.owner === this && g.a === this.ga) { this.quiet += S.dt; if (this.k === 1 || this.quiet < .13) return; this.k = 1 } else { this.quiet = 0; const k = u.uTs.value.x * FK[st.lv] / (F.z * D); this.k = k > .94 ? 1 : k }
    this.sig = key; this.ga = g.a; ft.owner = this; const k = this.k, w = Math.max(1, Math.ceil(c.w * k)), h = Math.max(1, Math.ceil(c.h * k)), a = Math.max(0, Math.floor((c.h - y1) * k)), b = Math.min(h, Math.ceil((c.h - y0) * k)); this.at = [w, h];
    if (g.m && this.pi !== g.i) { this.pi = g.i; const p = this.pk.u; p.tM.value = g.m; p.uFm.value = g.fm; r.setRenderTarget(this.pt); r.render(this.pk.scene, this.pk.cam) } pre?.();
    const f = this.f.u; f.uD.value = D * k; f.uO.value.set(0, c.h * k, c.ox, c.oy); const two = st.pair(); for (const t of [two, ft]) { t.viewport.set(0, 0, w, h); t.scissor.set(0, a, w, Math.max(1, b - a)); t.scissorTest = true } r.setRenderTarget(two); r.render(this.f.scene, this.f.cam);
    const M = st.mend ??= mender(), m = M.u; m.tX.value = two.textures[0]; m.tY.value = two.textures[1]; m.uLm.value.set(.5, .5, w - .5, h - .5); m.uGo.value.copy(u.uGo.value); m.uF.value = u.uHas.value ? u.uF.value : 0; m.uSc.value = F.z * D * k / 1920; r.setRenderTarget(ft); r.render(M.scene, M.cam);
  }
  /* bare: the second half needs nothing from the first */
  draw(st, c, bare) {
    const ft = st.film(this); if (!bare) { if (!this.got || !this.at) { const b = st.blk ??= st.sheet(); b.u.uA.value = 1; b.draw(st.r, 0); return false } if (ft.owner !== this) return false } const u = this.q.u, k = this.k || 1, [w, h] = this.at || [1, 1]; u.uD.value = st.S.D; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); u.uC.value.set(c.x, c.y, c.w, c.h); u.uK.value = k; u.uLm.value.set(.5, .5, w - .5, h - .5); u.uFs.value.set(ft.width, ft.height); u.tF.value = ft.texture; this.q.draw(st.r, 0); return true;
  }
}
export { sm };
