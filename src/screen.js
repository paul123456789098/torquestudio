// The projector: one canvas behind the page, plates of film on it. Everything is drawn in page pixels.
import { clamp } from './move.js';
const VS = `#version 300 es
in vec2 q; uniform vec4 box; uniform vec2 view; out vec2 p; void main(){ p=q; vec2 s=(box.xy+q*box.zw)/view; gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,0.,1.); }`;
const COMMON = `#version 300 es
precision highp float; precision highp int; precision highp sampler2D; precision highp sampler2DArray; in vec2 p; out vec4 o; uniform float tick; float dith(){ return fract(52.9829189*fract(dot(gl_FragCoord.xy+5.588238*tick,vec2(.06711056,.00583715))))-.5; }
uniform sampler2D grainT; uniform vec4 grain; /* offset, size, strength */ uniform vec2 dip; /* how far the picture runs into white at the top and bottom, in parts of the plate */ uniform vec4 shut;
// film curve and its inverse, the same numbers as in the lab
const float AA=1.55, WW=7.; const float NN=1.-exp(-WW*AA);
vec3 s2l(vec3 c){ return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c)); } vec3 l2s(vec3 c){ return mix(c*12.92,1.055*pow(max(c,1e-6),vec3(1./2.4))-.055,step(.0031308,c)); }
vec3 dev(vec3 x){ vec3 y=(1.-exp(-max(x,0.)*AA))/NN; float l=dot(y,vec3(.2126,.7152,.0722)); y=clamp(l+(y-l)*1.04,0.,1.); return clamp((l2s(y)-.5)*1.10+.5,0.,1.); }
vec3 undev(vec3 c){ vec3 y=s2l(clamp((c-.5)/1.10+.5,0.,1.)); float l=dot(y,vec3(.2126,.7152,.0722)); y=clamp(l+(y-l)/1.04,0.,.99997); return -log(1.-y*NN)/AA; }
vec3 finish(vec3 c,vec2 pu){
  // white paper over-exposed towards the edge, the way a graduated filter does it
  if(dip.x>0.||dip.y>0.){ float k=0.; if(dip.x>0.) k=max(k,1.-pu.y/dip.x); if(dip.y>0.) k=max(k,1.-(1.-pu.y)/dip.y); if(k>0.){ k=k*k*(3.-2.*k); vec3 x=undev(c); c=dev(x*(1.+k*k*9.)+k*k*k*1.6); } }
  float L=dot(c,vec3(.333)); vec3 n=texture(grainT,gl_FragCoord.xy*grain.z+grain.xy).rgb*2.-1.; c+=n*grain.w*(.25+.9*sqrt(clamp(L*(1.-L)*4.,0.,1.)))*step(L,.985); return clamp(c,0.,1.); }
vec4 cub(sampler2D s,vec2 uv,vec2 sz){ vec2 x=uv*sz-.5, f=fract(x); x=floor(x)+.5; vec2 w0=f*(-.5+f*(1.-.5*f)), w1=1.+f*f*(-2.5+1.5*f), w2=f*(.5+f*(2.-1.5*f)), w3=f*f*(-.5+.5*f); vec2 w12=w1+w2, a=(x-1.)/sz, b=(x+w2/w12)/sz, c=(x+2.)/sz;
  vec4 r=texture(s,vec2(b.x,b.y))*w12.x*w12.y; float k=w12.x*w12.y; r+=texture(s,vec2(b.x,a.y))*w12.x*w0.y; k+=w12.x*w0.y; r+=texture(s,vec2(a.x,b.y))*w0.x*w12.y; k+=w0.x*w12.y; r+=texture(s,vec2(c.x,b.y))*w3.x*w12.y; k+=w3.x*w12.y; r+=texture(s,vec2(b.x,c.y))*w12.x*w3.y; k+=w12.x*w3.y; return r/k; }
// past the top and the bottom of the plate the paper or the floor simply goes on, out of focus
vec3 past(sampler2D s,vec2 u){ float d=max(-u.y,u.y-1.), y=clamp(u.y,.004,.996), r=.012+d*.30, j=dith(); vec3 c=vec3(0.); float w=0.; for(int i=-7;i<=7;i++){ float x=(float(i)+j)/7., g=exp(-2.2*x*x); c+=texture(s,vec2(clamp(u.x+x*r,.002,.998),y)).rgb*g; w+=g; } return c/w; }
`;
const STILL = COMMON + `uniform sampler2D A; uniform vec4 crop; uniform vec2 sz; uniform float mode, ev, alpha; uniform vec3 cool; uniform vec4 fe;
void main(){ vec2 u=crop.xy+p*crop.zw; vec3 c=u.y<0.||u.y>1.?past(A,u):cub(A,u,sz).rgb; if(mode>.5){ c=(exp2(clamp(c,0.,1.)*6.02)-1.)/9.; c=dev(c*exp2(ev)*cool); } float m=alpha; if(fe.x>0.) m*=smoothstep(0.,fe.x,p.x); if(fe.y>0.) m*=smoothstep(0.,fe.y,p.y); if(fe.z>0.) m*=smoothstep(0.,fe.z,1.-p.x); if(fe.w>0.) m*=smoothstep(0.,fe.w,1.-p.y); c=finish(c,shut.xy+p*shut.zw); o=vec4(c*m,m); }`;
const FILM = COMMON + `uniform sampler2D A,B,F,G; uniform vec4 crop; uniform vec2 sz,S,S2; uniform float t,v,taps,alpha,sharp,flow,ev; uniform vec2 mk; /* how a motion is written: signed, or around a half */ uniform vec4 fe;
// light is added up as light: a highlight that runs leaves a bright trail
vec3 up(vec3 c){ c=pow(c,vec3(2.2)); return c/(1.12-c); } vec3 dn(vec3 l){ l=1.12*l/(1.+l); return pow(max(l,0.),vec3(1./2.2)); }
// motion is smooth inside a thing and never mixed across its outline
vec4 mo(sampler2D M,vec2 u,float S){ vec2 z=vec2(textureSize(M,0)); if(taps>1.5) u+=(fract(sin(vec2(dot(gl_FragCoord.xy,vec2(127.1,311.7)),dot(gl_FragCoord.xy,vec2(269.5,183.3))))*43758.5453)-.5)*1.4/z; u=clamp(u,0.,1.); vec4 b=texture(M,u), n=texelFetch(M,ivec2(min(u*z,z-1.)),0); vec4 d=abs(b-n); return max(max(d.x,d.y),max(d.z,d.w))>max(.028,1.3/(S*sz.x))/mk.x?n:b; }
vec2 nx(vec2 u){ return (mo(F,u,S.x).xy*mk.x+mk.y)*S; } vec2 pv(vec2 u){ return (mo(G,u,S2.x).zw*mk.x+mk.y)*S2; }
float len(vec2 d){ return length(d*vec2(1.,sz.y/sz.x)); }
// which point of the scene stands here between two frames: asked from the first frame and from the second; what is hidden in one of them is taken from the other
void who(vec2 u,out vec2 a,out vec2 b,out vec2 wa,out vec2 wb,out vec2 s){
  a=nx(u); a=nx(u-t*a); vec2 p=u-t*a; float ra=len(nx(p)-a), oa=len(pv(p+a)+a); b=pv(u); b=pv(u-(1.-t)*b); vec2 q=u-(1.-t)*b; float rb=len(pv(q)-b), ob=len(nx(q+b)+b);
  float ka=.0010+.10*len(a), kb=.0010+.10*len(b); float ca=1.-smoothstep(ka,ka*3.,ra), cb=1.-smoothstep(kb,kb*3.,rb), va=1.-smoothstep(ka,ka*3.,oa), vb=1.-smoothstep(kb,kb*3.,ob);
  s=vec2(ca*(.02+va)+2e-3*(1.-t),cb*(.02+vb)+2e-3*t); s*=s; s/=s.x+s.y; wa=vec2(1.,mix(va,1.,1.-ca)); wb=vec2(mix(vb,1.,1.-cb),1.); b=-b; }
vec3 two(vec2 u,vec2 f,vec2 w){ vec2 k=vec2(1.-t,t)*w; k=k.x+k.y>.02?k/(k.x+k.y):vec2(1.-t,t); vec3 c=vec3(0.); if(k.x>.004) c+=k.x*cub(A,u-f*t,sz).rgb; if(k.y>.004) c+=k.y*cub(B,u+f*(1.-t),sz).rgb; return c; }
vec3 crisp(sampler2D s,vec2 q){ vec2 e=1.3/sz; return texture(s,q).rgb-.25*(texture(s,q+vec2(e.x,0.)).rgb+texture(s,q-vec2(e.x,0.)).rgb+texture(s,q+vec2(0.,e.y)).rgb+texture(s,q-vec2(0.,e.y)).rgb); }
void main(){ vec2 u=crop.xy+p*crop.zw; vec3 c; vec2 a=vec2(0.), b=a, wa=vec2(1.), wb=wa, h=vec2(1.,0.); bool in1=u.y>=0.&&u.y<=1.; if(in1&&flow>.5) who(u,a,b,wa,wb,h); vec2 f=h.x>=h.y?a:b, w=h.x>=h.y?wa:wb;
  if(!in1) c=past(A,u);
  else if(taps<1.5){ c=vec3(0.); if(h.x>.01) c+=h.x*two(u,a,wa); if(h.y>.01) c+=h.y*two(u,b,wb); if(sharp>0.) c+=clamp((t*w.y>(1.-t)*w.x?crisp(B,u+f*(1.-t)):crisp(A,u-f*t))*sharp,-.06,.06); }
  else { vec3 s=vec3(0.); float n=0., j=dith(); for(float i=0.;i<taps;i++){ float e=t+((i+.5+j)/taps-.5)*v, z=clamp(e,0.,1.); vec2 k=vec2(1.-z,z)*w; k/=max(k.x+k.y,1e-4); s+=up(k.x*texture(A,u-f*e).rgb+k.y*texture(B,u+f*(1.-e)).rgb); n++; } c=dn(s/n); }
  float m=alpha; if(fe.x>0.) m*=smoothstep(0.,fe.x,p.x); if(fe.y>0.) m*=smoothstep(0.,fe.y,p.y); if(fe.z>0.) m*=smoothstep(0.,fe.z,1.-p.x); if(fe.w>0.) m*=smoothstep(0.,fe.w,1.-p.y);
  if(ev!=0.) c=dev(undev(c)*exp2(ev)); c=finish(c,shut.xy+p*shut.zw); o=vec4(c*m,m); }`;
