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

/* ---------- surface relief that repeats: drawn once on the graphics card, no files ---------- */
const TILE = kind => /* glsl */`precision highp float; varying vec2 vUv;
float h1(vec2 p){ p = fract(p*vec2(123.34, 456.21)); p += dot(p, p+45.32); return fract(p.x*p.y); }
float vn(vec2 u, vec2 c, float s){ vec2 p = u*c, i = floor(p), f = fract(p); f = f*f*f*(f*(f*6.-15.)+10.); vec2 j = mod(i+1., c); i = mod(i, c);
  return mix(mix(h1(i/c+s), h1(vec2(j.x,i.y)/c+s), f.x), mix(h1(vec2(i.x,j.y)/c+s), h1(j/c+s), f.x), f.y); }
float H(vec2 u){ float h = 0.;
${{
    brush: 'h += vn(u, vec2(3.,350.), .11)*1.; h += vn(u, vec2(5.,505.), .37)*1.1; h += vn(u, vec2(2.,240.), .71)*.55; h += vn(u, vec2(11.,480.), .53)*.45; float s = vn(u, vec2(3.,130.), .91); h += smoothstep(.90,.985,s)*.7;',
    blast: 'h += vn(u, vec2(255.), .13)*1.; h += vn(u, vec2(380.), .41)*.8; h += vn(u, vec2(150.), .77)*.9; h += vn(u, vec2(74.), .29)*.75;',
    grain: 'float a = vn(u, vec2(150.), .17); float b = vn(u, vec2(210.), .47); h += (1.-abs(a*2.-1.))*1.1; h += b*.6; h += vn(u, vec2(330.), .67)*.35;',
    rubber: 'vec2 q = u*vec2(96.,96.); float w = sin(q.x*6.28318)*sin(q.y*6.28318); h += smoothstep(-.4,.6,w)*.9; h += vn(u, vec2(240.), .31)*.55; h += vn(u, vec2(40.), .61)*.5; h += vn(u, vec2(400.), .87)*.4;',
    scratch: 'for(int k=0;k<54;k++){ float f=float(k); vec2 a=vec2(h1(vec2(f,1.3)),h1(vec2(f,2.7))); float an=(h1(vec2(f,4.1))-.5)*(h1(vec2(f,9.))<.7?.9:3.1); float L=.05+.35*h1(vec2(f,5.9))*h1(vec2(f,7.)); vec2 d=vec2(cos(an),sin(an)); vec2 q=u-a; q-=floor(q+.5); float t=clamp(dot(q,d),-L,L); float e=length(q-d*t); float wd=.00055+.0012*h1(vec2(f,8.8)); h=max(h,smoothstep(wd,wd*.2,e)*(.35+.65*h1(vec2(f,3.3)))*smoothstep(L,L*.6,abs(t))); }'
  }[kind]}
  return h; }
uniform float uS; void main(){ float e = 1./uS; float c = H(vUv), x = H(fract(vUv+vec2(e,0.))), y = H(fract(vUv+vec2(0.,e))); gl_FragColor = vec4(clamp((c-x)*.5+.5,0.,1.), clamp((c-y)*.5+.5,0.,1.), clamp(c*.4,0.,1.), 1.); }`;

export class GL {
  constructor(canvas, manifest, bin) {
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, depth: false, stencil: false, alpha: true, premultipliedAlpha: true, powerPreference: 'high-performance' });
    r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.autoClear = false; r.info.autoReset = false; THREE.ColorManagement.enabled = false;
    this.man = manifest; this.bin = bin; this.tiles = {}; this.geo = {}; this.mats = {}; this.envs = {}; this.tex = {}; this.maxAniso = r.capabilities.getMaxAnisotropy();
    this.black = this.solid(0, 0, 0, 255); this.white = this.solid(255, 255, 255, 255); this.flat = this.solid(128, 128, 255, 255);
  }
  solid(...c) { const t = new THREE.DataTexture(new Uint8Array(c), 1, 1); t.needsUpdate = true; return t }
  tile(kind, S = 1024) {
    if (this.tiles[kind]) return this.tiles[kind];
    const rt = new THREE.WebGLRenderTarget(S, S, { depthBuffer: false, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping }); rt.texture.anisotropy = Math.min(8, this.maxAniso);
    const q = fsq(TILE(kind), { uS: { value: S } }); this.r.setRenderTarget(rt); this.r.render(q.scene, q.cam); this.r.setRenderTarget(null); q.mesh.material.dispose(); return this.tiles[kind] = rt.texture;
  }
  /* log-coded picture -> half float panorama -> filtered for every roughness */
  env(name, img, rot = 0) {
    const src = new THREE.Texture(img); src.flipY = false; src.minFilter = src.magFilter = THREE.LinearFilter; src.generateMipmaps = false; src.needsUpdate = true;
    const w = img.width, h = img.height, rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
    const q = fsq(`varying vec2 vUv; uniform sampler2D t; void main(){ vec3 c = texture2D(t, vec2(vUv.x, 1.-vUv.y)).rgb; gl_FragColor = vec4((exp2(c*ENVB)-1.)/ENVA, 1.); }`.replace('ENVB', '11.').replace('ENVA', '48.'), { t: { value: src } });
    this.r.setRenderTarget(rt); this.r.render(q.scene, q.cam); this.r.setRenderTarget(null); rt.texture.mapping = THREE.EquirectangularReflectionMapping;
    const p = this.pm ??= new THREE.PMREMGenerator(this.r); const out = p.fromEquirectangular(rt.texture); rt.dispose(); src.dispose();
    return this.envs[name] = { t: out.texture, lod: Math.log2(out.width) - 3 };
  }
  geometry(model, part) {
    const k = model + '|' + part.g + '|' + part.m; if (this.geo[k]) return this.geo[k];
    const u8 = this.bin, vb = new Uint8Array(part.n * 20), ib = new Uint8Array(part.c * 4);
    MeshoptDecoder.decodeVertexBuffer(vb, part.n, 20, u8.subarray(part.v[0], part.v[0] + part.v[1])); MeshoptDecoder.decodeIndexBuffer(ib, part.c, 4, u8.subarray(part.i[0], part.i[0] + part.i[1]));
    const g = new THREE.BufferGeometry(); const a = new THREE.InterleavedBuffer(new Uint16Array(vb.buffer), 10), b = new THREE.InterleavedBuffer(new Int16Array(vb.buffer.slice(0)), 10);
    g.setAttribute('position', new THREE.InterleavedBufferAttribute(a, 3, 0, false)); g.setAttribute('aQ', new THREE.InterleavedBufferAttribute(a, 1, 3, false)); g.setAttribute('aN', new THREE.InterleavedBufferAttribute(b, 2, 4, true)); g.setAttribute('uv', new THREE.InterleavedBufferAttribute(a, 2, 6, true)); g.setAttribute('aM', new THREE.InterleavedBufferAttribute(a, 2, 8, false));
    g.setIndex(new THREE.BufferAttribute(new Uint32Array(ib.buffer), 1)); g.boundingSphere = new THREE.Sphere(new V3(), 1e6); return this.geo[k] = g;
  }
}
export { THREE, FS, MeshoptDecoder };
