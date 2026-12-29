// between two photographs of the turning plate. the shape of the frame tells where every point of it stood in the one and will stand in the other, so nothing tears and nothing doubles
import { THREE, fsq } from './stage.js'; import { CINE } from './cine.js';
const RAD = Math.PI / 180, C = [-70, 186, 905], L = [13, 25, 40], T = [0, 7.1, 64], FX = 18 / 96;
const LENS = /* glsl */`uniform vec3 uR, uU, uV; const vec3 kC = vec3(-70.,186.,905.), kT = vec3(0.,7.1,64.); const vec2 kF = vec2(.1875,.10546875), PX = vec2(1./1920.,1./1080.);
/* depth is kept as nearness: 0 is nothing, more is closer */
float nz(sampler2D t, vec2 q){ return texture2D(t, vec2(q.x, 1.-q.y)).r; }
float soft(float z){ return 1.7+87.*abs(z-800.)/z; }   /* how far the lens spreads an edge at this distance, in pixels of 1920 */
vec2 ring(float i, float n){ float a = i*6.2831853/n; return vec2(cos(a), sin(a)); }`;
/* the edge of a photograph is soft: how much of the frame reaches a place, not only whether it is there */
const REACH = /* glsl */`
float near(sampler2D t, vec2 q, float m){ for(float i=0.;i<8.;i++){ vec2 o = ring(i, 8.)*PX; m = max(m, max(nz(t, q+o*13.), nz(t, q+ring(i+.5, 8.)*PX*6.))); } return m; }
float reach(sampler2D t, vec2 q, float m){ float r = soft(1100.-m), s = 0.; for(float i=0.;i<6.;i++) s += step(m-14., nz(t, q+ring(i, 6.)*PX*r*.45))+step(m-14., nz(t, q+ring(i+.5, 6.)*PX*r*.98)); return smoothstep(0., .22, s/12.); }`;
export const BETWEEN = CINE + LENS + REACH + /* glsl */`uniform sampler2D tZ, tZA, tZB, tH; uniform vec2 uTu;
vec3 spin(vec2 q, float z, float d){ vec3 w = kC+z*((q.x*2.-1.)*kF.x*uR+(1.-2.*q.y)*kF.y*uU+uV)-kT; float c = cos(d), s = sin(d); w = vec3(c*w.x+s*w.z, w.y, c*w.z-s*w.x)+kT-kC; vec3 e = vec3(dot(w,uR), dot(w,uU), dot(w,uV)); return vec3(.5+.5*e.x/(e.z*kF.x), .5-.5*e.y/(e.z*kF.y), e.z); }
/* what stands still behind it: taken from the photograph where nothing is in the way, or from the empty table */
vec3 hall(vec2 q){ vec2 u = vec2(q.x, 1.-q.y); float wa = (1.-uF)*(1.-texture2D(tZA, u).g), wb = uF*(1.-texture2D(tZB, u).g), w = max(.05-wa-wb, 0.); vec3 c = w > 0. ? w*up(texture2D(tH, q).rgb) : vec3(0.); return (c+wa*up(cr(tA, q))+wb*up(cr(tB, q)))/(wa+wb+w); }
/* a point of the frame, seen by both photographs. the one it is hidden in has no say; hidden in both, the hall fills the gap */
vec3 skin(vec2 q, float n){ vec3 a = spin(q, 1100.-n, uTu.x), b = spin(q, 1100.-n, uTu.y); float g = smoothstep(.12, .88, uF), wa = (1.-g)*(1.-smoothstep(3., 6., nz(tZA, a.xy)-1100.+a.z)), wb = g*(1.-smoothstep(3., 6., nz(tZB, b.xy)-1100.+b.z)), w = max(.04-wa-wb, 0.); vec3 c = w > 0. ? w*hall(q) : vec3(0.); return (c+wa*up(cr(tA, a.xy))+wb*up(cr(tB, b.xy)))/(wa+wb+w); }
vec3 spun(vec2 q){ float n = nz(tZ, q), m = near(tZ, q, n); vec3 c = n > 0. ? skin(q, n) : hall(q); if(m > n+6.){ float w = reach(tZ, q, m); if(w > 0.) c = mix(c, skin(q, m), w); } return c; }
/* the same, quick and rough: seven of these make a trail */
vec3 rush(vec2 q){ float n = nz(tZ, q); vec2 a = q, b = q; if(n > 0.){ a = spin(q, 1100.-n, uTu.x).xy; b = spin(q, 1100.-n, uTu.y).xy; } else { vec2 u = vec2(q.x, 1.-q.y); float wa = (1.-uF)*(1.-texture2D(tZA, u).g), wb = uF*(1.-texture2D(tZB, u).g), w = max(.05-wa-wb, 0.); return (w*up(texture2D(tH, q).rgb)+wa*up(texture2D(tA, q).rgb)+wb*up(texture2D(tB, q).rgb))/(wa+wb+w); } return mix(up(texture2D(tA, a).rgb), up(texture2D(tB, b).rgb), smoothstep(.12, .88, uF)); }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uFit.xy)/uFit.zw; vec3 c; float h = texture2D(tG, f/256.+uGo.x*.37).r;
  if(uHas < .5) c = up(cr(tA, q)); else if(uBl < .02) c = spun(q); else { /* a quick turn leaves a trail, the hall behind it does not */ vec2 v = (spin(q, 812., uTu.y).xy-spin(q, 812., uTu.x).xy)*uBl; float k = 0.; for(float j=0.;j<7.;j++) k = max(k, nz(tZ, q+v*(j/6.-.5))); if(k > 0.){ c = vec3(0.); for(float j=0.;j<7.;j++) c += rush(q+v*((j+h)/7.-.5)); c /= 7.; } else c = spun(q); }
  c = dn(c*uEx); if(q.x<0.||q.x>1.||q.y<-.09||q.y>1.) c = vec3(0.); /* a little of the wall is carried on above the picture */ gl_FragColor = vec4(clamp(stock(c, f), 0., 1.), 1.); }`;
