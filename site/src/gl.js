// one renderer for the whole page: models, light, materials
import * as THREE from 'three';
import { MeshoptDecoder } from 'meshoptimizer';

export const V3 = THREE.Vector3, M4 = THREE.Matrix4, Q = THREE.Quaternion;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t, sm = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t) };
const FS = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';

export function fsq(frag, uniforms, extra = {}) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ vertexShader: FS, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false, ...extra })); m.frustumCulled = false;
  const s = new THREE.Scene(); s.add(m); s.matrixAutoUpdate = false; return { mesh: m, scene: s, u: m.material.uniforms, cam: FCAM };
}
const FCAM = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

export class GL {
  constructor(canvas, manifest, bin) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, depth: false, stencil: false, alpha: true, premultipliedAlpha: true, powerPreference: 'high-performance' });
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.autoClear = false; r.info.autoReset = false; THREE.ColorManagement.enabled = false;
    this.man = manifest; this.bin = bin; this.geo = {};
    this.black = this.solid(0, 0, 0, 255); this.white = this.solid(255, 255, 255, 255);
  }
  /* films put their pictures on the card past three.js: before the next drawing it forgets what it thought was bound */
  settle() { if (this.touched) { this.touched = false; this.r.resetState() } }
  solid(...c) { const t = new THREE.DataTexture(new Uint8Array(c), 1, 1); t.needsUpdate = true; return t }
  geometry(model, part) {
    const k = model + '|' + part.g + '|' + part.m; if (this.geo[k]) return this.geo[k];
    const u8 = this.bin, vb = new Uint8Array(part.n * 12), ib = new Uint8Array(part.c * 4);
    MeshoptDecoder.decodeVertexBuffer(vb, part.n, 12, u8.subarray(part.v[0], part.v[0] + part.v[1])); MeshoptDecoder.decodeIndexBuffer(ib, part.c, 4, u8.subarray(part.i[0], part.i[0] + part.i[1]));
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Uint16Array(vb.buffer), 6), 3, 0, false)); g.setAttribute('aN', new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new Int16Array(vb.buffer.slice(0)), 6), 2, 4, true));
    g.setIndex(new THREE.BufferAttribute(new Uint32Array(ib.buffer), 1)); g.boundingSphere = new THREE.Sphere(new V3(), 1e6); return this.geo[k] = g;
  }
}
export { THREE, FS, MeshoptDecoder };
