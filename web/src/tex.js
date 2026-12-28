import * as T from 'three';
// every picture is stored bottom row first, so nothing is flipped on upload
export async function bitmap(src) { const b = src instanceof Blob ? src : await (await fetch(src)).blob(); return createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); }
export function tex(img, o = {}) {
  const t = new T.Texture(img); t.flipY = false; t.premultiplyAlpha = false; t.colorSpace = T.NoColorSpace; t.wrapS = o.ws || o.wrap || T.ClampToEdgeWrapping; t.wrapT = o.wt || o.wrap || T.ClampToEdgeWrapping;
  t.generateMipmaps = o.mip ?? true; t.minFilter = t.generateMipmaps ? T.LinearMipmapLinearFilter : T.LinearFilter; t.magFilter = T.LinearFilter; t.anisotropy = o.an ?? 1; if (o.fmt) t.format = o.fmt; t.needsUpdate = true; return t;
}
// skins of the materials arrive as grey heights; the graphics chip works out the rest once, before the first picture
function make(G, fs, u, n, o = {}) {
  const t = G.rt(n, n, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, wrapS: T.RepeatWrapping, wrapT: T.RepeatWrapping, anisotropy: o.an ?? 8, ...(o.t || {}) }), m = new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: 'out vec2 u0; void main(){ u0=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'precision highp float; in vec2 u0; out vec4 o; ' + fs, uniforms: Object.fromEntries(Object.entries(u).map(([k, v]) => [k, { value: v }])), depthTest: false, depthWrite: false });
  G.pass(m, t); m.dispose(); for (const k in u) if (u[k].isTexture) { u[k].dispose(); u[k].image?.close?.(); } return t.texture;
}
const SL = `vec2 slope(sampler2D a,vec2 u){ vec2 e=1./vec2(textureSize(a,0)); float tl=textureLod(a,u+e*vec2(-1.,1.),0.).r,t=textureLod(a,u+e*vec2(0.,1.),0.).r,tr=textureLod(a,u+e,0.).r,l=textureLod(a,u-e*vec2(1.,0.),0.).r,r=textureLod(a,u+e*vec2(1.,0.),0.).r,bl=textureLod(a,u-e,0.).r,b=textureLod(a,u-e*vec2(0.,1.),0.).r,br=textureLod(a,u+e*vec2(1.,-1.),0.).r; return vec2((tr+2.*r+br)-(tl+2.*l+bl),(tl+2.*t+tr)-(bl+2.*b+br))*.125; } `;
const R = { wrap: T.RepeatWrapping };
// slope x, slope y, height, openness
export const relief = (G, img, k, d = 2) => make(G, 'uniform sampler2D a; uniform vec2 k; ' + SL + 'void main(){ float c=textureLod(a,u0,0.).r,w=textureLod(a,u0,2.).r*.40+textureLod(a,u0,3.4).r*.38+textureLod(a,u0,4.6).r*.22; o=vec4(.5-slope(a,u0)*k.x,c,1.-min(1.,max(0.,w-c)*k.y)); }', { a: tex(img, R), k: new T.Vector2(k, d) }, img.width);
// slope of the scratches, grease, dust
export const wear = (G, s, m, d) => make(G, 'uniform sampler2D a,b,c; ' + SL + 'void main(){ o=vec4(.5-slope(a,u0)*2.6,textureLod(b,u0,0.).r,textureLod(c,u0,0.).r); }', { a: tex(s, R), b: tex(m, R), c: tex(d, R) }, s.width);
// sixteen bits in two channels become one number: millimetres the grain wanders
export const grain = (G, img) => make(G, 'uniform sampler2D a; void main(){ vec2 h=floor(texelFetch(a,ivec2(gl_FragCoord.xy),0).rg*255.+.5); o=vec4((h.x*256.+h.y)/65535.*32.-16.,0.,0.,1.); }', { a: tex(img, { ...R, mip: false }) }, img.width, { an: 1, t: { type: T.HalfFloatType, format: T.RedFormat, generateMipmaps: false, minFilter: T.LinearFilter } });
// screens, screws and seams of the camera: slope from the height in green, ink, bare metal
export const decal = (G, img) => make(G, 'uniform sampler2D a; float h(vec2 u){return textureLod(a,u,0.).g;} void main(){ vec2 e=1./vec2(textureSize(a,0)); vec2 s=vec2(h(u0+e*vec2(1.,0.))-h(u0-e*vec2(1.,0.)),h(u0+e*vec2(0.,1.))-h(u0-e*vec2(0.,1.)))*.5; vec4 c=textureLod(a,u0,0.); o=vec4(.5-s*1.5,c.r,c.b); }', { a: tex(img, { ...R, mip: false }) }, img.width);