// every bolt of the wall lives at its own moment of the same reel
const FAN = COMMON + `uniform sampler2DArray A; uniform vec4 crop; uniform vec2 sz; uniform float n, b[24]; uniform vec4 ax; uniform vec4 fe; uniform float alpha;
void main(){ vec2 u=p; vec2 d=(u-ax.xy)*ax.zw; float a=degrees(atan(-d.y,d.x)); float j=mod((165.-a)/15.+.5,24.); int i=int(floor(j)); float x=clamp(b[i],0.,n-1.), k=floor(x); vec3 c=mix(texture(A,vec3(u,k)).rgb,texture(A,vec3(u,min(k+1.,n-1.))).rgb,x-k); float m=alpha; m*=smoothstep(0.,fe.x,p.x)*smoothstep(0.,fe.z,1.-p.x); c=finish(c,shut.xy+p*shut.zw); o=vec4(c*m,m); }`;
// four grey fields of a motion picture become four channels of a small one; the folded copy under them gives the digits that eight bits lose
const SPLIT = `#version 300 es
precision highp float; precision highp int; in vec2 p; out vec4 o; uniform sampler2D A; uniform vec2 sz; uniform vec2 gain; uniform float fine, sig; float T(ivec2 i){ return texelFetch(A,i,0).r*gain.x+gain.y; }
void main(){ ivec2 i=ivec2(p*sz), w=ivec2(sz); vec4 c=vec4(T(i),T(i+ivec2(w.x,0)),T(i+ivec2(0,w.y)),T(i+w));
  if(fine>.5){ i.y+=2*w.y; vec4 f=clamp((vec4(T(i),T(i+ivec2(w.x,0)),T(i+ivec2(0,w.y)),T(i+w))-.06)/.88,0.,1.), y=c*fine, k=floor(y), b=vec4(-9.); for(float j=-1.;j<1.5;j++){ vec4 q=k+j, v=q+mix(f,1.-f,mod(q,2.)); b=mix(b,v,step(abs(v-y),abs(b-y))); } c=b/fine; }
  o=sig>.5?c*2.-1.:c; }`;
