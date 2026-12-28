// The coin as an object: shell, four faces, the movement under crystal, and its running parts.
import * as THREE from 'three';
import { deg } from './engine.js';
const CR = /* crystal */ `precision highp float; precision highp samplerCube; uniform samplerCube uEnv; uniform float uEnvLod; uniform mat3 uEnvRot; uniform float uExpo; uniform vec2 uPunch; in vec3 vW; in vec3 vN; in vec3 vO; out vec4 o; TONE
void main(){ vec3 N=normalize(vN); if(!gl_FrontFacing)N=-N; vec3 V=normalize(cameraPosition-vW); float nv=clamp(dot(N,V),1e-3,1.); vec3 R=reflect(-V,N); float F=.020+.80*pow(1.-nv,5.); vec3 c=textureLod(uEnv,uEnvRot*R,0.).rgb; float r=length(vO.xy); float rim=smoothstep(.868,.883,r); c=min(c,vec3(2.6)); vec3 s=c*(F*.62+.08*rim); vec3 t=srgb(agx(s*uExpo)); float a=clamp(F*.5+rim*.18,0.,1.); o=vec4(max(t-vec3(.004),0.)*(.85),a*.25); }`;
// near things first, so that what they cover is never shaded
const ORDER = { geneva2: -9, geneva: -8, dayb: -8, print: -7, snail: -7, flinb: -6, sunb: -5, edge: -8, edge_r: -8, blue: -4, redm: -4, pol: -3, pol_b: -3, turn: -2, sideb: 2, turnp: 4, perl: 5, sun_eur: 6, sun_usd: 6, sun_gbp: 6, sun_chf: 6 };
export class CoinKit {
  constructor(coin, mv, mat, shared, tone) {
    this.coin = coin; this.mv = mv; this.mat = mat; this.M = null; this.shared = shared;
    this.glass = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, transparent: true, depthWrite: false, premultipliedAlpha: true, uniforms: { ...shared }, vertexShader: 'out vec3 vW; out vec3 vN; out vec3 vO; void main(){ vO=position; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=mat3(modelMatrix)*normal; gl_Position=projectionMatrix*viewMatrix*w; }', fragmentShader: CR.replace('TONE', tone) });
    this.glassG = new THREE.CircleGeometry(.8845, 128); this.proxy = null;
  }
  make(face = 'eur', { back = true } = {}) {
    const g = new THREE.Group(), front = new THREE.Group(), rear = new THREE.Group(); g.add(front, rear); const M = this.mat.last || this.mat.constructor.last; const mesh = h => { const m = new THREE.Mesh(h.geometry, this.mat(h)); m.position.fromArray(h.pivot); m.name = h.name; m.renderOrder = ORDER[h.mat] || 0; return m; };
    const red = face === 'chf'; for (const k in this.coin) { const h = this.coin[k]; if (h.group === 'shell') { const q = { ...h }; if (red && h.mat === 'edge') q.mat = 'edge_r'; if (red && h.mat === 'blue') q.mat = 'redm'; const m = mesh(q); (h.name === 'shell.ring' || h.name === 'shell.band' || h.name === 'shell.caps' ? g : front).add(m); } else if (h.group === face || (face === 'gbp' && ['usd.field', 'usd.porc', 'usd.floor', 'usd.blue'].includes(h.name))) front.add(mesh(h)); }
    const api = { group: g, front, rear, face, parts: {} };
    if (back) { rear.rotation.y = Math.PI; for (const k in this.mv) { const h = this.mv[k], n = h.group; let p = api.parts[n]; if (!p) { p = api.parts[n] = new THREE.Group(); p.position.fromArray(h.pivot); rear.add(p); } const m = new THREE.Mesh(h.geometry, this.mat(h)); m.name = h.name; m.renderOrder = ORDER[h.mat] || 0; p.add(m); if (h.mat === 'spring') api.spring = m; } const gl = new THREE.Mesh(this.glassG, this.glass); gl.position.z = .1225; gl.renderOrder = 5; rear.add(gl); }
    return api;
  }
}
// train ratios of the movement, everything hangs on the angle of the escape wheel
export function runMovement(c, s) { // s: { t seconds of running, day (float), rotor angle, wind }
  const P = c.parts; if (!P.balance) return; const f = s.beat || 1.6, ph = s.t * Math.PI * f, A = s.amp ?? 2.35; const phi = Math.sin(ph) * A; P.balance.rotation.z = phi; if (c.spring) c.spring.material.uniforms.uPhi.value = phi; 
  // escapement: the wheel steps twice per swing, each time the balance passes the middle
  const beats = ph / Math.PI; const k = Math.floor(beats + .5), q = beats + .5 - k; const st = k + (q < .10 ? 1 - Math.pow(1 - q / .10, 3) : 1) - 1; const tooth = 2 * Math.PI / 20; P.w_escape.rotation.z = -st * tooth / 2; const side = k % 2 === 0 ? 1 : -1, e = Math.min(1, q / .09); P.pallet.rotation.z = (side * (2 * (1 - Math.pow(1 - e, 3)) - 1)) * 5.2 * deg;
  const esc = -st * tooth / 2; P.w_fourth.rotation.z = -esc * 10 / 70; P.w_third.rotation.z = esc * 10 / 70 * 10 / 72; P.w_center.rotation.z = -esc * 10 / 70 * 10 / 72 * 10 / 84; const w = s.wind || 0; P.ratchet.rotation.z = -w; P.crown.rotation.z = w * 96 / 52 + Math.PI / 52; P.days.rotation.z = (s.day || 0) * 2 * Math.PI / 7; P.rotor.rotation.z = s.rotor || 0;
}
