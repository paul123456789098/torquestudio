// thin webgl2 helpers
export const FULL=`#version 300 es
out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0,1);}`;
export const HEAD=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;
const float XM=64.,KK=40.;const float LM=11.3224;
vec3 dec(vec3 c){return (exp2(c*LM)-1.)/KK;}
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 hash2(vec2 p){float n=hash(p);return vec2(n,hash(p+n+3.17));}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+vec2(17.1,9.2);a*=.52;}return s;}
`;
export function boot(cv){
  const gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance'});if(!gl) return null;
  gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float');gl.getExtension('OES_texture_float_linear');gl.disable(gl.DITHER);
  const vao=gl.createVertexArray();gl.bindVertexArray(vao);
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o};
  const G={gl,vao};
  G.prog=(vs,fs,tf)=>{const p=gl.createProgram(),a=sh(gl.VERTEX_SHADER,vs),b=sh(gl.FRAGMENT_SHADER,fs);gl.attachShader(p,a);gl.attachShader(p,b);gl.linkProgram(p);const o={p,u:{},ok:false};
    o.use=()=>{if(!o.ok){if(!gl.getProgramParameter(p,gl.LINK_STATUS)) throw Error((gl.getShaderInfoLog(a)||'')+(gl.getShaderInfoLog(b)||'')+(gl.getProgramInfoLog(p)||''));const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const q=gl.getActiveUniform(p,i),k=q.name.replace('[0]','');o.u[k]={l:gl.getUniformLocation(p,q.name),t:q.type,s:q.size}}o.ok=true}gl.useProgram(p);return o};
    o.set=(k,...v)=>{const q=o.u[k];if(!q) return o;const a=v.length===1&&typeof v[0]!=='number'?v[0]:v,l=q.l;switch(q.t){case gl.FLOAT:gl.uniform1fv(l,a);break;case gl.FLOAT_VEC2:gl.uniform2fv(l,a);break;case gl.FLOAT_VEC3:gl.uniform3fv(l,a);break;case gl.FLOAT_VEC4:gl.uniform4fv(l,a);break;case gl.INT:gl.uniform1iv(l,a);break;case gl.FLOAT_MAT4:gl.uniformMatrix4fv(l,false,a);break;case gl.FLOAT_MAT3:gl.uniformMatrix3fv(l,false,a);break;case gl.INT_VEC2:gl.uniform2iv(l,a);break;default:gl.uniform1iv(l,a)}return o};
    o.tex=(k,unit,t,target)=>{const q=o.u[k];if(!q) return o;gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(target||gl.TEXTURE_2D,t&&t.t||t);gl.uniform1i(q.l,unit);return o};return o};
  G.tex=(w,h,{i=gl.RGBA8,f=gl.RGBA,t=gl.UNSIGNED_BYTE,d=null,min=gl.LINEAR,mag=gl.LINEAR,wrap=gl.CLAMP_TO_EDGE,mip=false}={})=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);const n=mip?Math.floor(Math.log2(Math.max(w,h)))+1:1;gl.texStorage2D(gl.TEXTURE_2D,n,i,w,h);if(d) gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,w,h,f,t,d);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:min],[gl.TEXTURE_MAG_FILTER,mag],[gl.TEXTURE_WRAP_S,wrap],[gl.TEXTURE_WRAP_T,wrap]]) gl.texParameteri(gl.TEXTURE_2D,a,b);if(mip&&d) gl.generateMipmap(gl.TEXTURE_2D);return {t:x,w,h}};
  G.rt=(w,h,o={})=>{const x=G.tex(w,h,{i:gl.RGBA16F,f:gl.RGBA,t:gl.HALF_FLOAT,...o});x.f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,x.f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,x.t,0);return x};
  G.to=x=>{gl.bindFramebuffer(gl.FRAMEBUFFER,x?x.f:null);gl.viewport(0,0,x?x.w:gl.drawingBufferWidth,x?x.h:gl.drawingBufferHeight)};
  G.full=()=>gl.drawArrays(gl.TRIANGLES,0,3);
  G.del=x=>{if(x){gl.deleteTexture(x.t);x.f&&gl.deleteFramebuffer(x.f)}};
  return G}