export class Screen {
  constructor(cv) {
    this.cv = cv; const g = this.g = cv.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: false }); if (!g) throw new Error('no webgl2'); this.vw = this.vh = 1; this.dpr = 1; this.oy = 0; this.n = 0; this.init();
    cv.addEventListener('webglcontextlost', e => { e.preventDefault(); this.lost = true; }); cv.addEventListener('webglcontextrestored', () => { this.lost = false; this.gen++; this.init(); this.onback?.(); }); this.gen = 0;
  }
  init() {
    const g = this.g; const mk = (fs) => { const P = g.createProgram(); for (const [t, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, fs]]) { const h = g.createShader(t); g.shaderSource(h, s); g.compileShader(h); if (!g.getShaderParameter(h, g.COMPILE_STATUS) && !g.isContextLost()) throw new Error(g.getShaderInfoLog(h)); g.attachShader(P, h); } g.bindAttribLocation(P, 0, 'q'); g.linkProgram(P); const u = {}; const n = g.getProgramParameter(P, g.ACTIVE_UNIFORMS) || 0; for (let i = 0; i < n; i++) { const a = g.getActiveUniform(P, i).name.replace('[0]', ''); u[a] = g.getUniformLocation(P, a); } return { P, u }; };
    this.still = mk(STILL); this.film = mk(FILM); this.fan = mk(FAN); this.sp = mk(SPLIT); this.fb = g.createFramebuffer(); this.tmp = new Map(); this.half = !!(g.getExtension('EXT_color_buffer_float') || g.getExtension('EXT_color_buffer_half_float')); if (this.half) { const t = this.tex(4, 4, null, false, true); g.bindFramebuffer(g.FRAMEBUFFER, this.fb); g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, t, 0); this.half = g.checkFramebufferStatus(g.FRAMEBUFFER) === g.FRAMEBUFFER_COMPLETE; g.bindFramebuffer(g.FRAMEBUFFER, null); g.deleteTexture(t); } const b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0); g.disable(g.DEPTH_TEST); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); g.pixelStorei(g.UNPACK_ALIGNMENT, 1); g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE);
    // silver grain: soft noise, tiled
    const N = 256, a = new Float32Array(N * N * 3); let s = 1234567; const r = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }, gs = () => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(6.2831853 * r()); for (let i = 0; i < N * N; i++) { const m = gs() * .8; for (let c = 0; c < 3; c++) a[i * 3 + c] = m + gs() * .35; }
    const o = new Uint8Array(N * N * 4); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) for (let c = 0; c < 3; c++) { let v = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) v += a[(((y + dy + N) % N) * N + (x + dx + N) % N) * 3 + c] * (dx ? .24 : .52) * (dy ? .24 : .52); o[(y * N + x) * 4 + c] = clamp(128 + v / .36 * 32, 0, 255); }
    this.gt = this.tex(N, N, o, true); this.blank = this.tex(1, 1, new Uint8Array([128, 128, 128, 128]));
  }
  tex(w, h, data = null, rep = false, half = false) { const g = this.g, t = g.createTexture(); g.bindTexture(g.TEXTURE_2D, t); g.texStorage2D(g.TEXTURE_2D, 1, half && this.half ? g.RGBA16F : g.RGBA8, w, h); if (data) g.texSubImage2D(g.TEXTURE_2D, 0, 0, 0, w, h, g.RGBA, g.UNSIGNED_BYTE, data); const c = rep ? g.REPEAT : g.CLAMP_TO_EDGE; g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_S, c); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_T, c); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MAG_FILTER, g.LINEAR); return t; }
  // motion of one frame: comes as a grey picture of double size with two known levels under it, is kept as four channels
  motion(t, src, w, h, cal, gain, fine = 0) {
    const g = this.g, h0 = h * (fine ? 4 : 2), H = h0 + cal, k = w + 'x' + H; let m = this.tmp.get(k); if (!m) this.tmp.set(k, m = this.tex(w * 2, H)); g.activeTexture(g.TEXTURE6); this.put(m, src, w * 2, H); g.bindFramebuffer(g.FRAMEBUFFER, this.fb);
    if (!gain) { if (cal) { g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, m, 0); const rd = x => { const a = new Uint8Array(256); g.readPixels(x, h0 + (cal >> 1) - 4, 8, 8, g.RGBA, g.UNSIGNED_BYTE, a); let s = 0; for (let i = 0; i < 64; i++) s += a[i * 4]; return s / 64 / 255; }; const lo = rd(w >> 1), hi = rd(w + (w >> 1)); gain = hi - lo > .4 ? [.8 / (hi - lo), .1 - lo * .8 / (hi - lo)] : [1, 0]; } else gain = [1, 0]; }
    g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, t, 0); g.viewport(0, 0, w, h); g.disable(g.BLEND); g.disable(g.SCISSOR_TEST); g.useProgram(this.sp.P); this.cur = null; const u = this.sp.u; g.uniform4f(u.box, 0, 1, 1, -1); g.uniform2f(u.view, 1, 1); g.uniform1i(u.A, 6); g.uniform2f(u.sz, w, h); g.uniform2f(u.gain, gain[0], gain[1]); g.uniform1f(u.fine, fine); g.uniform1f(u.sig, this.half ? 1 : 0); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); g.bindFramebuffer(g.FRAMEBUFFER, null); return gain;
  }
  put(t, src, w, h) { const g = this.g; g.bindTexture(g.TEXTURE_2D, t); g.texSubImage2D(g.TEXTURE_2D, 0, 0, 0, w, h, g.RGBA, g.UNSIGNED_BYTE, src); }
  size(vw, vh, dpr) { this.vw = vw; this.vh = vh; this.dpr = dpr; const w = Math.round(vw * dpr), h = Math.round(vh * dpr); if (this.cv.width !== w || this.cv.height !== h) { this.cv.width = w; this.cv.height = h; this.cv.style.width = vw + 'px'; this.cv.style.height = vh + 'px'; } }
  begin(time) { const g = this.g; this.cur = null; this.tk = ((this.tk || 0) + 1) % 64; g.disable(g.SCISSOR_TEST); g.viewport(0, 0, this.cv.width, this.cv.height); g.clearColor(1, 1, 1, 1); g.clear(g.COLOR_BUFFER_BIT); const f = Math.floor(time * 24); if (f !== this.gf) { this.gf = f; this.gx = Math.random(); this.gy = Math.random(); } this.n = 0; }
  // d: x y w h of the piece, plate: x y w h of the whole plate it belongs to
  _use(K, d, o) {
    if (o.up || o.down) { const c = o.crop || [0, 0, 1, 1], e = (o.up || 0) / d.h, b = (o.down || 0) / d.h; o.crop = [c[0], c[1] - e * c[3], c[2], c[3] * (1 + e + b)]; d = { x: d.x, y: d.y - (o.up || 0), w: d.w, h: d.h * (1 + e + b) }; o.up = o.down = 0; }
    const g = this.g, u = K.u; if (this.cur !== K) { g.useProgram(K.P); this.cur = K; } const pl = o.plate || d; g.uniform4f(u.box, d.x, d.y + this.oy, d.w, d.h); g.uniform2f(u.view, this.vw, this.vh); g.uniform4f(u.grain, this.gx, this.gy, 1 / 256 / Math.max(1, this.dpr * .8), o.grain ?? .026); g.uniform2f(u.dip, o.dip?.[0] || 0, o.dip?.[1] || 0); g.uniform4f(u.shut, (d.x - pl.x) / pl.w, (d.y - pl.y) / pl.h, d.w / pl.w, d.h / pl.h); const f = o.fe || [0, 0, 0, 0]; g.uniform4f(u.fe, f[0], f[1], f[2], f[3]); g.uniform1f(u.alpha, o.alpha ?? 1); if (o.fe || (o.alpha ?? 1) < 1) g.enable(g.BLEND); else g.disable(g.BLEND); g.activeTexture(g.TEXTURE7); g.bindTexture(g.TEXTURE_2D, this.gt); g.uniform1i(u.grainT, 7); g.uniform1f(u.tick, this.tk); this.n++; return u;
  }
  // only the part of the window between two heights is drawn on; nothing gives it back
  clip(a, b) { const g = this.g; if (a === undefined) { g.disable(g.SCISSOR_TEST); return; } const k = this.dpr, t = Math.round((a + this.oy) * k), u = Math.round((b + this.oy) * k); g.enable(g.SCISSOR_TEST); g.scissor(0, this.cv.height - u, this.cv.width, Math.max(0, u - t)); }
  fill(d, c) { const g = this.g, k = this.dpr, x = Math.round(d.x * k), y = Math.round((d.y + this.oy) * k), w = Math.round(d.w * k), h = Math.round((d.y + d.h + this.oy) * k) - y; g.enable(g.SCISSOR_TEST); g.scissor(x, this.cv.height - y - h, w, h); g.clearColor(c[0], c[1], c[2], 1); g.clear(g.COLOR_BUFFER_BIT); g.disable(g.SCISSOR_TEST); }
  out(d, o = {}) { const y = d.y + this.oy; return d.x > this.vw || y - (o.up || 0) > this.vh || d.x + d.w < 0 || y + d.h + (o.down || 0) < 0; }
  drawStill(im, d, o = {}) { if (!im?.tex || this.out(d, o)) return; const g = this.g, u = this._use(this.still, d, o); g.activeTexture(g.TEXTURE0); g.bindTexture(g.TEXTURE_2D, im.tex); g.uniform1i(u.A, 0); const c = o.crop || [0, 0, 1, 1]; g.uniform4f(u.crop, c[0], c[1], c[2], c[3]); g.uniform2f(u.sz, im.w, im.h); g.uniform1f(u.mode, im.log ? 1 : 0); g.uniform1f(u.ev, o.ev ?? 0); const k = o.cool || [1, 1, 1]; g.uniform3f(u.cool, k[0], k[1], k[2]); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); }
  // f: { a, b, m, w, h, sx, sy } textures of two neighbours and the motion between them
  drawFilm(f, d, o = {}) { if (!f || this.out(d, o)) return false; const g = this.g, u = this._use(this.film, d, o); [[f.a, u.A], [f.b || f.a, u.B], [f.m || this.blank, u.F], [f.m2 || f.m || this.blank, u.G]].forEach(([t, l], i) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, t); g.uniform1i(l, i); }); const c = o.crop || [0, 0, 1, 1]; g.uniform4f(u.crop, c[0], c[1], c[2], c[3]); g.uniform2f(u.sz, f.w, f.h); g.uniform2f(u.S, f.m ? f.sx : 0, f.m ? f.sx * f.asp : 0); g.uniform2f(u.S2, f.m ? f.sx2 : 0, f.m ? f.sx2 * f.asp : 0); g.uniform1f(u.t, f.t || 0); g.uniform2f(u.mk, this.half ? 1 : 2, this.half ? 0 : -1); g.uniform1f(u.flow, f.m ? 1 : 0); g.uniform1f(u.ev, o.ev || 0); const v = Math.min(1.6, Math.abs(o.v || 0)), len = f.m ? v * f.sx * d.w * this.dpr : 0; g.uniform1f(u.v, v); g.uniform1f(u.taps, v > .12 && len > 3 ? clamp(Math.ceil(len / 9), 3, this.most || 10) : 1); g.uniform1f(u.sharp, o.sharp ?? .35); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); return true; }
  drawFan(a, d, o) { if (!a || this.out(d)) return; const g = this.g, u = this._use(this.fan, d, o); g.activeTexture(g.TEXTURE3); g.bindTexture(g.TEXTURE_2D_ARRAY, a.tex); g.uniform1i(u.A, 3); g.uniform1f(u.n, a.n); g.uniform1fv(u.b, o.b); g.uniform4f(u.ax, ...o.ax); g.uniform2f(u.sz, a.w, a.h); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); }
}
