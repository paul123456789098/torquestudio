import * as T from 'three';
import { dress, shadowMats, lin } from './gl.js';

const iattr = (g, n, k, max) => { const a = new T.InstancedBufferAttribute(new Float32Array(max * k), k); a.setUsage(T.DynamicDrawUsage); g.setAttribute(n, a); return a; };
export const PAL = ['#0b3b47', '#FF6B1A', '#F3EEE4', '#B98A45', '#00303C', '#e9e2d6'].map(lin);

// ---- cords: twisted thread, straight when it carries weight, sagging when it does not ----
const CVH = `uniform float uFl; attribute vec3 aE; attribute vec3 iA; attribute vec3 iB; attribute vec4 iP; attribute vec3 iC; varying vec4 vCd; varying vec3 vCc;`;
const CVB = `vec3 cA=iA,cB=iB; float cR=max(iP.x,1.1),cK=min(5.*cR/max(length(cB-cA),1.),.22),ct=aE.x<-.5?cK*aE.y:aE.x>.5?1.-cK*aE.y:mix(cK,1.-cK,position.y); vec3 cc=mix(cA,cB,ct); cc.y-=iP.y*4.*ct*(1.-ct); vec3 td=normalize(cB-cA+vec3(1e-5)); td.y-=iP.y*4.*(1.-2.*ct)/max(length(cB-cA),1.); if(cc.y<uFl+iP.x){ cc.y=uFl+iP.x; td.y=0.; td.x+=1e-4; } td=normalize(td); vec3 s1=normalize(cross(td,vec3(.02,.05,1.))); vec3 s2=cross(s1,td);`;
export class Cords {
  constructor(max = 80) {
    // rings along the thread; four at either end make the knot it is tied with
    const E = [[-1, 0, 1], [-1, .10, 1.75], [-1, .82, 1.75], [-1, 1, 1]], K = [...E, ...Array.from({ length: 19 }, (_, i) => [0, 0, 1, (i + 1) / 20]), ...E.slice().reverse().map(([, d, r]) => [1, d, r])], RA = 9, P = [], N = [], V = [], I = []; K.forEach(([e, d, r, t = e < 0 ? 0 : 1], k) => { for (let j = 0; j <= RA; j++) { const a = j / RA * 2 * Math.PI, x = Math.sin(a), z = Math.cos(a); P.push(x, t, z); N.push(x, 0, z); V.push(e, d, r); if (k && j < RA) { const q = k * (RA + 1) + j, o = q - RA - 1; I.push(o, o + 1, q, q, o + 1, q + 1); } } });
    const g = new T.InstancedBufferGeometry(); g.setIndex(I); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('aE', new T.Float32BufferAttribute(V, 3));
    this.a = iattr(g, 'iA', 3, max); this.b = iattr(g, 'iB', 3, max); this.p = iattr(g, 'iP', 4, max); this.c = iattr(g, 'iC', 3, max); this.g = g; this.n = 0; this.max = max;
    const vb = CVB + `transformed=cc+(s1*position.x+s2*position.z)*(aE.z>1.?mix(cR*aE.z,iP.x,iP.w):iP.x); vCd=vec4(ct*length(cB-cA),atan(position.z,position.x),iP.x,iP.z); vCc=iC;`, vn = CVB + `objectNormal=normalize(s1*position.x+s2*position.z);`;
    this.fl = { value: -1e5 }; const m = dress(new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: .78, clearcoat: .001 }), { key: 'cord', lite: 1, uniforms: { uFl: this.fl }, vh: CVH, vb: vb.replace(CVB, ''), vn, fh: 'varying vec4 vCd; varying vec3 vCc;', fc: `float ph=vCd.x*1.55/max(vCd.z,.6), tw=sin(ph+vCd.y*2.)*(1.-smoothstep(.9,2.4,fwidth(ph))); diffuseColor.rgb=vCc*(.88+.18*tw);` });
    this.mesh = new T.Mesh(g, m); this.mesh.frustumCulled = false; const s = shadowMats({ vh: CVH, vb: vb, vn: '', uniforms: { uFl: this.fl } }); this.mesh.userData.depthMat = s.depthMat; this.mesh.userData.maskMat = s.maskMat;
  }
  begin() { this.n = 0; }
  add(ax, ay, az, bx, by, bz, len, r = 1.2, col = PAL[0], plain = 0) {
    const i = this.n++; if (i >= this.max) return; this.a.setXYZ(i, ax, ay, az); this.b.setXYZ(i, bx, by, bz); const d = Math.hypot(ax - bx, ay - by, az - bz), sag = len > d * 1.004 ? Math.min(Math.sqrt(.375 * d * (len - d)) || 0, d * .22 + 10) : 0; this.p.setXYZW(i, r, sag, 0, plain); this.c.setXYZ(i, col.x, col.y, col.z);
  }
  end() { this.g.instanceCount = Math.min(this.n, this.max); for (const a of [this.a, this.b, this.p, this.c, this.u].filter(Boolean)) a.needsUpdate = true; }
}

