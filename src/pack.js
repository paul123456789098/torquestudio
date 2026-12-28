// reads the mesh pack made by pack.mjs; geometry comes back in its exact object space
import { BufferGeometry, BufferAttribute, InterleavedBuffer, InterleavedBufferAttribute, Sphere, Vector3 } from 'three';
import { MeshoptDecoder as Wasm } from 'three/addons/libs/meshopt_decoder.module.js'; import { MeshoptDecoder as Plain } from '../tools/node_modules/meshoptimizer/meshopt_decoder_reference.js';
export async function gunzip(buf) { return new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); }
export async function readPack(gz) {
  /* some viewers forbid WebAssembly */ const MeshoptDecoder = await Promise.resolve(Wasm.supported && Wasm.ready).then(() => Wasm.supported ? Wasm : Plain, () => Plain); const a = await gunzip(gz); const n = new DataView(a.buffer).getUint32(0, true); const H = JSON.parse(new TextDecoder().decode(a.subarray(4, 4 + n))); const base = 4 + n; const out = {};
  for (const h of H) {
    const vb = new Uint8Array(h.verts * 16), ib = new Uint8Array(h.tris * 12);
    MeshoptDecoder.decodeVertexBuffer(vb, h.verts, 16, a.subarray(base + h.v[0], base + h.v[0] + h.v[1])); MeshoptDecoder.decodeIndexBuffer(ib, h.tris * 3, 4, a.subarray(base + h.i[0], base + h.i[0] + h.i[1]));
    const s = new Int16Array(vb.buffer), P = new Float32Array(h.verts * 3), k = h.scale / 32767, [cx, cy, cz] = h.center; for (let i = 0; i < h.verts; i++) { P[i * 3] = s[i * 8] * k + cx; P[i * 3 + 1] = s[i * 8 + 1] * k + cy; P[i * 3 + 2] = s[i * 8 + 2] * k + cz; }
    const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(P, 3));
    const N = new Int8Array(h.verts * 4), C = new Uint8Array(h.verts * 4), sb = new Int8Array(vb.buffer); for (let i = 0; i < h.verts; i++) for (let e = 0; e < 4; e++) { N[i * 4 + e] = sb[i * 16 + 8 + e]; C[i * 4 + e] = vb[i * 16 + 12 + e]; }
    g.setAttribute('normal', new BufferAttribute(N, 4, true)); g.setAttribute('color', new BufferAttribute(C, 4, true));
    const I = new Uint32Array(ib.buffer); g.setIndex(new BufferAttribute(h.verts < 65536 ? Uint16Array.from(I) : I, 1)); g.boundingSphere = new Sphere(new Vector3(cx, cy, cz), h.scale * 1.7321);
    out[h.name] = { name: h.name, geometry: g, pivot: h.pivot, mat: h.mat, group: h.group, tris: h.tris };
  }
  return out;
}
