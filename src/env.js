// The photo studio as a function of direction: soft boxes, strips, flags and one brand-blue card.
// Rendered straight into a prefiltered cube, so the light can be re-set live and costs no download.
import { Scene, Mesh, BoxGeometry, ShaderMaterial, BackSide, GLSL3, Vector2, Vector3, Vector4, PMREMGenerator, Matrix3 } from 'three';
export const N_CARD = 12;
// pos, size, target, colour, power, edge softness, vertical grade
export const STUDIO = [
  { n: 'ceiling', p: [-1.2, 1.4, 7.4], s: [8.5, 6.5], c: [1, 1, 1], k: .9, e: .45, g: 0 },
  { n: 'key', p: [-3.9, -4.2, 5.4], s: [5.0, 3.4], c: [1, .995, .98], k: 13, e: .16, g: .30 },
  { n: 'window', p: [-6.4, -4.6, 1.2], s: [2.2, 5.4], c: [.97, .985, 1], k: 9, e: .10, g: .45 },
  { n: 'strip', p: [6.0, -3.2, 1.6], s: [.95, 7.2], c: [1, 1, 1], k: 16, e: .22, g: .2 },
  { n: 'rimL', p: [-5.0, 5.0, 2.0], s: [1.3, 6.6], c: [.96, .98, 1], k: 13, e: .26, g: .2 },
  { n: 'rimR', p: [5.6, 4.6, 2.4], s: [2.4, 5.4], c: [1, 1, 1], k: 7, e: .30, g: .3 },
  { n: 'sweep', p: [-3.0, -8.4, 2.0], s: [6.4, 7.6], c: [1, 1, 1], k: 6.2, e: .34, g: .55 },
  { n: 'front', p: [3.6, -7.6, 2.6], s: [2.0, 6.0], c: [1, 1, 1], k: 9.0, e: .22, g: .35 },
  { n: 'blue', p: [1.0, -8.0, -.2], s: [3.4, 1.6], c: [.03, .16, 1.0], k: 1.3, e: .45, g: 0 },
  { n: 'low', p: [4.6, -5.4, -.55], s: [3.0, .8], c: [1, 1, 1], k: 3.0, e: .40, g: 0 },
  { n: 'flag', p: [1.3, -8.0, 1.8], s: [2.2, 8.0], c: [.015, .025, .06], k: 1, e: .40, g: 0 },
  { n: 'flagL', p: [-6.0, -6.6, 2.0], s: [1.6, 8.0], c: [.015, .025, .06], k: 1, e: .40, g: 0 },
];
// the same room for a coin that lies down: the wall behind it lights up
export const TABLE = [...STUDIO.slice(0, 9), { n: 'wall', p: [-.6, 8.6, 5.4], s: [13, 7.5], c: [1, 1, 1], k: 4.6, e: .40, g: .55 }, { n: 'flag', p: [2.6, 8.2, 5.2], s: [1.3, 8.0], c: [.03, .045, .09], k: 1, e: .42, g: 0 }];
// for things that face the visitor squarely: a graded wall behind the camera, two strips for the bevels
export const FRONTAL = [
  { n: 'wall', p: [0, -8.6, 3.2], s: [17, 8], c: [1, 1, 1], k: 4.4, e: .30, g: .72 },
  { n: 'ceiling', p: [-.6, -1.4, 7.4], s: [9, 6], c: [1, 1, 1], k: 3.0, e: .35, g: 0 },
  { n: 'key', p: [-3.6, -5.6, 4.6], s: [3.6, 2.6], c: [1, .995, .985], k: 14, e: .30, g: .2 },
  { n: 'stripL', p: [-6.4, -3.2, .6], s: [1.3, 7.4], c: [.97, .985, 1], k: 13, e: .22, g: .25 },
  { n: 'stripR', p: [6.2, -3.6, 1.0], s: [.8, 7.0], c: [1, 1, 1], k: 16, e: .22, g: .2 },
  { n: 'flagL', p: [-2.4, -8.0, .6], s: [1.5, 7.5], c: [.05, .07, .12], k: 1, e: .40, g: 0 },
  { n: 'flagR', p: [2.7, -8.0, .6], s: [2.2, 7.5], c: [.07, .09, .15], k: 1, e: .42, g: 0 },
  { n: 'blue', p: [.4, -7.6, -2.3], s: [6.4, 1.1], c: [.03, .16, 1.0], k: 1.1, e: .45, g: 0 },
  { n: 'low', p: [3.6, -5.0, -3.4], s: [4.2, 1.2], c: [1, 1, 1], k: 3.2, e: .40, g: 0 },
];
// lights off: two thin strips and the glow of the page
export const NIGHT = [
  { n: 'strip', p: [-5.4, 3.4, 3.2], s: [.9, 7.0], c: [.66, .80, 1], k: 7.0, e: .30, g: .2 },
  { n: 'strip2', p: [5.8, 2.2, 2.6], s: [.6, 6.4], c: [.74, .85, 1], k: 7.0, e: .30, g: .2 },
  { n: 'top', p: [-.4, 4.6, 5.6], s: [6.5, 2.0], c: [.42, .60, 1], k: 2.8, e: .45, g: 0 },
  { n: 'back', p: [1.2, 7.0, 2.0], s: [7, 1.4], c: [.60, .76, 1], k: 3.4, e: .40, g: 0 },
  { n: 'low', p: [0, -7, .4], s: [9, 1.2], c: [.05, .18, .85], k: 1.2, e: .45, g: 0 },
];
export const DUSK = [
  { n: 'wall', p: [0, -8.6, 2.6], s: [16, 7], c: [.62, .74, 1], k: .55, e: .45, g: .9 },
  { n: 'ceiling', p: [0, -1.4, 7.4], s: [10, 5], c: [.92, .96, 1], k: 3.4, e: .40, g: 0 },
  { n: 'stripL', p: [-6.4, -3.0, .6], s: [.9, 7.4], c: [.75, .86, 1], k: 9, e: .25, g: .25 },
  { n: 'stripR', p: [6.2, -3.4, .8], s: [.6, 7.0], c: [.9, .95, 1], k: 9, e: .25, g: .2 },
  { n: 'blue', p: [0, -5.0, -5.4], s: [12, 2.6], c: [.05, .24, 1.0], k: 1.6, e: .45, g: 0 },
];
const FRAG = /* glsl */`
precision highp float; in vec3 vD; out vec4 o;
uniform vec4 uP[${N_CARD}]; uniform vec4 uX[${N_CARD}]; uniform vec4 uY[${N_CARD}]; uniform vec4 uC[${N_CARD}]; uniform vec2 uG[${N_CARD}]; uniform vec3 uFloor; uniform vec3 uWall; uniform vec3 uTop;
float soft(float x,float e){ return smoothstep(0.,e,x)*smoothstep(0.,e,1.-x); }
void main(){ vec3 d=normalize(vD); // object space of the studio is Z up
  float z=d.z; vec3 c=mix(uWall,uTop,smoothstep(.0,.9,z)); 
  // the table: brightest under the key, falling off to the horizon
  if(z<0.){ vec2 h=d.xy/max(-z,.02); float r=length(h-vec2(-.7,-.5)); vec3 f=uFloor*(.42+.58*exp(-r*r*.05)); c=mix(uWall,f,smoothstep(0.,.05,-z)); }
  for(int i=0;i<${N_CARD};i++){ if(uC[i].a<=0.) continue; vec3 p=uP[i].xyz, x=uX[i].xyz, y=uY[i].xyz; vec3 n=cross(x,y); float dn=dot(d,n); if(abs(dn)<1e-4) continue; float t=dot(p,n)/dn; if(t<=0.) continue; vec3 q=d*t-p; float u=dot(q,x)/uX[i].w+.5, v=dot(q,y)/uY[i].w+.5; if(u<0.||u>1.||v<0.||v>1.) continue;
    float a=soft(u,uG[i].x)*soft(v,uG[i].x*uX[i].w/uY[i].w); c=mix(c,uC[i].rgb*uC[i].a*mix(1.-uG[i].y,1.,v),a); }
  if(!(c.r>=0.&&c.g>=0.&&c.b>=0.)) c=vec3(0.); o=vec4(min(c,vec3(60.)),1.); }`;
