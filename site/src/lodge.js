import * as T from 'three';
import { dress, U, shadowMats } from './gl.js';
// Small paper houses that are lanterns: card walls with real openings, a lamp inside, a folded roof.
const box = (x0, x1, y0, y1) => ({ x0, x1, y0, y1 });
export const TYPES = [
  { w: 8.4, d: 6.6, h: 9.6, r: 17.6, o: 1.9, f: [{ ...box(-1.7, 1.7, .0, 5.9), arch: 1 }, box(-6.4, -3.5, 3.4, 6.9), box(3.5, 6.4, 3.4, 6.9), { c: [0, 12.2, 1.55] }], s: [box(-4.4, -1.7, 3.4, 6.9), box(1.7, 4.4, 3.4, 6.9)] },
  { w: 6.7, d: 5.7, h: 14.6, r: 21.4, o: 1.6, f: [box(-4.6, -1.7, 0, 5.4), box(1.4, 4.3, 2.6, 6.0), box(-4.4, -1.6, 8.9, 12.4), box(1.5, 4.3, 8.9, 12.4), box(-1.1, 1.1, 15.3, 17.6)], s: [box(-1.4, 1.4, 2.6, 6.0), box(-3.6, -1.2, 8.9, 12.4), box(1.2, 3.6, 8.9, 12.4)] },
  { w: 10.4, d: 6.0, h: 7.9, r: 14.4, o: 1.8, ch: [4.6, -1.2, 1.35, 17.0], f: [box(-3.4, -.4, 0, 5.2), box(-8.2, -5.2, 2.6, 5.8), box(1.8, 4.4, 2.6, 5.8), box(5.6, 8.2, 2.6, 5.8), { c: [0, 10.3, 1.2] }], s: [box(-1.7, 1.7, 2.6, 5.8)] },
];
export function lodge(t, lod) {
  const P = [], N = [], A = [], tri = (a, b, c, k, n) => { const u = b.clone().sub(a), v = c.clone().sub(a), m = n || u.cross(v).normalize(); for (const p of [a, b, c]) { P.push(p.x, p.y, p.z); N.push(m.x, m.y, m.z); A.push(k); } }, V = (x, y, z) => new T.Vector3(x, y, z), quad = (a, b, c, d, k) => { tri(a, b, c, k); tri(a, c, d, k); }, th = .85;
  const slab = (x0, x1, y0, y1, z0, z1, k) => { const q = (x, y, z) => V(x ? x1 : x0, y ? y1 : y0, z ? z1 : z0); quad(q(0, 0, 1), q(1, 0, 1), q(1, 1, 1), q(0, 1, 1), k); quad(q(1, 0, 0), q(0, 0, 0), q(0, 1, 0), q(1, 1, 0), k); quad(q(1, 0, 1), q(1, 0, 0), q(1, 1, 0), q(1, 1, 1), k); quad(q(0, 0, 0), q(0, 0, 1), q(0, 1, 1), q(0, 1, 0), k); quad(q(0, 1, 1), q(1, 1, 1), q(1, 1, 0), q(0, 1, 0), k); };
  const { w, d, h, r, o } = t, sl = (r - h) / w;
  if (lod) { const F = [[-w, 0], [w, 0], [w, h], [0, r], [-w, h]]; for (const z of [d, -d]) { const q = F.map(p => V(p[0], p[1], z)); if (z < 0) q.reverse(); tri(q[0], q[1], q[2], 0); tri(q[0], q[2], q[4], 0); tri(q[2], q[3], q[4], 0); } quad(V(w, 0, d), V(w, 0, -d), V(w, h, -d), V(w, h, d), 0); quad(V(-w, 0, -d), V(-w, 0, d), V(-w, h, d), V(-w, h, -d), 0); }
  else {
    const wall = (pts, holes, L, m) => { // one card with its openings cut out
      const s = new T.Shape(pts.map(p => new T.Vector2(...p))); for (const q of holes) { const p = new T.Path(); if (q.c) p.absellipse(q.c[0], q.c[1], q.c[2], q.c[2], 0, Math.PI * 2, true); else if (q.arch) { const cx = (q.x0 + q.x1) / 2, R = (q.x1 - q.x0) / 2; p.moveTo(q.x0, q.y0 + .01); p.lineTo(q.x0, q.y1 - R); p.absarc(cx, q.y1 - R, R, Math.PI, 0, true); p.lineTo(q.x1, q.y0 + .01); p.closePath(); } else { const y = Math.max(q.y0, .01); p.moveTo(q.x0, y); p.lineTo(q.x0, q.y1); p.lineTo(q.x1, q.y1); p.lineTo(q.x1, y); p.closePath(); } s.holes.push(p); }
      const g = new T.ExtrudeGeometry(s, { depth: th, bevelEnabled: false, curveSegments: 7 }), G = g.index ? g.toNonIndexed() : g, p = G.attributes.position, a = V(), b = V(), c = V(); for (let i = 0; i < p.count; i += 3) { a.fromBufferAttribute(p, i); b.fromBufferAttribute(p, i + 1); c.fromBufferAttribute(p, i + 2); const x = (a.x + b.x + c.x) / 3, y = (a.y + b.y + c.y) / 3, side = Math.abs(a.z - b.z) + Math.abs(b.z - c.z) > .1; const hole = side && holes.some(q => q.c ? Math.hypot(x - q.c[0], y - q.c[1]) < q.c[2] + .05 : x > q.x0 - .05 && x < q.x1 + .05 && y > q.y0 - .05 && y < q.y1 + .05); tri(a.clone().applyMatrix4(m), b.clone().applyMatrix4(m), c.clone().applyMatrix4(m), hole ? 3 : 0); }
      void L; };
    const F = [[-w, 0], [w, 0], [w, h], [0, r], [-w, h]], S = [[-d + th, 0], [d - th, 0], [d - th, h], [-d + th, h]], M = (x, z, ry) => new T.Matrix4().makeRotationY(ry).setPosition(x, 0, z);
    wall(F, t.f, 0, M(0, d - th, 0)); wall(F, t.f, 0, M(0, -d + th, Math.PI)); wall(S, t.s, 0, M(w - th, 0, Math.PI / 2)); wall(S, t.s, 0, M(-w + th, 0, -Math.PI / 2));
    // the lamp: a bright sheet a little way in, seen only through the openings
    const g = 2.6, e = w - 1.1, ye = h - .1, ap = r - 1.3; for (const z of [d - g, -d + g]) { const k = Math.sign(z), a = V(-k * e, 0, z), b = V(k * e, 0, z), c = V(k * e, ye, z), t = V(0, ap, z), f = V(-k * e, ye, z); tri(a, b, c, 2); tri(a, c, f, 2); tri(f, c, t, 2); } quad(V(w - g, 0, d - 1), V(w - g, 0, -d + 1), V(w - g, h, -d + 1), V(w - g, h, d - 1), 2); quad(V(-w + g, 0, -d + 1), V(-w + g, 0, d - 1), V(-w + g, h, d - 1), V(-w + g, h, -d + 1), 2);
  }
  { // roof: two thick leaves meeting in a ridge
    const e = d + o, ex = w + o, t0 = lod ? .2 : .95, nx = sl / Math.hypot(1, sl), ny = 1 / Math.hypot(1, sl), y = x => r - Math.abs(x) * sl + .02; for (const k of [1, -1]) { const a = V(0, y(0), 0), b = V(k * ex, y(ex), 0), up = V(k * nx * t0, ny * t0, 0), c = b.clone().add(up), f = V(0, y(0) + t0 / ny, 0), z = (p, q) => p.clone().setZ(q), q4 = (p, q, s, u, n) => k > 0 ? quad(p, q, s, u, n) : quad(u, s, q, p, n); q4(z(f, e), z(c, e), z(c, -e), z(f, -e), 1); q4(z(a, -e), z(b, -e), z(b, e), z(a, e), 1); q4(z(b, e), z(b, -e), z(c, -e), z(c, e), 1); q4(z(a, e), z(b, e), z(c, e), z(f, e), 1); q4(z(f, -e), z(c, -e), z(b, -e), z(a, -e), 1); }
    if (t.ch) { const [x, z, s, top] = t.ch; slab(x - s, x + s, r - x * sl - 1, top, z - s, z + s, 1); }
  }
  for (let i = 1; i < P.length; i += 3) P[i] -= 9; const G = new T.BufferGeometry(); G.setAttribute('position', new T.Float32BufferAttribute(P, 3)); G.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); G.setAttribute('aP', new T.Float32BufferAttribute(A, 1)); return G;
}
export const LAMP = { value: 0 };
// aT paper, aR roof paper, aL lamp: when it comes on, how bright, how warm, spare
export const lodgeMat = () => dress(new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: .86, side: T.DoubleSide, specularIntensity: .5 }), { key: 'lodge', uniforms: { uLamp: LAMP }, vh: 'attribute vec3 aT,aR; attribute vec4 aL; attribute float aP; varying vec3 vT; varying float vP; varying vec3 vO; varying vec4 vL;', vb: 'vT=aP>.5&&aP<1.5?aR:aT; vP=aP; vO=position; vL=aL;', fh: 'varying vec3 vT; varying float vP; varying vec3 vO; varying vec4 vL; uniform float uLamp;',
  fc: 'vec3 fb=texture(uPl,vO.xy*.021+vL.xy*3.1).rgb; diffuseColor.rgb=vT*(.965+.07*(fb.z-.5)+.05*(texture(uPl,vO.zy*.05+vL.yx*5.).z-.5)); float lamp=smoothstep(vL.x,vL.x+.035,uLamp)*vL.y; bool pane=vP>1.5&&vP<2.5; if(pane) diffuseColor.rgb=vec3(.035,.030,.026);',
  fo: 'vec3 wm=mix(vec3(1.,.47,.13),vec3(1.,.66,.34),vL.z); float dl=length(vec3(vO.x,vO.y+4.2,vO.z*.6)); if(pane) outgoingLight+=wm*lamp*(1.15+3.1*exp(-dl*dl*.028)); else { float in_=gl_FrontFacing?0.:1.; outgoingLight+=vT*wm*lamp*(vP>2.5?1.05:.17*exp(-dl*dl*.010)*(vP>.5?.55:1.)+in_*.7); outgoingLight+=vT*wm*min(uLamp,1.)*.040*(.6+.8*fb.y); if(!gl_FrontFacing) outgoingLight*=.8; }' });
