// a thin layer over WebGL2
export const cv=document.getElementById('gl'); export const gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',preserveDrawingBuffer:false}); // without the graphics the texts stand on their own
export const plain=()=>{ document.body.classList.remove('gl'); document.body.classList.add('nogl'); document.querySelectorAll('a[href^="#a-"]').forEach(a=>a.setAttribute('href','#'+a.getAttribute('href').slice(3))) };
if(!gl){ plain(); throw new Error('no webgl2') }
gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float'); gl.getExtension('OES_texture_float_linear'); const PC=gl.getExtension('KHR_parallel_shader_compile');
gl.pixelStorei(gl.UNPACK_ALIGNMENT,1); const vao=gl.createVertexArray(); gl.bindVertexArray(vao);
const VS=`#version 300 es
out vec2 v; void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2); v=p; gl_Position=vec4(p*2.-1.,0.,1.); }`;
const QVS=`#version 300 es
uniform vec4 uQ; out vec2 v; void main(){ vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1); v=p; gl_Position=vec4((uQ.xy+p*uQ.zw)*2.-1.,0.,1.); }`;
const HEAD=`#version 300 es
precision highp float; precision highp int; precision highp sampler2DArray; in vec2 v; out vec4 o; uniform float uEx;
vec3 dec(vec3 c){ return (exp2(c*10.644757)-1.)/100.; }
float h11(float p){ p=fract(p*.1031); p*=p+33.33; p*=p+p; return fract(p); }
float h12(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
#define ss smoothstep
// a lamp on a dimmer: it reddens on the way down
vec3 wk(float w){ w=clamp(w,0.,1.); return vec3(w,w*mix(.50,1.,pow(w,.55)),w*mix(.14,1.,pow(w,.7))); }
vec3 clean(vec3 c){ return (c.r>=0.&&c.r<1e4&&c.g>=0.&&c.g<1e4&&c.b>=0.&&c.b<1e4)?c:vec3(0.); }
`;
const sh=(t,s)=>{ const x=gl.createShader(t); gl.shaderSource(x,s); gl.compileShader(x); return x };
export const X={ex:1,h:1};
export class Prog{ constructor(fs,quad){ this.p=gl.createProgram(); this.a=sh(gl.VERTEX_SHADER,quad?QVS:VS); this.b=sh(gl.FRAGMENT_SHADER,HEAD+fs); gl.attachShader(this.p,this.a); gl.attachShader(this.p,this.b); gl.linkProgram(this.p); this.u=null; this.q=quad }
  ready(){ return !PC||gl.getProgramParameter(this.p,PC.COMPLETION_STATUS_KHR) }
  use(){ if(!this.u){ if(!gl.getProgramParameter(this.p,gl.LINK_STATUS)) throw new Error('shader '+(gl.getShaderInfoLog(this.b)||'')+(gl.getShaderInfoLog(this.a)||'')+(gl.getProgramInfoLog(this.p)||'')); this.u={}; const n=gl.getProgramParameter(this.p,gl.ACTIVE_UNIFORMS); let k=0; gl.useProgram(this.p); for(let i=0;i<n;i++){ const a=gl.getActiveUniform(this.p,i),nm=a.name.replace(/\[0\]$/,''); const l=gl.getUniformLocation(this.p,a.name),smp=a.type===gl.SAMPLER_2D||a.type===gl.SAMPLER_2D_ARRAY; this.u[nm]={l,t:a.type,n:a.size,k:smp?k:0,s:smp}; if(smp){ gl.uniform1i(l,k); k++ } } } gl.useProgram(this.p); if(this.u.uEx) gl.uniform1f(this.u.uEx.l,X.ex); if(this.u.uVh) gl.uniform1f(this.u.uVh.l,X.h); return this }
  set(o){ for(const n in o){ const u=this.u[n],x=o[n]; if(!u||x===undefined) continue; if(u.s){ gl.activeTexture(gl.TEXTURE0+u.k); gl.bindTexture(u.t===gl.SAMPLER_2D_ARRAY?gl.TEXTURE_2D_ARRAY:gl.TEXTURE_2D,x&&x.t||(u.t===gl.SAMPLER_2D_ARRAY?blackA:black).t); continue }
      switch(u.t){ case gl.FLOAT: u.n>1?gl.uniform1fv(u.l,x):gl.uniform1f(u.l,x); break; case gl.FLOAT_VEC2: gl.uniform2fv(u.l,x); break; case gl.FLOAT_VEC3: gl.uniform3fv(u.l,x); break; case gl.FLOAT_VEC4: gl.uniform4fv(u.l,x); break; case gl.INT: gl.uniform1i(u.l,x); break } } return this }
  draw(){ this.q?gl.drawArrays(gl.TRIANGLE_STRIP,0,4):gl.drawArrays(gl.TRIANGLES,0,3) } }
