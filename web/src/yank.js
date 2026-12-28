// the simulated cloth: 44 moments on a 56 x 151 grid, unpacked into a texture array and smoothed on the way to the screen
import * as T from 'three';
export const GX = 56, GY = 151, GF = 44, Q = .00025;
export async function unpack(buf) {
  const s = new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('deflate-raw'))), b = new Uint8Array(await s.arrayBuffer()), n = GX * GY * GF * 3, o = new Float32Array(GX * GY * GF * 4), N = GX * GY, a = new Int32Array(N), v = new Int32Array(N);
  for (let c = 0; c < 3; c++) { a.fill(0); v.fill(0); for (let f = 0; f < GF; f++) for (let j = 0, k = 0; j < GY; j++) { let run = 0; for (let i = 0; i < GX; i++, k++) { const p = c * GF * N + f * N + k, u = b[p] | b[p + n] << 8; run += (u >> 1) ^ -(u & 1); let d; if (f === 0) d = run; else if (f === 1) { v[k] = run; d = a[k] + run; } else { v[k] += run; d = a[k] + v[k]; } a[k] = d; o[(f * N + k) * 4 + c] = d * Q; } } }
  const t = new T.DataArrayTexture(o, GX, GY, GF); t.grid = o; t.format = T.RGBAFormat; t.type = T.FloatType; t.minFilter = t.magFilter = T.NearestFilter; t.generateMipmaps = false; t.needsUpdate = true; return t;
}
export function sheetGeo(k = 3) { const W = (GX - 1) * k + 1, H = (GY - 1) * k + 1, V = new Float32Array(W * H * 3), I = new Uint32Array((W - 1) * (H - 1) * 6); let q = 0; for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const p = j * W + i; V[3 * p] = i / k; V[3 * p + 1] = j / k; if (i < W - 1 && j < H - 1) { I[q++] = p; I[q++] = p + W; I[q++] = p + W + 1; I[q++] = p; I[q++] = p + W + 1; I[q++] = p + 1; } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(V, 3)); g.setIndex(new T.BufferAttribute(I, 1)); return g; }
export const SIMV = /* glsl */`
precision highp sampler2DArray; uniform vec4 uCA[24],uCB[24]; uniform int uCN; uniform sampler2DArray tSim; uniform float uFr,uFlat; uniform vec2 uSh2,uOff; uniform float uLift; out vec3 vP,vN; out vec2 vR;
vec4 cr(float t){float a=t*t,b=a*t;return .5*vec4(-b+2.*a-t,3.*b-5.*a+2.,-3.*b+4.*a+t,b-a);} vec4 dc(float t){float a=t*t;return .5*vec4(-3.*a+4.*t-1.,9.*a-10.*t,-9.*a+8.*t+1.,3.*a-2.*t);}
vec3 S(ivec2 p,int f,float m){p=clamp(p,ivec2(0),ivec2(${GX - 1},${GY - 1}));return mix(texelFetch(tSim,ivec3(p,f),0).xyz,texelFetch(tSim,ivec3(p,min(f+1,${GF - 1})),0).xyz,m);}
void main(){ vec2 g=position.xy; ivec2 b=ivec2(min(floor(g),vec2(${GX - 2}.,${GY - 2}.))); vec2 t=g-vec2(b); int f=int(floor(uFr)); float m=fract(uFr); vec4 wx=cr(t.x),wy=cr(t.y),dx=dc(t.x),dy=dc(t.y); vec3 P=vec3(0.),U=vec3(0.),W=vec3(0.);
  for(int j=0;j<4;j++)for(int i=0;i<4;i++){vec3 s=S(b+ivec2(i-1,j-1),f,m);P+=s*wx[i]*wy[j];U+=s*dx[i]*wy[j];W+=s*wx[i]*dy[j];}
  vN=normalize(cross(W,U)); if(vN.z<0.&&P.z<.02)vN=-vN; vR=vec2((g.x-${((GX - 1) / 2).toFixed(2)})*.024,.62-g.y*.024); P.z=max(P.z,0.); for(int k=0;k<uCN;k++){vec4 a=uCA[k],c=uCB[k];float d=a.w<0.?length(P.xy-a.xy)+a.w:max(abs(P.x-a.x)-c.x,abs(P.y-a.y)-c.y);P.z*=smoothstep(.004,.050,d);} P.z+=.0002+uLift; P.y-=uOff.y; if(uFlat>0.){P.xy+=uSh2*P.z;P.z=0.;} vP=P; gl_Position=projectionMatrix*viewMatrix*vec4(P,1.); }`;

// where the spot of cloth that lay at x, y is at moment f
export function clothAt(t, x, y, f, out = []) { const o = t.grid, i = Math.max(0, Math.min(GX - 1.001, x / .024 + (GX - 1) / 2)), j = Math.max(0, Math.min(GY - 1.001, (.62 - y) / .024)), a = Math.floor(i), b = Math.floor(j), u = i - a, v = j - b, F = Math.floor(f), m = f - F, N = GX * GY; for (let c = 0; c < 3; c++) { let s = 0; for (const [g, w] of [[F, 1 - m], [Math.min(GF - 1, F + 1), m]]) for (const [q, r, k] of [[0, 0, (1 - u) * (1 - v)], [1, 0, u * (1 - v)], [0, 1, (1 - u) * v], [1, 1, u * v]]) s += o[(g * N + (b + r) * GX + a + q) * 4 + c] * w * k; out[c] = s; } return out; }