export class Studio {
  constructor(renderer, size = 512) {
    this.r = renderer; this.size = size; const A = () => Array.from({ length: N_CARD }, () => new Vector4());
    this.u = { uP: { value: A() }, uX: { value: A() }, uY: { value: A() }, uC: { value: A() }, uG: { value: Array.from({ length: N_CARD }, () => new Vector2(.2, 0)) }, uFloor: { value: new Vector3(.86, .87, .90) }, uWall: { value: new Vector3(.045, .052, .075) }, uTop: { value: new Vector3(.14, .15, .18) } };
    const m = new ShaderMaterial({ glslVersion: GLSL3, side: BackSide, depthTest: false, uniforms: this.u, vertexShader: 'out vec3 vD; void main(){ vec3 p=(modelMatrix*vec4(position,1.)).xyz; vD=vec3(p.x,-p.z,p.y); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }', fragmentShader: FRAG });
    this.scene = new Scene(); this.scene.add(new Mesh(new BoxGeometry(20, 20, 20), m)); this.pm = new PMREMGenerator(renderer); this.set(STUDIO);
  }
  set(cards) {
    for (const v of this.u.uC.value) v.set(0, 0, 0, 0);
    cards.forEach((k, i) => {
      const p = new Vector3(...k.p), t = new Vector3(...(k.t || [0, 0, 0])), n = p.clone().sub(t).normalize(); const up = Math.abs(n.z) > .95 ? new Vector3(0, 1, 0) : new Vector3(0, 0, 1);
      const x = new Vector3().crossVectors(up, n).normalize(), y = new Vector3().crossVectors(n, x);
      this.u.uP.value[i].set(p.x, p.y, p.z, 0); this.u.uX.value[i].set(x.x, x.y, x.z, k.s[0]); this.u.uY.value[i].set(y.x, y.y, y.z, k.s[1]); this.u.uC.value[i].set(...k.c, k.k); this.u.uG.value[i].x = k.e; this.u.uG.value[i].y = k.g || 0;
    });
  }
  render() { if (this.rt) this.rt.dispose(); this.rt = this.pm.fromScene(this.scene, 0, .1, 100, { size: this.size }); return this.rt.texture; }
  // a second light set-up; the caller keeps the texture
  bake(cards, floor, wall, top) { const u = this.u, o = [u.uFloor.value.clone(), u.uWall.value.clone(), u.uTop.value.clone()]; if (floor) { u.uFloor.value.set(...floor); u.uWall.value.set(...wall); u.uTop.value.set(...top); } this.set(cards); const t = this.pm.fromScene(this.scene, 0, .1, 100, { size: this.size }).texture; this.set(STUDIO); u.uFloor.value.copy(o[0]); u.uWall.value.copy(o[1]); u.uTop.value.copy(o[2]); return t; }
  get lod() { return Math.log2(this.size) - 3; }
}
// studio space is Z up; the cube is stored Y up
export const ENV_ROT = new Matrix3().set(1, 0, 0, 0, 0, 1, 0, -1, 0);
