// Real soft shadows on a plane: the object is projected from many points of the light at once and the hits are averaged.
// Close to the contact the shade is hard and dark, further away it opens, as it does on a table.
import * as THREE from 'three';
const N = 160, KEY = 96;
export class TableShadow {
  // plane z = zp (world, Z up); area = half width of the caught square
  constructor({ zp = -1, half = 2.6, res = 384, strength = .62, tint = [.020, .045, .13] } = {}) {
    this.zp = zp; this.half = half; this.rt = new THREE.WebGLRenderTarget(res, res, { type: THREE.HalfFloatType, format: THREE.RedFormat, internalFormat: 'R16F', depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
    const L = []; // light samples: direction towards the light and weight packed as vec4
    for (let i = 0; i < N; i++) { const key = i < KEY; let d; const u = (i * .7548776662) % 1, v = (i * .5698402909) % 1; if (key) d = new THREE.Vector3(-3.9 + (u - .5) * 5.4, -3.2 + (v - .5) * 3.4, 6.2); else { const z = .28 + .72 * Math.sqrt(u), a = v * 6.2832, r = Math.sqrt(1 - z * z); d = new THREE.Vector3(r * Math.cos(a), r * Math.sin(a), z); } d.normalize(); L.push(new THREE.Vector4(d.x / d.z, d.y / d.z, 0, key ? .60 / KEY : .40 / (N - KEY))); }
    this.u = { uL: { value: L }, uP: { value: new THREE.Vector3(zp, 1 / half, 0) }, uC: { value: new THREE.Vector2() } };
    this.mat = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, defines: { N }, uniforms: this.u, depthTest: false, depthWrite: false, side: THREE.FrontSide, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation,
      vertexShader: `uniform vec4 uL[N]; uniform vec3 uP; uniform vec2 uC; flat out float w; void main(){ mat4 M=modelMatrix; 
        #ifdef USE_INSTANCING
        #endif
        vec4 q=M*vec4(position,1.); vec4 l=uL[gl_InstanceID]; float h=max(q.z-uP.x,0.); vec2 p=q.xy-l.xy*h; w=l.w; gl_Position=vec4((p-uC)*uP.y,0.,1.); }`,
      fragmentShader: 'precision highp float; flat in float w; out vec4 o; void main(){ o=vec4(w,0.,0.,1.); }' });
    this.scene = new THREE.Scene(); this.cam = new THREE.Camera(); this.casters = [];
    const g = new THREE.PlaneGeometry(2 * half, 2 * half); this.plane = new THREE.Mesh(g, new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, transparent: true, depthWrite: false, uniforms: { t: { value: this.rt.texture }, uS: { value: strength }, uT: { value: new THREE.Vector3(...tint) }, uK: { value: new THREE.Vector2(1, 1) }, uX: { value: new THREE.Vector2(-1e3, 1e3) } }, premultipliedAlpha: true,
      vertexShader: 'out vec2 v; out vec2 q; void main(){ v=uv; q=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
      fragmentShader: 'precision highp float; uniform sampler2D t; uniform float uS; uniform vec3 uT; uniform vec2 uK; uniform vec2 uX; in vec2 v; in vec2 q; out vec4 o; void main(){ float d=texture(t,v).r, k=mix(.030,.0025,smoothstep(.06,.50,d)), s=d; for(int i=0;i<18;i++){ float r=k*sqrt((float(i)+.5)/18.), g=float(i)*2.39996; s+=texture(t,v+r*vec2(cos(g),sin(g))).r; } s=clamp(s/19.,0.,1.); vec2 w=smoothstep(0.,.20,v)*smoothstep(1.,.80,v); s*=w.x*w.y*smoothstep(uX.x-.02,uX.x+.02,q.x)*smoothstep(uX.y+.02,uX.y-.02,q.x); vec2 e=gl_FragCoord.xy/uK; s*=smoothstep(0.,.15,e.x)*smoothstep(1.,.85,e.x)*smoothstep(0.,.10,e.y); float a=uS*s; o=vec4(uT*a,a); }' }));
    this.plane.position.z = zp + .0005; this.plane.renderOrder = -1; this.plane.frustumCulled = false;
  }
  // geometry must be convex (or at least not overlap itself) so each light sees one layer
  caster(geometry, follow) { const g = new THREE.InstancedBufferGeometry(); g.index = geometry.index; g.setAttribute('position', geometry.getAttribute('position')); g.instanceCount = N; const m = new THREE.Mesh(g, this.mat); m.frustumCulled = false; m.matrixAutoUpdate = false; m.follow = follow; this.scene.add(m); this.casters.push(m); return m; }
  // the picture has an edge, the shade must not
  layer(mx, my, res = .3) { const scene = new THREE.Scene(); scene.add(this.plane); return { scene, mx, my, res, key: null, update: r => this.update(r), size: (w, h) => this.plane.material.uniforms.uK.value.set(w, h) }; }
  update(r) { for (const c of this.casters) { c.follow.updateWorldMatrix(true, false); c.matrix.copy(c.follow.matrixWorld); c.matrixWorld.copy(c.matrix); c.visible = c.follow.visible !== false; } this.u.uC.value.set(this.plane.position.x, this.plane.position.y); const cc = r.getClearAlpha(); r.setRenderTarget(this.rt); r.setClearColor(0, 0); r.clear(true, false, false); r.render(this.scene, this.cam); }
}
export function coinProxy(t = .13, seg = 96) { const g = new THREE.CylinderGeometry(1, 1, 2 * t, seg, 1); g.rotateX(Math.PI / 2); return g; }