// ---- arms: one bent rod, highest where it hangs, an eye at each end ----
const AVH = `attribute vec4 aR; attribute vec3 iA; attribute vec3 iB; attribute vec4 iP; attribute vec3 iC; attribute vec3 iU; varying vec3 vCc;
vec3 rodAt(float u,out vec3 t){ vec3 d=iB-iA; float L=length(d); vec3 dx=d/L; vec3 up=normalize(iU-dx*dot(iU,dx)); float s=iP.y,h=iP.x; float k=u<s?(1.-u/max(s,.02)):((u-s)/max(1.-s,.02)); float arch=iP.w; float y=h*(1.-k*k)*arch; float dy=(u<s?2.*k/max(s,.02):-2.*k/max(1.-s,.02))*h*arch/L; t=normalize(dx+up*dy); return iA+d*u+up*y; }`;
const AVN = `vec3 rt; vec3 rc; { float L=length(iB-iA); float sl=2.*iP.x*iP.w/(max(aR.x<.5?iP.y:1.-iP.y,.02)*L); float u=aR.x+aR.y/(L*sqrt(1.+sl*sl)); rc=rodAt(clamp(u,0.,1.),rt); } vec3 rs=normalize(cross(rt,iU+vec3(0.,0.,1e-4))); vec3 ru=cross(rs,rt); objectNormal=normalize(rt*normal.x+ru*normal.y+rs*normal.z);`;
const AVB = `float ex=aR.z; transformed=rc+rt*ex+(ru*position.y+rs*position.z)*mix(1.,iP.z,aR.w); vCc=iC;`;
export class Arms {
  constructor(max = 24, color) {
    const P = [], N = [], R = [], I = []; const SEG = 72, RAD = 14; // rod
    for (let i = 0; i <= SEG; i++) { const u = i / SEG, taper = .74 + .26 * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, u))), .5); for (let j = 0; j <= RAD; j++) { const a = j / RAD * 2 * Math.PI; P.push(0, Math.cos(a) * taper, Math.sin(a) * taper); N.push(0, Math.cos(a), Math.sin(a)); R.push(u, (1 - 2 * u) * 5.6, 0, 1); } }
    for (let i = 0; i < SEG; i++) for (let j = 0; j < RAD; j++) { const a = i * (RAD + 1) + j, b = a + RAD + 1; I.push(a, a + 1, b, b, a + 1, b + 1); }
    for (const e of [0, 1]) { const t = new T.TorusGeometry(4.6, 1.75, 12, 28), o = P.length / 3, sg = e ? 1 : -1; for (let i = 0; i < t.attributes.position.count; i++) { P.push(0, t.attributes.position.getY(i), t.attributes.position.getZ(i)); N.push(t.attributes.normal.getX(i), t.attributes.normal.getY(i), t.attributes.normal.getZ(i)); R.push(e, 0, t.attributes.position.getX(i), 0); } for (const k of t.index.array) I.push(k + o); }
    const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('aR', new T.Float32BufferAttribute(R, 4)); g.setIndex(I);
    this.a = iattr(g, 'iA', 3, max); this.b = iattr(g, 'iB', 3, max); this.p = iattr(g, 'iP', 4, max); this.c = iattr(g, 'iC', 3, max); this.u = iattr(g, 'iU', 3, max); this.g = g; this.max = max; this.n = 0; this.color = color || PAL[0];
    const m = dress(new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: .42, metalness: 0, clearcoat: .7, clearcoatRoughness: .16 }), { key: 'arm', lite: 1, vh: AVH, vn: AVN, vb: AVB, fh: 'varying vec3 vCc;', fc: 'diffuseColor.rgb=vCc;' });
    this.mesh = new T.Mesh(g, m); this.mesh.frustumCulled = false; const s = shadowMats({ vh: AVH, vn: AVN, vb: AVB }); this.mesh.userData.depthMat = s.depthMat; this.mesh.userData.maskMat = s.maskMat;
  }
  begin() { this.n = 0; }
  add(A, B, h, s, r = 2.6, col = this.color, arch = 1, P = null) { const i = this.n++; if (i >= this.max) return; if (P) { const x = B.x - A.x, y = B.y - A.y, z = B.z - A.z, ux = P.x - A.x - x * s, uy = P.y - A.y - y * s, uz = P.z - A.z - z * s, d = (ux * x + uy * y + uz * z) / (x * x + y * y + z * z || 1); this.u.setXYZ(i, ux, uy, uz); h = Math.min(h * 1.6, Math.max(h * .7, Math.hypot(ux - x * d, uy - y * d, uz - z * d))); } else this.u.setXYZ(i, 0, 1, 0); this.a.setXYZ(i, A.x, A.y, A.z); this.b.setXYZ(i, B.x, B.y, B.z); this.p.setXYZW(i, h, s, r, arch); this.c.setXYZ(i, col.x, col.y, col.z); }
  end() { this.g.instanceCount = Math.min(this.n, this.max); for (const a of [this.a, this.b, this.p, this.c, this.u].filter(Boolean)) a.needsUpdate = true; }
}
