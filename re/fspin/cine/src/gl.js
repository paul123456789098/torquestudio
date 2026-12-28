// a thin layer over WebGL2: programs that know their uniforms, textures, targets, meshes
export let gl=null,ANI=null,HF=true;
export function boot(cv){gl=cv.getContext('webgl2',{antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance'});if(!gl)throw new Error('no webgl2');
  if(!gl.getExtension('EXT_color_buffer_float'))gl.getExtension('EXT_color_buffer_half_float');gl.getExtension('EXT_float_blend');gl.getExtension('OES_texture_float_linear');ANI=gl.getExtension('EXT_texture_filter_anisotropic');gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.disable(gl.DITHER);return gl}
export const VQ=`#version 300 es
out vec2 vU;void main(){vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);vU=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const HEAD=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;
`;
export class Prog{
  constructor(fs,vs=VQ,defs={}){const d=Object.entries(defs).map(([k,v])=>`#define ${k} ${v}\n`).join(''),mk=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o};this.v=mk(gl.VERTEX_SHADER,vs.startsWith('#version')?vs:HEAD+d+vs);this.f=mk(gl.FRAGMENT_SHADER,HEAD+d+fs);const p=this.p=gl.createProgram();gl.attachShader(p,this.v);gl.attachShader(p,this.f);gl.linkProgram(p);this.fs=fs}
  ready(){return!PSC||gl.getProgramParameter(this.p,PSC.COMPLETION_STATUS_KHR)}
  reflect(){const p=this.p;if(!gl.getProgramParameter(p,gl.LINK_STATUS)){const e=(gl.getShaderInfoLog(this.v)||'')+'\n'+(gl.getShaderInfoLog(this.f)||'')+'\n'+(gl.getProgramInfoLog(p)||'');throw new Error(e+'\n'+this.fs.slice(0,200))}
    this.u={};let unit=0;const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS),S=new Set([gl.SAMPLER_2D,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_3D]);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i),k=a.name.replace(/\[0\]$/,''),l=gl.getUniformLocation(p,a.name);if(S.has(a.type)){this.u[k]={s:1,l,n:unit};unit+=a.size}else this.u[k]={l,t:a.type,z:a.size}}
    gl.useProgram(p);for(const k in this.u)if(this.u[k].s)gl.uniform1i(this.u[k].l,this.u[k].n)}
  use(v={}){if(!this.u)this.reflect();gl.useProgram(this.p);return this.set(v)}
  set(v){for(const k in v){const q=this.u[k];if(!q)continue;const x=v[k];if(q.s){gl.activeTexture(gl.TEXTURE0+q.n);gl.bindTexture(x.k||gl.TEXTURE_2D,x.t);continue}
    switch(q.t){case gl.FLOAT:q.z>1?gl.uniform1fv(q.l,x):gl.uniform1f(q.l,x);break;case gl.FLOAT_VEC2:gl.uniform2fv(q.l,x);break;case gl.FLOAT_VEC3:gl.uniform3fv(q.l,x);break;case gl.FLOAT_VEC4:gl.uniform4fv(q.l,x);break;case gl.INT:case gl.BOOL:q.z>1?gl.uniform1iv(q.l,x):gl.uniform1i(q.l,x);break;case gl.FLOAT_MAT4:gl.uniformMatrix4fv(q.l,false,x);break;case gl.FLOAT_MAT3:gl.uniformMatrix3fv(q.l,false,x);break}}return this}
}
let PSC=null;export const psc=()=>{PSC=gl.getExtension('KHR_parallel_shader_compile')};
const FMT=()=>({r8:[gl.R8,gl.RED,gl.UNSIGNED_BYTE],rg8:[gl.RG8,gl.RG,gl.UNSIGNED_BYTE],rgba8:[gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE],srgb8:[gl.SRGB8_ALPHA8,gl.RGBA,gl.UNSIGNED_BYTE],rgba16f:[gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT],r16f:[gl.R16F,gl.RED,gl.HALF_FLOAT]});
export function tex(src,{f='rgba8',mip=false,wrap=false,ani=1,near=false,w,h}={}){const t=gl.createTexture(),[a,b,c]=FMT()[f];gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,t);if(src&&!ArrayBuffer.isView(src)){gl.texImage2D(gl.TEXTURE_2D,0,a,b,c,src);w=src.width;h=src.height}else gl.texImage2D(gl.TEXTURE_2D,0,a,w,h,0,b,c,src||null);
  if(mip)gl.generateMipmap(gl.TEXTURE_2D);const F=near?gl.NEAREST:gl.LINEAR;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:F);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,F);const W=wrap?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,W);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,W);if(ani>1&&ANI)gl.texParameterf(gl.TEXTURE_2D,ANI.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(ani,gl.getParameter(ANI.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));return{t,w,h,k:gl.TEXTURE_2D}}
export const free=o=>{if(!o)return;if(o.fb)gl.deleteFramebuffer(o.fb);if(o.rb)gl.deleteRenderbuffer(o.rb);gl.deleteTexture(o.t)};
export function rt(w,h,f='rgba16f',depth=false){w=Math.max(1,w|0);h=Math.max(1,h|0);const o=tex(null,{f,w,h});o.fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,o.fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,o.t,0);if(depth){o.rb=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,o.rb);gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,w,h);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,o.rb)}return o}
export function into(o,x=0,y=0,w,h){gl.bindFramebuffer(gl.FRAMEBUFFER,o?o.fb:null);gl.viewport(x,y,w??(o?o.w:gl.drawingBufferWidth),h??(o?o.h:gl.drawingBufferHeight))}
let vq=null;export function quad(){if(!vq)vq=gl.createVertexArray();gl.bindVertexArray(vq);gl.drawArrays(gl.TRIANGLES,0,3)}
export function mesh(at,idx){const v=gl.createVertexArray();gl.bindVertexArray(v);at.forEach(([a,n],i)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW);gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,0,0)});const b=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STATIC_DRAW);gl.bindVertexArray(null);return{v,n:idx.length,t:idx instanceof Uint32Array?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT}}
export function draw(m){gl.bindVertexArray(m.v);gl.drawElements(gl.TRIANGLES,m.n,m.t,0)}
// tiles of the reels
export class Tiles{constructor(w,h,n){this.w=w;this.h=h;const l=Math.floor(Math.log2(Math.max(w,h)))+1;this.t=gl.createTexture();this.k=gl.TEXTURE_2D_ARRAY;gl.activeTexture(gl.TEXTURE15);gl.bindTexture(this.k,this.t);gl.texStorage3D(this.k,l,gl.SRGB8_ALPHA8,w,h,n);gl.texParameteri(this.k,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(this.k,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(this.k,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(this.k,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);if(ANI)gl.texParameterf(this.k,ANI.TEXTURE_MAX_ANISOTROPY_EXT,8)}
  put(i,b){if(b.width!==this.w||b.height!==this.h){const c=this.c||=document.createElement('canvas');c.width=this.w;c.height=this.h;const g=c.getContext('2d');g.clearRect(0,0,this.w,this.h);g.drawImage(b,0,0,this.w,this.h);b=c}gl.activeTexture(gl.TEXTURE15);gl.bindTexture(this.k,this.t);gl.texSubImage3D(this.k,0,0,0,i,this.w,this.h,1,gl.RGBA,gl.UNSIGNED_BYTE,b)}
  done(){gl.activeTexture(gl.TEXTURE15);gl.bindTexture(this.k,this.t);gl.generateMipmap(this.k)}}