const ZV = 'uniform vec3 uLo; uniform float uSc; varying float vD; void main(){ vec4 m = modelViewMatrix*vec4(uLo+position*uSc, 1.); vD = -m.z; gl_Position = projectionMatrix*m; }', ZF = 'precision highp float; varying float vD; void main(){ gl_FragColor = vec4(1100.-vD, 0., 0., 1.); }';
export const zmat = p => new THREE.ShaderMaterial({ vertexShader: ZV, fragmentShader: ZF, uniforms: { uLo: { value: new THREE.Vector3(...p.lo) }, uSc: { value: p.s } }, side: THREE.DoubleSide, blending: THREE.NoBlending });
export class Between {
  constructor(rays, small) {
    const V = (...v) => new THREE.Vector3(...v), f = V(L[0] - C[0], L[1] - C[1], L[2] - C[2]).normalize(), r = f.clone().cross(V(0, 1, 0)).normalize(), u = r.clone().cross(f), W = small ? 960 : 1440, H = W * 9 / 16; this.rays = rays; this.key = ['', '']; this.W = W; this.H = H;
    const rt = (z, F) => new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, format: F, depthBuffer: z, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false }); this.raw = [rt(true, THREE.RedFormat), rt(true, THREE.RedFormat)]; this.ab = [rt(false, THREE.RGFormat), rt(false, THREE.RGFormat)]; const ax = { uR: { value: r }, uU: { value: u }, uV: { value: f } };
    this.u = { ...ax, tZ: { value: this.raw[0].texture }, tZA: { value: this.ab[0].texture }, tZB: { value: this.ab[1].texture }, tH: { value: null }, uTu: { value: new THREE.Vector2() } };
    this.q = fsq(`precision highp float; varying vec2 vUv; uniform sampler2D tR;${LENS}${REACH} void main(){ vec2 q = vec2(vUv.x, 1.-vUv.y); float n = nz(tR, q), m = near(tR, q, n); gl_FragColor = vec4(n, n > 0. ? 1. : m > 0. ? reach(tR, q, m) : 0., 0., 1.); }`, { tR: { value: this.raw[1].texture }, ...ax }, { blending: THREE.NoBlending });
  }
  depth(st, rt, a) { const r = st.r, R = this.rays; R.now.root.traverse(o => { if (o.isMesh) o.material = o.zm }); R.t.rotation.y = a * RAD; R.scene.updateMatrixWorld(); R.cam.clearViewOffset(); r.setRenderTarget(rt); r.setClearColor(0, 0); r.clear(true, true, false); r.render(R.scene, R.cam); R.now.root.traverse(o => { if (o.isMesh) o.material = o.xm }) }
  /* id: which frame. a0, a1: the angles of the two photographs, a: where the plate is now */
  set(st, id, a0, a1, a) {
    const r = st.r, want = [id + a0, id + a1]; if (this.key[1] === want[0] || this.key[0] === want[1]) { this.ab.reverse(); this.key.reverse() }
    want.forEach((k, i) => { if (this.key[i] === k) return; this.key[i] = k; this.depth(st, this.raw[1], i ? a1 : a0); r.setRenderTarget(this.ab[i]); r.render(this.q.scene, this.q.cam) }); this.depth(st, this.raw[0], a); this.u.tZA.value = this.ab[0].texture; this.u.tZB.value = this.ab[1].texture; this.u.uTu.value.set((a0 - a) * RAD, (a1 - a) * RAD);
  }
  drop() { this.key = ['', ''] }
}