const par=(t,min,mag,wrap)=>{ gl.texParameteri(t,gl.TEXTURE_MIN_FILTER,min);gl.texParameteri(t,gl.TEXTURE_MAG_FILTER,mag);gl.texParameteri(t,gl.TEXTURE_WRAP_S,wrap);gl.texParameteri(t,gl.TEXTURE_WRAP_T,wrap) };
export function tex(w,h,{f=gl.RGBA8,mip=false,rep=false,near=false}={}){ const t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,t); gl.texStorage2D(gl.TEXTURE_2D,mip?Math.floor(Math.log2(Math.max(w,h)))+1:1,f,w,h); par(gl.TEXTURE_2D,near?gl.NEAREST:mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR,near?gl.NEAREST:gl.LINEAR,rep?gl.REPEAT:gl.CLAMP_TO_EDGE); return {t,w,h,mip,f} }
export function texA(w,h,n,{f=gl.RGBA8,mip=false}={}){ const t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); gl.texStorage3D(gl.TEXTURE_2D_ARRAY,mip?Math.floor(Math.log2(Math.max(w,h)))+1:1,f,w,h,n); par(gl.TEXTURE_2D_ARRAY,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR,gl.LINEAR,gl.CLAMP_TO_EDGE); return {t,w,h,n,mip,f,A:1} }
export function rt(w,h,f=gl.RGBA16F){ const x=tex(Math.max(1,w),Math.max(1,h),{f}); x.fb=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,x.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,x.t,0); return x }
export const free=x=>{ if(!x) return; gl.deleteTexture(x.t); if(x.fb) gl.deleteFramebuffer(x.fb) };
export const to=(r,w,h)=>{ X.h=h||(r?r.h:cv.height); gl.bindFramebuffer(gl.FRAMEBUFFER,r?r.fb:null); gl.viewport(0,0,w||(r?r.w:cv.width),h||(r?r.h:cv.height)) };
export const clear=()=>{ gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT) };
export const blend=m=>{ if(!m) gl.disable(gl.BLEND); else { gl.enable(gl.BLEND); m==='add'?gl.blendFunc(gl.ONE,gl.ONE):gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA) } };
const black=tex(1,1),blackA=texA(1,1,1); gl.bindTexture(gl.TEXTURE_2D,black.t); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4)); gl.bindTexture(gl.TEXTURE_2D_ARRAY,blackA.t); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,0,1,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));
export const up=(x,src,layer)=>{ if(x.A){ gl.bindTexture(gl.TEXTURE_2D_ARRAY,x.t); gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,layer,src.width,src.height,1,x.f===gl.R8?gl.RED:gl.RGBA,gl.UNSIGNED_BYTE,src) } else { gl.bindTexture(gl.TEXTURE_2D,x.t); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,src.width,src.height,x.f===gl.R8?gl.RED:gl.RGBA,gl.UNSIGNED_BYTE,src); if(x.mip) gl.generateMipmap(gl.TEXTURE_2D) } };
export const mips=x=>{ const t=x.A?gl.TEXTURE_2D_ARRAY:gl.TEXTURE_2D; gl.bindTexture(t,x.t); gl.generateMipmap(t) };
