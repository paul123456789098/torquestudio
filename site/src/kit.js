import * as T from 'three';
import { dress, U } from './gl.js';
// flat card with rounded or clipped corners, a punched hole, soft edges; uv covers the face, u<0 marks the back
export function card(w, h, o = {}) {
  const s = new T.Shape(), r = o.r ?? 8, c = o.clip || 0, x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
  if (c) { s.lineTo(x + w, y + h - c); s.lineTo(x + w - c, y + h); s.lineTo(x + c, y + h); s.lineTo(x, y + h - c); } else { s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); }
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); for (const q of o.holes || []) { const p = new T.Path(); p.absellipse(q[0], q[1], q[2], q[2], 0, Math.PI * 2, true); s.holes.push(p); }
  const d = o.d ?? 2, b = Math.min(d * .32, .8), g = new T.ExtrudeGeometry(s, { depth: d - 2 * b, bevelEnabled: true, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 2, curveSegments: 28 }); g.translate(0, 0, -(d - 2 * b) / 2);
  const p = g.attributes.position, n = g.attributes.normal, u = new Float32Array(p.count * 2); if (o.curl) { for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) + o.curl * ((p.getY(i) / h * 2) ** 2 - .3)); }
  for (let i = 0; i < p.count; i++) { const a = p.getX(i) / w + .5; u[i * 2] = n.getZ(i) < -.5 ? 1 - a : a; u[i * 2 + 1] = p.getY(i) / h + .5; } g.setAttribute('uv', new T.BufferAttribute(u, 2)); const sd = new Float32Array(p.count); for (let i = 0; i < p.count; i++) sd[i] = n.getZ(i) > .5 ? 1 : n.getZ(i) < -.5 ? -1 : 0; g.setAttribute('aSide', new T.BufferAttribute(sd, 1)); return g;
}
export const ring = (R, r, x = 0, y = 0, z = 0) => { const g = new T.TorusGeometry(R, r, 14, 48); g.translate(x, y, z); return g; };
const FIB = `vec3 fb=texture(uPl,vUv0*vec2(1.7,2.3)+vI0*.37).rgb,fb2=texture(uPl,vUv0.yx*7.1+vI0*.71).rgb; float fh=(fb.z-.5)*.10+(fb2.z-.5)*.16;`;
export function stock(o = {}) { // heavy uncoated card; map may be an atlas, chosen per instance
  const at = o.atlas; const m = dress(new T.MeshPhysicalMaterial({ color: o.color || 0xffffff, roughness: o.rough ?? .82, metalness: 0, sheen: .18, sheenRoughness: .8, sheenColor: new T.Color(1, 1, 1) }), {
    key: 'stock' + (at ? 'a' : '') + (o.map ? 'm' : '') + (o.key || ''), uniforms: { uAt: { value: o.map || null }, uAn: { value: at || new T.Vector2(1, 1) }, uBk: { value: new T.Color(o.back || o.color || '#fff') } },
    vh: `attribute float aSide; ${at ? 'attribute vec2 aCell; attribute vec3 aTint;' : ''} varying vec2 vUv0; varying float vSd; varying vec2 vCe; varying float vI0; varying vec3 vTi;`, vb: `vUv0=uv; vSd=aSide; vCe=${at ? 'aCell' : 'vec2(0.)'}; vTi=${at ? 'aTint' : 'vec3(1.)'}; vI0=${at ? 'aCell.x*3.1+aCell.y' : '0.'};`,
    fh: 'uniform sampler2D uAt; uniform vec2 uAn; uniform vec3 uBk; varying vec2 vUv0; varying float vSd; varying vec2 vCe; varying float vI0; varying vec3 vTi;', fc: FIB + `diffuseColor.rgb*=vTi; ${o.map ? `{ vec2 a=(vCe+vec2(vUv0.x,1.-vUv0.y))/uAn; a.y=1.-a.y; vec4 tx=texture(uAt,a); if(vSd>.4) diffuseColor.rgb=mix(diffuseColor.rgb,tx.rgb,tx.a); ${o.backMap || ''} }` : ''} if(vSd<-.4&&${o.useBack ? 'true' : 'false'}) diffuseColor.rgb=uBk; diffuseColor.rgb*=1.+fh; if(abs(vSd)<.4) diffuseColor.rgb*=.90;`, fr: 'roughnessFactor=clamp(roughnessFactor+fh*.8,0.,1.);' }); return m;
}
export const metal = (c, r = .24, key = '') => dress(new T.MeshPhysicalMaterial({ color: c, roughness: r, metalness: 1 }), { key: 'metal' + key });
// a turned brass peg set into the wall, cords hang in its groove
export const peg = (z = 150) => { const p = [[0, 0], [17, 0], [17.6, 1], [17, 2.8], [12.5, 4.6], [9, 6.4], [7.2, 9.5], [6.4, 15], [6, z - 16], [6.6, z - 9], [6.6, z - 7], [4.9, z - 4.5], [4.4, z], [4.9, z + 4.5], [6.8, z + 7], [9.8, z + 8.6], [12, z + 12], [12.6, z + 15.5], [11.8, z + 19], [9, z + 22], [4.6, z + 23.6], [0, z + 24]], o = []; for (let i = 0; i < p.length - 1; i++) for (let j = 0; j < 4; j++) o.push(new T.Vector2(p[i][0] + (p[i + 1][0] - p[i][0]) * j / 4, p[i][1] + (p[i + 1][1] - p[i][1]) * j / 4)); o.push(new T.Vector2(...p.at(-1))); const g = new T.LatheGeometry(o, 56); g.rotateX(Math.PI / 2); return g; };
export const lacquer = (c, r = .24, cc = .7) => dress(new T.MeshPhysicalMaterial({ color: c, roughness: r, clearcoat: cc, clearcoatRoughness: .1 }), { key: 'lac' });
export function atlas(cw, ch, nx, ny, draw) { const c = document.createElement('canvas'); c.width = cw * nx; c.height = ch * ny; const g = c.getContext('2d'); for (let i = 0; i < nx * ny; i++) { g.save(); g.translate(i % nx * cw, (i / nx | 0) * ch); g.beginPath(); g.rect(0, 0, cw, ch); g.clip(); draw(g, i, cw, ch); g.restore(); } const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; return t; }
export const inst = (geo, mat, n) => { const m = new T.InstancedMesh(geo, mat, n); m.frustumCulled = false; m.instanceMatrix.setUsage(T.DynamicDrawUsage); return m; };
export const iatt = (g, n, a, k) => { g.setAttribute(n, new T.InstancedBufferAttribute(new Float32Array(a), k)); };
void U;
