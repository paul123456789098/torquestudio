import * as T from 'three';
// every picture is stored bottom row first, so nothing is flipped on upload
export async function bitmap(src) { const b = src instanceof Blob ? src : await (await fetch(src)).blob(); return createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); }
// a picture that is on the graphics chip is not needed in main memory any more
const drop = t => { const i = t.image; t.onUpdate = null; if (i?.close) i.close(); else if (i?.getContext) i.width = i.height = 0; };
export function tex(img, o = {}) {
  const t = new T.Texture(img); if (!o.keep) t.onUpdate = drop; t.flipY = false; t.premultiplyAlpha = false; t.colorSpace = T.NoColorSpace; t.wrapS = o.ws || o.wrap || T.ClampToEdgeWrapping; t.wrapT = o.wt || o.wrap || T.ClampToEdgeWrapping;
  t.generateMipmaps = o.mip ?? true; t.minFilter = t.generateMipmaps ? T.LinearMipmapLinearFilter : T.LinearFilter; t.magFilter = T.LinearFilter; t.anisotropy = o.an ?? 1; if (o.fmt) t.format = o.fmt; t.needsUpdate = true; return t;   // fmt: masks keep one or two channels, not four
}
// skins of the materials arrive as grey heights; the graphics chip works out the rest once, before the first picture
function make(G, fs, u, n, o = {}) {
  const t = G.rt(n, n, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, anisotropy: o.an ?? 8, ...(o.t || {}) }), m = new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: 'out vec2 u0; void main(){ u0=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'precision highp float; in vec2 u0; out vec4 o; ' + fs, uniforms: Object.fromEntries(Object.entries(u).map(([k, v]) => [k, { value: v }])), depthTest: false, depthWrite: false });
  G.pass(m, t); m.dispose(); for (const k in u) if (u[k].isTexture) { u[k].dispose(); u[k].image?.close?.(); } return o.cut ? cut(G, t, n >> o.cut, o) : t.texture;
}
// the finest levels of a skin that no view of the page is close enough to read are left out: what is sampled stays the same, texel for texel
function cut(G, a, n, o) {
  const t = G.rt(n, n, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, anisotropy: o.an ?? 8 }), m = new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: 'void main(){ gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'precision highp float; out vec4 o; uniform sampler2D a; uniform int l; void main(){ o=texelFetch(a,ivec2(gl_FragCoord.xy),l); }', uniforms: { a: { value: a.texture }, l: { value: Math.round(Math.log2(a.width / n)) } }, depthTest: false, depthWrite: false });
  G.pass(m, t); m.dispose(); a.dispose(); return t.texture;
}
const SL = `vec2 slope(sampler2D a,vec2 u){ vec2 e=1./vec2(textureSize(a,0)); float tl=textureLod(a,u+e*vec2(-1.,1.),0.).r,t=textureLod(a,u+e*vec2(0.,1.),0.).r,tr=textureLod(a,u+e,0.).r,l=textureLod(a,u-e*vec2(1.,0.),0.).r,r=textureLod(a,u+e*vec2(1.,0.),0.).r,bl=textureLod(a,u-e,0.).r,b=textureLod(a,u-e*vec2(0.,1.),0.).r,br=textureLod(a,u+e*vec2(1.,-1.),0.).r; return vec2((tr+2.*r+br)-(tl+2.*l+bl),(tl+2.*t+tr)-(bl+2.*b+br))*.125; } `;
const R = { wrap: T.RepeatWrapping };
// slope x, slope y, height, openness
export const relief = (G, img, k, d = 2, cut = 0) => make(G, 'uniform sampler2D a; uniform vec2 k; ' + SL + 'void main(){ float c=textureLod(a,u0,0.).r,w=textureLod(a,u0,2.).r*.40+textureLod(a,u0,3.4).r*.38+textureLod(a,u0,4.6).r*.22; o=vec4(.5-slope(a,u0)*k.x,c,1.-min(1.,max(0.,w-c)*k.y)); }', { a: tex(img, R), k: new T.Vector2(k, d) }, img.width, { cut });
// slope of the scratches, grease, dust
export const wear = (G, s, m, d, cut = 0) => make(G, 'uniform sampler2D a,b,c; ' + SL + 'void main(){ o=vec4(.5-slope(a,u0)*2.6,textureLod(b,u0,0.).r,textureLod(c,u0,0.).r); }', { a: tex(s, R), b: tex(m, R), c: tex(d, R) }, s.width, { cut });
// noise and the wandering of the grain arrive as what they are made of (tex/maps.py) and are drawn out here
const VQ = 'void main(){ gl_Position=vec4(position.xy,0.,1.); }';
export async function maps(G, buf) {
  const b = new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer()), N = 256 * 256, M = 7488, w = new Uint8Array(N * 4), l = new Uint8Array(64 * 128 * 4), v = new Int32Array(N); for (let i = 0; i < N; i++) { const u = b[i] | b[N + i] << 8, y = i >> 8, x = i & 255; v[i] = ((u >> 1) ^ -(u & 1)) + (x ? v[i - 1] : 0) + (y ? v[i - 256] : 0) - (x && y ? v[i - 257] : 0); w[i * 4] = v[i] >> 8; w[i * 4 + 1] = v[i] & 255; w[i * 4 + 3] = 255; }
  // corners of the cells side by side: 64 | 32 32 | 32 16 8
  let o = 2 * N; for (const [c, X, Y] of [[32, 0, 64], [32, 32, 64], [8, 48, 96], [16, 32, 96], [32, 0, 96], [64, 0, 0]]) for (let y = 0; y < c; y++) for (let x = 0; x < c; x++, o++) { const k = ((Y + y) * 64 + X + x) * 4; l[k] = b[o + M]; l[k + 1] = b[o]; l[k + 3] = 255; }
  const pic = (d, x, y) => { const t = new T.DataTexture(d, x, y, T.RGBAFormat); t.wrapS = t.wrapT = T.RepeatWrapping; t.needsUpdate = true; return t; }, run = (fs, a, o) => { const t = G.rt(512, 512, { wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, ...o }), m = new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: VQ, fragmentShader: 'precision highp float; out vec4 o; uniform sampler2D a; float at(ivec2 p){vec2 h=floor(texelFetch(a,p,0).rg*255.+.5);return (h.x*256.+h.y)/65535.;} ' + fs, uniforms: { a: { value: a } }, depthTest: false, depthWrite: false }); G.pass(m, t); m.dispose(); a.dispose(); return t.texture; };
  return { noise: run('float oc(ivec2 O,int c){ vec2 x=floor(gl_FragCoord.xy)/512.*float(c),f=fract(x); ivec2 i=ivec2(x),j=(i+1)%c; f=f*f*(3.-2.*f); return mix(mix(at(O+i),at(O+ivec2(j.x,i.y)),f.x),mix(at(O+ivec2(i.x,j.y)),at(O+j),f.x),f.y); } void main(){ o=vec4(oc(ivec2(0,64),32),oc(ivec2(32,64),32),oc(ivec2(48,96),8)*.5+oc(ivec2(32,96),16)*.25+oc(ivec2(0,96),32)*.125+oc(ivec2(0,0),64)*.0625,1.); }', pic(l, 64, 128), { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter }),
    warp: run('void main(){ vec2 g=gl_FragCoord.xy*.5-.5; ivec2 b=ivec2(floor(g)); vec2 f=g-vec2(b),f2=f*f,f3=f2*f; vec4 X=vec4((1.-f.x)*(1.-f.x)*(1.-f.x),4.-6.*f2.x+3.*f3.x,1.+3.*f.x+3.*f2.x-3.*f3.x,f3.x)/6.,Y=vec4((1.-f.y)*(1.-f.y)*(1.-f.y),4.-6.*f2.y+3.*f3.y,1.+3.*f.y+3.*f2.y-3.*f3.y,f3.y)/6.; float s=0.; for(int j=0;j<4;j++)for(int i=0;i<4;i++)s+=at((b+ivec2(i-1,j-1))&255)*X[i]*Y[j]; o=vec4(s*32.-16.,0.,0.,1.); }', pic(w, 256, 256), { type: T.HalfFloatType, format: T.RedFormat }) };
}
// screens, screws and seams of the camera: slope from the height in green, ink, bare metal
export const decal = (G, img, cut = 0) => make(G, 'uniform sampler2D a; float h(vec2 u){return textureLod(a,u,0.).g;} void main(){ vec2 e=1./vec2(textureSize(a,0)); vec2 s=vec2(h(u0+e*vec2(1.,0.))-h(u0-e*vec2(1.,0.)),h(u0+e*vec2(0.,1.))-h(u0-e*vec2(0.,1.)))*.5; vec4 c=textureLod(a,u0,0.); o=vec4(.5-s*1.5,c.r,c.b); }', { a: tex(img, { ...R, mip: false }) }, img.width, { cut });
// the photograph of the veneer the way pictures are stored anyway: light in full, colour at half size. A third of the memory
export function lumachroma(G, img, less = 1) {
  const n = img.width / less, src = tex(img, { ...R, mip: false }), o = { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, anisotropy: 8 }, a = G.rt(n, n, { ...o, format: T.RedFormat }), b = G.rt(n / 2, n / 2, { ...o, format: T.RGFormat });
  const M = f => new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: 'out vec2 u0; void main(){ u0=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'precision highp float; in vec2 u0; out vec4 o; uniform sampler2D a; void main(){ vec3 c=textureLod(a,u0,0.).rgb; float y=dot(c,vec3(.299,.587,.114)); ' + f + ' }', uniforms: { a: { value: src } }, depthTest: false, depthWrite: false }), m = M('o=vec4(y,0.,0.,1.);'), k = M('o=vec4((c.b-y)*.564334+128./255.,(c.r-y)*.713267+128./255.,0.,1.);');
  G.pass(m, a); G.pass(k, b); m.dispose(); k.dispose(); src.dispose(); return [a.texture, b.texture];
}
// two-colour print: only how much ink there is, the colours come from a short list. w cells in a row, h rows, c(cell) = which pair
export function inked(G, cv, w, h, pairs, c) {
  const src = tex(cv, { mip: false }), L = [], t = G.rt(cv.width, cv.height, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, anisotropy: 8, format: T.RedFormat }), hex = q => new T.Vector3(...[1, 3, 5].map(i => parseInt(q.slice(i, i + 2), 16) / 255)); for (let i = 0; i < w * h; i++) L.push(c(i));
  const m = new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: 'void main(){ gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: `precision highp float; out vec4 o; uniform sampler2D a; uniform vec3 g[${pairs.length}],f[${pairs.length}]; uniform int l[${w * h}]; void main(){ ivec2 p=ivec2(gl_FragCoord.xy),q=p*ivec2(${w},${h})/textureSize(a,0); int k=l[q.y*${w}+q.x]; vec3 d=f[k]-g[k]; o=vec4(dot(texelFetch(a,p,0).rgb-g[k],d)/dot(d,d),0.,0.,1.); }`, uniforms: { a: { value: src }, g: { value: pairs.map(p => hex(p[0])) }, f: { value: pairs.map(p => hex(p[1])) }, l: { value: L } }, depthTest: false, depthWrite: false });
  G.pass(m, t); m.dispose(); src.dispose(); return t.texture;
}
