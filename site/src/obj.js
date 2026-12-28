import * as T from 'three';
import { MeshoptDecoder } from 'meshoptimizer';
import { dress } from './gl.js';
const A = window.__A || {}, cache = {}, buf = async u => new Uint8Array(await (await fetch(u)).arrayBuffer());
export const META = {};
export async function tex(u, srgb, rep) { const im = await createImageBitmap(await (await fetch(u)).blob(), { imageOrientation: 'flipY', colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), t = new T.Texture(im); t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.colorSpace = srgb ? T.SRGBColorSpace : T.NoColorSpace; if (rep) t.wrapS = t.wrapT = T.RepeatWrapping; t.needsUpdate = true; return t; }
export async function geo(n) {
  await MeshoptDecoder.ready; const b = await buf(A['m_' + n]), hl = new DataView(b.buffer).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(b.subarray(4, 4 + hl))); let o = 4 + hl; META[n] = h;
  const vb = new Uint8Array(h.v * h.st), ib = new Uint8Array(h.i * 4); MeshoptDecoder.decodeVertexBuffer(vb, h.v, h.st, b.subarray(o, o + h.vl)); o += h.vl; MeshoptDecoder.decodeIndexBuffer(ib, h.i, 4, b.subarray(o, o + h.il));
  const V = h.v, P = new Int16Array(V * 4), N = new Int8Array(V * 4), dv = new DataView(vb.buffer), C = h.col ? new Uint8Array(V * 4) : null, U = h.col ? new Float32Array(V * 2) : new Uint16Array(V * 2);
  for (let i = 0; i < V; i++) { const q = i * h.st; P[i * 4] = dv.getInt16(q, true); P[i * 4 + 1] = dv.getInt16(q + 2, true); P[i * 4 + 2] = dv.getInt16(q + 4, true); P[i * 4 + 3] = 32767; let x = dv.getInt8(q + 6) / 127, y = dv.getInt8(q + 7) / 127, z = 1 - Math.abs(x) - Math.abs(y); if (z < 0) { const a = (1 - Math.abs(y)) * (x >= 0 ? 1 : -1), c = (1 - Math.abs(x)) * (y >= 0 ? 1 : -1); x = a; y = c; } const l = 127 / Math.hypot(x, y, z); N[i * 4] = x * l; N[i * 4 + 1] = y * l; N[i * 4 + 2] = z * l; if (C) { U[i * 2] = dv.getFloat32(q + 8, true); U[i * 2 + 1] = dv.getFloat32(q + 12, true); for (let j = 0; j < 4; j++) C[i * 4 + j] = vb[q + 16 + j]; } else { U[i * 2] = dv.getUint16(q + 8, true); U[i * 2 + 1] = dv.getUint16(q + 10, true); } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 4, true)); g.setAttribute('normal', new T.BufferAttribute(N, 4, true)); g.setAttribute('uv', new T.BufferAttribute(U, 2, !h.col)); if (C) g.setAttribute('aCol', new T.BufferAttribute(C, 4, true)); const I = new Uint32Array(ib.buffer); g.setIndex(new T.BufferAttribute(V < 65536 ? new Uint16Array(I) : I, 1)); g.boundingSphere = new T.Sphere(new T.Vector3(), 1.75); return g;
}
const LOOK = { bootie: { sheen: .5, sheenRoughness: .7 }, pennant: { sheen: .55, sheenRoughness: .6 }, handle: { clearcoat: .55, clearcoatRoughness: .1 }, slider: { clearcoat: .55, clearcoatRoughness: .1 }, bobber: { clearcoat: .5, clearcoatRoughness: .05 }, badge: { clearcoat: .35, clearcoatRoughness: .08 }, house: { clearcoat: .12, clearcoatRoughness: .2 }, umbrella: { sheen: .25, sheenRoughness: .5 }, acorn: { clearcoat: .18, clearcoatRoughness: .14 } };
export function thing(n) { // promise of {geo, mat}; loaded once, shared by every scene that hangs it
  return cache[n] = cache[n] || (async () => {
    const [g, c, o, nm] = await Promise.all([geo(n), A['c_' + n] && tex(A['c_' + n], true), A['o_' + n] && tex(A['o_' + n]), A['n_' + n] && tex(A['n_' + n])]); const k = LOOK[n] || {}; let m;
    if (g.attributes.aCol) m = dress(new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: .88, sheenColor: new T.Color('#fff3e0'), ...k, side: T.DoubleSide }), { key: 'yarn', vh: 'attribute vec4 aCol; varying vec4 vC; varying vec2 vY;', vb: 'vC=vec4(pow(aCol.rgb,vec3(2.2)),aCol.a); vY=uv;', fh: 'varying vec4 vC; varying vec2 vY; float gAO;', fc: 'float pl=sin((vY.x+vY.y)*12.566); float pw=fwidth((vY.x+vY.y)*12.566); pl*=1.-smoothstep(1.2,3.,pw); gAO=vC.a; diffuseColor.rgb=vC.rgb*(.90+.13*pl)*mix(.42,1.,gAO);', fo: 'outgoingLight*=mix(.55,1.,gAO);' });
    else m = dress(new T.MeshPhysicalMaterial({ map: c || null, normalMap: nm || null, roughnessMap: o || null, metalnessMap: o || null, aoMap: o || null, roughness: 1, metalness: o ? 1 : 0, aoMapIntensity: 1, sheenColor: new T.Color('#ffffff'), ...k, side: ['taxes', 'pennant', 'umbrella', 'will'].includes(n) ? T.DoubleSide : T.FrontSide }), { key: 'std' + n });
    return { g, m, h: META[n] };
  })();
}
export async function make(n) { const t = await thing(n), me = new T.Mesh(t.g, t.m); me.scale.setScalar(t.h.R); const o = new T.Group(); o.add(me); o.userData.h = t.h; o.name = n; return o; }