// a little of every lamp spills into the air around it
export const haloMat = () => new T.ShaderMaterial({ glslVersion: T.GLSL3, transparent: true, depthWrite: false, blending: T.CustomBlending, blendEquation: T.AddEquation, blendSrc: T.OneFactor, blendDst: T.OneFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor, toneMapped: false, uniforms: { uLamp: LAMP, uS: U.uS, uK: { value: 1 } },
  vertexShader: 'in vec4 aL; uniform float uLamp,uS; out vec2 vU; flat out vec3 vC; void main(){ vU=uv*2.-1.; float on=smoothstep(aL.x,aL.x+.035,uLamp)*aL.y; vC=mix(vec3(1.,.44,.12),vec3(1.,.62,.30),aL.z)*on; vec4 c=modelMatrix*instanceMatrix*vec4(0.,-3.,9.,1.); vec4 v=viewMatrix*c; v.xy+=vU*31.*uS*step(.01,on); gl_Position=projectionMatrix*v; }',
  fragmentShader: 'precision highp float; in vec2 vU; flat in vec3 vC; uniform float uK; layout(location=0) out vec4 o; void main(){ float r=length(vU); float g=exp(-r*r*7.)*.20+exp(-r*r*2.6)*.055; g*=smoothstep(1.,.7,r); o=vec4(vC*g*uK,0.); }' });
void shadowMats;
